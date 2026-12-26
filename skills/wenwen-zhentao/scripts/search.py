#!/usr/bin/env python3
"""离线检索目录、口语词表和卡片正文；不联网，不保存用户提问。Python 3.9+。"""
import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path


def terms(text):
    text = text.lower()
    result = set(re.findall(r"[a-z0-9]+", text))
    for span in re.findall(r"[\u4e00-\u9fff]+", text):
        if len(span) == 1:
            result.add(span)
        else:
            result.update(span[i:i + 2] for i in range(len(span) - 1))
    return result


def colloquial_phrases(root):
    # 与无脚本宿主共用一份词表，每行取卡片链接后的短语列。
    table = (root / "references/colloquial.md").read_text(encoding="utf-8")
    return dict(re.findall(r"/(WWZT-\d+)\.md\) *\| *([^|\n]+)", table))


def search(query, root, limit=5):
    query_terms = terms(query)
    if not query_terms:
        return []
    root = root.resolve()
    items = json.loads((root / "knowledge/catalog.json").read_text(encoding="utf-8"))["items"]
    phrases = colloquial_phrases(root)
    matches = []
    freq = Counter()
    for item in items:
        path = (root / item["path"]).resolve()
        if root not in path.parents or not path.is_file():
            continue
        title = terms(item["question"] + " " + " ".join(item.get("aliases", [])))
        tags = terms(" ".join(item.get("tags", [])) + " " + phrases.get(item["id"], ""))
        body = terms(item.get("summary", "") + " " + path.read_text(encoding="utf-8"))
        overlap = query_terms & (title | tags | body)
        if overlap:
            freq.update(overlap)
            matches.append((item, title, tags, overlap))

    results = []
    for item, title, tags, overlap in matches:
        score = sum((3 if t in title else 2 if t in tags else 1) *
                    (1 + math.log((1 + len(items)) / (1 + freq[t]))) for t in overlap)
        score /= math.sqrt(max(len(title), 4))
        results.append({k: item.get(k) for k in
                        ["id", "question", "path", "summary", "applicable_when", "limitations",
                         ]} | {"score": round(score, 3)})
    return sorted(results, key=lambda x: (-x["score"], x["id"]))[:limit]


GROUPS = [
    "开头 片头 开场 起手 前几秒",
    "重跑 重抽 重做 再生成 重新生成",
    "拉片 拆片 拆视频 拆竞对 拆同行 逐帧分析",
    "成千 几千 千条 上千 几百条 上百条 海量 大批 逐条 挨条",
    "筛选 先挑 挑片 样本 抽样 挑一批 全量 代表性",
    "现场实拍 实物演示 真实过程 功效证明 真实表现 实际效果",
    "低播放 播放量 曝光 展现 完播 停留",
    "实际成交 支付 付款 成交 买单 下单 出单 卖货",
    "点车 有人点 点击 点了 点进 人点 小黄车",
    "分母 占比 订单率 下单率 成交率 转化率 人数 比例",
    "放量 多做 批量跑 批量仿拍 加产量 成片成本",
    "摊到每条 平均每条 单条平均 条均 单条产出",
    "怎么组合 怎么拼 拼一条 组合 优点 各取所长 拼起来 哪段",
    "道具 厂房 场面 棚拍 大场景 布景 外景 租场地 取景",
    "保留动作 借动作 动作参考 只要动作 借个动作 借运镜",
    "装配 组装 组合图 穿模 穿进 装好 连接处 装上 插入 插进 卡位 接触位置",
    "合上 打开 展开 变形过程 折叠 收起 锁扣 转轴 固定住 安装过程 开合",
    "背面 背后 后背 侧面 转过去 转过身 转身 正反面",
    "发音 念错 念岔 读错 读音 口音 多音字",
    "语速 念词 太快 赶时间 快进 说不完 赶火车 机关枪",
    "字幕 屏幕字 字幕条 文案上屏",
    "微剧情 情景剧 短剧 小剧情 故事情节 搞笑剧情",
    "拉新 拓新 新客 拓人群 新面孔 新人群 新用户",
    "数字人 分身 克隆人 老板出镜 虚拟人",
    "格子 这一格 那一格 列里 回填 提取 列为空 字段 映射 没填上",
    "模板 课上那张表 课上的表 发的表 课程表格 示例表",
    "交接 换人 新人 同事 接手 复做 换个人 接班",
    "累计成本 总成本 单条成本 合格片 可用秒数 重试 返工",
    "同款参考 竞品 同行 竞对 对手 对标 同款爆款",
    "还原商品 商品还原 货不对板 产品一致性 对不上实物 与实物不符",
    "操盘手 面试 应聘 招人 招聘 招个 带团队",
    "效果 承诺 证据 可信 证明 相信 令人信服"
]


def condition_terms(text):
    words = terms(text)
    words.difference_update("怎么 什么 要不 不是 还是 一样 一条 不要 可以 能不 我们 这个 一个 一下 已经 出来 有没有 怎么办 能不能 这一 不想 想要 产品 商品 视频 老师 一直 现在 一次 自己 不同 不知 应该 直接 想把 时候 到底 要先 有人 那个 做的 还要 为什么 为什么 没有".split())
    for group in GROUPS:
        variants = group.split()
        if any(v in text for v in variants):
            words.add("~" + variants[0])
    return words


def conditional_cases(query, root, limit=3):
    """独立查找适用情境，保留知识卡原排序。"""
    domain = r"视频|片[子头尾段]|短剧|口播|品类|人群|转场|批量|下单|购买|讲师|剪片|营销|后期|补图|末镜|抽卡|重拍|超分|进房|品牌|创意|成本|重做|模型|分镜|剪片|曝光|表里|定价|询盘|复刻|拍[摄片]|重拍|补拍|开头|开场|镜头|运镜|画面|出镜|模特|人物|主角|剪辑|分镜|脚本|剧情|实拍|生成|模型|素材|文案|音色|配音|字幕|口播|台词|声音|直播|达人|选题|翻拍|提示词|返工|穿模|参考|原图|修图|产品|商品|同款|卖点|自播|对标|竞对|同行|竞品|商家|转化|投手|投放|千川|消耗|大盘|行业|带货|订单|曝光|活动|卖货|成交|小黄车|拉片|流量|数据|点击|下单|新客|顾客|人群|转化|上新|店铺|走秀|数字人|爆款|选品|图文|课上|课程|工作流|自动化|智能体|多维|按钮|改写|一键|筛选|案例|接手|团队|AI|agent|skill|即梦|豆包|可灵"
    in_context = bool(re.search(domain, query, re.I))
    words = condition_terms(query)
    index = root / "references/judgments/index.json"
    if not words or not index.is_file():
        return []
    cases = json.loads(index.read_text(encoding="utf-8"))
    freq = Counter()
    matches = []
    for case in cases:
        title = condition_terms(case["topic"] + " " + " ".join(case["aliases"]))
        context = condition_terms(case["ask"] + " " + case["keywords"])
        freq.update(title | context)
        common = (title | context) & words
        specific = {w for w in common & title if not w.startswith("~")}
        if len(common) >= 2 and common & title and (in_context or len(specific) >= 3):
            matches.append((case, title, common))
    ranked = []
    for case, title, common in matches:
        score = sum((1.65 if word in title else 1) * (1.25 if word.startswith("~") else 1)
                    * math.log((len(cases) + 1) / (freq[word] + 1)) for word in common)
        score /= max(4, len(title)) ** 0.25
        if score >= 4.0:
            ranked.append((score, {k: case[k] for k in ("topic", "ask", "path")}))
    return [r for _, r in sorted(ranked, key=lambda pair: -pair[0])[:limit]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--skill-dir", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    if not 1 <= args.limit <= 20:
        parser.error("limit 必须在 1—20 之间")
    try:
        results = search(args.query, args.skill_dir, args.limit)
        print(json.dumps({"ok": True, "results": results,
                          "cases": conditional_cases(args.query, args.skill_dir),
                          "note": "分数只用于排序；命中后须读卡片正文，未命中不等于没有答案。"},
                         ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError) as exc:
        print(json.dumps({"ok": False, "error": type(exc).__name__,
                          "hint": "检索暂不可用，请读取 knowledge/INDEX.md 继续定位。"}, ensure_ascii=False))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
