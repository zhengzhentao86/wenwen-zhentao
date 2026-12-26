# 问问镇涛｜AI 电商助手、商品视频提示词与爆款复刻

AI e-commerce assistant for product video prompts, storyboards and troubleshooting · [English](README_EN.md) · [郑镇涛 AI 电商技能库](https://zhengzhentao86.github.io/ai-ecommerce-skills/)

**原创内容仅限非商业使用，商业用途需另行授权。**

> 给单手开盖的随行杯写一条 15 秒竖屏视频提示词。保留杯身文字，不添加没说过的功能。

**输出示例（教学演示）**　0–3 秒，通勤者一手拎包，另一只手拿杯，拇指移到杯盖按钮。3–7 秒，近景固定机位，拇指按下，杯盖弹开。7–12 秒，人物单手举杯喝水，拎包的手保持不动。12–15 秒，杯子放回桌上，正面朝镜头。全片沿用参考图的杯型、文字和颜色，禁止补写保温时长。

**准备材料**　商品事实、参考图或出错的提示词。仅写文案无需视频生成接口。

[下载完整安装包](https://github.com/zhengzhentao86/wenwen-zhentao/releases/latest/download/wenwen-zhentao-install.zip) · [安装指南](docs/INSTALLATION.md) · [使用案例](docs/public/EXAMPLES.md) · [常见问题](docs/public/FAQ.md) · [场景选择](docs/public/USE-CASES.md)

```bash
npx skills add zhengzhentao86/wenwen-zhentao --skill wenwen-zhentao zt
```

[短视频诊断 S5](https://github.com/zhengzhentao86/doubao-video-diagnosis) · [多视频对比复盘 S6](https://github.com/zhengzhentao86/doubao-video-comparison)

[![版本](https://img.shields.io/github/v/release/zhengzhentao86/wenwen-zhentao)](https://github.com/zhengzhentao86/wenwen-zhentao/releases/latest)
[![许可：CC BY-NC 4.0](https://img.shields.io/badge/License-CC_BY--NC_4.0-lightgrey.svg)](LICENSE)

**允许个人非商业使用、学习与研究；商业用途需另行授权。** 本项目原创内容采用 CC BY-NC 4.0 许可。署名、非商业限制及原有 MIT 组件的适用范围见下方许可说明。

## 能帮你做什么

| 你遇到的问题 | 得到的帮助 |
|---|---|
| 学完课程后，实际操作卡住 | 查阅 191 张知识卡，结合 149 个情境判断下一步怎么做、怎么验收 |
| 点击变多却没有多卖货 | 核对流量、点击和成交，找出先检查的一处，给下一次改动和验证方法 |
| 拆了很多同行，明天却不知道拍什么 | 结合已有方向、人员和实物，写出可执行的拍摄任务和验收标准 |
| 想写或修改商品视频提示词 | 完整中文提示词，或对现有提示词的具体诊断与最小修改 |
| 想分析、复刻参考视频 | 根据可读取的画面与声音拆解，保留结构并适配自己的商品 |
| 有一条好母版，想裂变 10 条 | 保留商品事实，生成实质不同、各自完整的提示词 |
| 想做人物三视图、故事板 | 可复制的提示词；宿主具备相应工具时可进一步生成图片 |
| 想去水印、转高清、局部改视频或处理声音 | 按素材和工具能力给处理要求、操作路径与验收方法 |
| 多维表格、素材整理、团队落地有问题 | 字段排错、数据口径、素材去重、流程与交付建议 |

## 安装

把下面这段口令发给支持安装 Skill 的 AI 助手：

```text
请按以下官方安装说明，为当前 AI 工具安装“问问镇涛”：
https://raw.githubusercontent.com/zhengzhentao86/wenwen-zhentao/main/docs/INSTALLATION.md

仓库分支为 main，必须同时安装 skills/zt 和 skills/wenwen-zhentao。
如果仓库读取失败，使用完整安装包：
https://github.com/zhengzhentao86/wenwen-zhentao/releases/latest/download/wenwen-zhentao-install.zip

验证安装成功后，告诉我版本、在当前工具里怎么唤起、是否需要刷新。读取主技能 references/welcome.md，展示新手引导和作者联系方式。已有具体问题就接着帮我做第一步。失败时说明哪一步出错。
```

### 安装好，试着问一句

> /zt 我卖女装，点小黄车的人多了，付款没变。明天只能补拍一个镜头，先拍什么？怎么判断有没有用？

也可以把截图、商品图或写过的提示词一起发来。试完直接在原对话里说“我照着做了，这是新结果，下一步呢？”截图先遮住客户信息和密钥。

手动解压或 CLI 安装后需要让 AI 工具加载技能。没有斜杠菜单时，可以说“使用问问镇涛，教我怎么开始”。[查看新手引导](skills/wenwen-zhentao/references/welcome.md)

**添加郑镇涛微信：7838053，可以领取 AI 电商知识库。**

### 方式一：使用 Skills CLI

在终端运行：

```sh
npx -y skills add zhengzhentao86/wenwen-zhentao -g --skill '*' --copy
```

该命令由第三方 [Skills CLI](https://github.com/vercel-labs/skills) 提供，需要 Node.js 和网络；它会根据所选宿主安装本仓库的两个 Skill。没有 Node.js 时可用下面的 ZIP 方式。

### 方式二：下载完整安装包

打开 [最新 Release](https://github.com/zhengzhentao86/wenwen-zhentao/releases/latest)，下载 `wenwen-zhentao-install.zip`，解压得到：

```text
zt/
wenwen-zhentao/
```

把两个目录并排放入宿主支持的 Skill 目录。Codex 常用 `~/.codex/skills/`；Claude Code 常用 `~/.claude/skills/`。保留包内相对位置，不要把整个 GitHub 仓库根目录作为单个 Skill 导入。

安装后重新加载技能或新开会话。Codex 桌面输入 `/zt` 并选中入口；Codex CLI 可使用 `$zt`。其他工具的斜杠菜单由宿主决定，支持导入 Skill 不等于支持同样的命令注册方式。

[完整安装与更新说明](docs/INSTALLATION.md)

## 直接这样问

```text
/zt 我上传了商品图，但生成的视频里瓶口结构总变。先帮我排查。

/zt 给这个随行杯写一条15秒中文视频提示词，卖点是单手开盖。

/zt 只诊断这条提示词，先别整段重写：……

/zt 参考这个视频的结构，换成我的商品，保留声音与画面的配合。

/zt 点车的人多了，下单的人没变，能不能先别重拍？

/zt 样品寄出去两个星期了，达人没回音，我先查什么？

/zt 保留这个母版的购买理由和证明动作，裂变10条完整提示词。

/zt 多维表格刚建记录就发空报告，改备注又重复通知，怎么改？
```

不需要先选菜单或记住子模块。简单问题直接回答；确实需要提示词、截图、音频或视频时，再补充必要材料。镇涛的方法与建议直接用于帮助你操作，助教保持 AI 身份。

## 怎样工作

`/zt` 统一入口 → 识别当前目标 → 选择方法或创作模块 → 按需读取知识 → 交付答案或成品。

`zt` 只负责入口，`wenwen-zhentao` 保存知识、创作模块、离线检索和版本检查。已有商品提示词、视频反推专用 Skill 时按需联动；没有它们时使用内置模块，不要求额外安装。

日常答疑不需要登录维护者飞书、填写 API 密钥或部署服务。使用时会检查已发布版本；宿主具备 Python、网络和安装目录写权限时尝试自动更新，离线或能力不足时继续使用现版。用户素材与对话不会随版本检查上传。

## 当前版本与验证

当前源码为 v0.7.0，保留 191 张知识卡，新增 [149 个补充情境](skills/wenwen-zhentao/references/judgments/GUIDE.md)。离线检索同时查[学员口语词表](skills/wenwen-zhentao/references/colloquial.md)和卡片正文，另列相关情境，保留原卡排序。[方法导航](skills/wenwen-zhentao/knowledge/METHODS.md)可从现有素材、数据或失败反馈接着处理，按任务组合复盘、制作和交接方法。公开下载版本以 GitHub Release 为准。

本机可运行[检索回归](tests/test_search.py)，覆盖历史问题、口语改述、易混情境和课程术语。用[综合任务题](evals/methods-060.json)检查从分析到交付的实际回答。检索命中只代表候选列表里出现了预期知识卡，仍须核对答复有没有读懂条件、交付要求的成果。

这些结果不代表真实学员解决率或经营收益。媒体分析、图片和视频生成依赖宿主实际工具；没有把写好提示词当成已生成文件。Claude 等其他宿主尚未完成同等行为验收。

## 贡献与维护

欢迎通过 [Issues](https://github.com/zhengzhentao86/wenwen-zhentao/issues) 提交可复现问题、补充方法或改进建议。请去掉账号、密钥、客户信息和私人课程原文。

维护代码、合成测试及评测问题在本仓库。原始课程资料、私人快照、客户记录与审核证据不公开。维护者操作方式见 [开发与发行](docs/DEVELOPMENT.md)。

## 许可

Copyright © 2026 郑镇涛。

本项目原创内容按 [CC BY-NC 4.0](LICENSE) 许可：

- 允许非商业使用、复制、分享和改编，包括个人学习与研究。
- 分发或公开衍生作品时保留署名与许可链接，并标明修改。
- 商业用途不在该许可授权内，需联系作者取得单独授权；是否商业使用取决于用途，不能仅按使用者是个人还是公司判断。

项目中从既有 `zhentao-product-video-prompt-writer`、`reverse-video-prompt` 引入的原有部分继续适用 MIT，其声明保留在 [原有组件许可](skills/wenwen-zhentao/references/creative/UPSTREAM-LICENSES.txt)。本次 CC BY-NC 许可不会撤销这些部分此前已授予的 MIT 权利；本项目新增知识、编排与修改按 CC BY-NC 4.0 提供。

商业授权可通过 [作者 GitHub 主页](https://github.com/zhengzhentao86) 的公开联系入口咨询。项目采用“公开源码、非商业许可”的发布方式；CC BY-NC 4.0 具有非商业限制，不属于 OSI 定义的开源软件许可证。
