# Claude Opus 5.6 对比 GPT-6.3 Astra、GPT Ada 和 Claude Opus 5.5

[English](../model-comparison.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

两类证据，分开来看：

1. **我们测出来的。** Lab [Evals 榜单][evals] 展示的是 Artificial Analysis 的数据，Lab 的 [Pelican Test][pelican] 对每个模型跑同一条固定提示词并给结果打分。样本不大，但所有模型的条件相同。
2. **作者报告的。** X 上发布的对决，用的是作者自己的提示词、花费和耗时。有参考价值，但未经我们核实。

Claude Opus 5.6 于 2026 年 12 月 21 日发布，晚于本页引用的两次 Lab 数据读取（Evals 快照 2026-10-19，Pelican Test 读取于 2026-10-20）。这一点在读数字时很关键：**目前没有 Claude Opus 5.6 的实测分数**，线以下的内容要么是上一代的带日期榜单行，要么是作者自己的运行记录。

## 我们测出来的：Lab Evals 榜单

**Lab Evals 榜单上没有任何 Claude Opus 5.6 的榜单行。** 这些榜单读取的是 2026-10-19 的 Artificial Analysis 快照（index v4.3，705 个模型），比 Opus 5.6 出现早两个月，所以本页没有任何数据能把 Opus 5.6 放到前沿位置。上一代在榜上，是目前唯一存在的实测参照：

| 模型（榜单行） | Intelligence Index | Coding | Agentic | 输出速度 | 每任务花费 |
|---|---|---|---|---|---|
| **Claude Opus 5.6** | **不在榜上** | — | — | — | — |
| Claude Opus 5.5 (Max) | 57.6 (#1) | 不在榜上 | 不在榜上 | 98 tok/s (#187) | $5.98 (#188) |
| Gemini 4 Argon (High) | 52.6 (#9) | — | — | 不在榜上 | $1.99 (#158) |
| GPT-6.1 Sol (Max) | 51.8 (#13) | — | — | 60 tok/s (#281) | $0.724 (#112) |
| DeepSeek V4.1 Flash 1017 (Max) | 45.1 (#36) | — | — | 230 tok/s (#33) | $0.262 (#74) |
| GLM-5.3 (Max) | 44.8 (#38) | 74.8 (#29) | 53.1 (#8) | 95 tok/s (#194) | $2.01 (#160) |
| Kimi K3 (Max) | 43.6 (#45) | 76.2 (#20) | 50.0 (#22) | 42 tok/s (#337) | $2.00 (#159) |
| Claude Haiku 5.5 (Max) | 43.4 (#46) | — | — | 232 tok/s (#31) | $0.213 (#67) |

这说明什么，不说明什么：

- **说明不了 Claude Opus 5.6 的分数。** 上一代 Claude Opus 以 57.6 的 Intelligence Index 位居这份快照之首，但那是 Claude Opus 5.5。作者们拿来对比的 GPT-6.3 Astra 和 GPT Ada 在这里引用的表格里也没有榜单行；它们只是作者点名做的对比，不是本榜单的数据。在 Artificial Analysis 测出 Opus 5.6 之前，X 上每一条"胜过 Astra"的说法都只是一位作者的一次运行。
- **每任务花费相差超过 25 倍。** 从 Claude Haiku 5.5 的 $0.213、DeepSeek V4.1 Flash 1017 的 $0.262，一直到 Claude Opus 5.5 的 $5.98。Claude Opus 5.6 在 SandBase 的标价是每百万输入 token $4、每百万输出 token $20；每任务花费取决于任务消耗多少 token，所以只能比较有 `usage` 记录的结果。
- **大部分模型没有 Coding 或 Agentic 数据。** 这里有 Coding 数据的只有 Kimi K3、GLM-5.3 和 MiniMax-M3，有 Agentic 数据的只有 Kimi K3 和 GLM-5.3。所以 Agent 类结果只能靠作者运行来说明。

## 我们测出来的：Lab Pelican Test

[Pelican Test][pelican] 让每个模型写一幅"鹈鹕骑自行车"的 SVG，一版静态、一版动画（车轮转、腿踩踏板，只能用 CSS/SMIL）。页面渲染成 PNG，由 LLM 评委按四个问题打 0 到 5 分：能认出来、真的在骑、车子能转起来、好看。花费是在 SandBase 上实际计费的金额。

**Pelican Test 上没有 Claude Opus 5.6 的榜单行。** 以下榜单行来自 2026-10-20 的[实时排行榜][pelican]（22 个模型，128 条结果），早于 Opus 5.6 发布：

| 排名 | 模型 | 结果数 | 得分 | 渲染成功 | 动画会动 | 平均花费 |
|---|---|---|---|---|---|---|
| 1 | openai/gpt-6.1-sol | 6 | 3.79 | 100% | 100% | $0.026 |
| 2 | google/gemini-4-argon | 4 | 3.75 | 100% | 100% | $0.150 |
| 4 | anthropic/claude-opus-5.5 | 6 | 3.46 | 100% | 100% | $0.223 |
| 5 | deepseek/deepseek-v4.1-flash | 6 | 3.44 | 100% | 100% | $0.017 |
| 6 | anthropic/claude-haiku-5.5 | — | 3.25 | 100% | 100% | — |
| 6 | minimax/minimax-m3.1-flash | 4 | 3.25 | 100% | 100% | $0.006 |
| 6 | openai/gpt-6-luna | 2 | 3.25 | 100% | 100% | $0.006 |
| 9 | moonshotai/kimi-k3 | — | 3.21 | — | — | — |
| 19 | minimax/minimax-m3 | — | 2.50 | — | — | — |

这说明：

- **Anthropic 最好的榜单行是上一代。** Claude Opus 5.5 得分 3.46，在 22 个模型中排第 4，每幅图 $0.223——低于 openai/gpt-6.1-sol（3.79）和 google/gemini-4-argon（3.75）。Opus 5.6 还没有跑过这项测试。
- **作者做的一对鹈鹕不是这项测试。** [@alexboge][pelican-post] 发的"一只骑自行车的鹈鹕。尽可能做到极致。"来自 Claude Opus 5.6 High，一条提示词、一次成型；帖子里并没有说是 Lab 测试那种静态加动画的 SVG 格式。
- **样本量。** 这里的头部模型各自只有 2 到 6 条结果。[自己跑一次][pelican-run]就能给榜单加行。

## 作者报告的

X 上的同提示词对比。数字都按作者的说法：每人一次运行，工具和提示词各不相同，有时写明了推理强度。点进去可以看两边的结果。四条附提示词的同提示词对比帖里，三条点名 GPT-6.3 Astra，一条点名 GPT Ada。

| 作者 | 任务 | Claude Opus 5.6 | 对手 | 作者的结论 |
|---|---|---|---|---|
| [@chetaslua][sneaker] | 36 秒运动鞋广告，同一提示词，一次成型 | "in pure code"（纯代码） | GPT Ada，同一提示词 | "i would believe a real brand paid for Ada / it has taste that opus lack"（"我会相信真有品牌为 Ada 买单。它的品味是 Opus 缺的"） |
| [@Joyingeth][bottle] | 玻璃瓶里的体素废品船和垃圾堡垒，一条提示词，原生 JS，不用任何库 | 下方的结果 | GPT-6.3 Astra，上方的结果 | "Same idea, two models …… Watch the moment the camera pushes through the glass."（"同一个想法，两个模型……留意镜头穿过玻璃的那一瞬间。"） |
| [@birmeya][samurai] | 第三人称武士游戏，同一提示词，同样的任务 | Claude Opus 5.6 | GPT-6.3 Astra | 引用厂商数据：AutomationBench "jumped from 27.0% to 63.0%. Same $4 input, $20 output per MTok"（"从 27.0% 跃升到 63.0%。价格仍是每百万 $4 输入、$20 输出"） |
| [@vuaxviet69][storm] | "Một cơn bão bên trong chai thủy tinh"（瓶子里的风暴），同一提示词 | 浪、帆、闪电全部由代码搭出来 | GPT-6.3 Astra | "Một bên như phim, một bên như game. Bạn chọn bên nào?"（"一个像电影，一个像游戏。你选哪个？"） |

作者单独运行的记录，附上他们给出的数字：

- [@mathidenisq][mona] 让 Claude Opus 5.6 复刻《蒙娜丽莎》并展示整个过程，提示词基本就是"hacelo mejor que Astra"（做得比 Astra 更好）：不到 20 分钟画完，450,000 笔画，一笔一笔，不用图像生成器，"Quedó increíble"（"结果不可思议"）。
- [@vib3coded][f1] 做了一个彩色铅笔风格的 3D 一级方程式赛车游戏：JavaScript + Three.js，240 Hz 物理，自定义着色器和 AI 对手，"28 分钟，$9.78"，"整个游戏不到 1 MB"。
- [@Emberxbt][house] 用"$2.96"设计了一整套房子：4 个 AI 智能体分头做供电、给排水、燃气和供暖；2.4 分钟；192 米的管道、电线和风管；14 个插座、7 盏灯、5 组暖气、一台锅炉和一条到灶台的燃气管线；"0 处碰撞"。
- [@srikanthvaluri][fox] 要的是"一只奔跑的红狐，用原生 JS 和 Canvas 2D 绘制，每一帧都由代码画出来"："Time : 17 mins, Cost : $3.60"（时间 17 分钟，花费 $3.60），并称这是"目前最好的一版"。
- [@Mr_nexp][racing] 在 High 推理强度下给了一条提示词："做一个赛车游戏，每过一个检查点图形就升级一次。"结果"从 1980 年代的像素一路做到想象中的 2050 年"，"45 秒里走过 70 年的游戏进化"，"花了 2 小时"。
- [@aug5thmusic][fugue] 要求"用 LilyPond 写一首巴赫风格的管风琴赋格。"（Extra High 推理强度），得到的是"e 小调赋格"。
- [@Scratcherrrr][eyewear] 发了一条 16 秒的眼镜广告：红色背景，黑色西装，一副眼镜，四步镜头表，波波头、耳环和镜框在每个镜头里都一模一样，最后以笑声收尾。
- [@0xRhinoX][reef] 发了一段水下一镜到底——黄色小鱼、珊瑚峡谷、从镜头前游过的大白鲨、从深海升起的座头鲸——并说完整提示词在帖子里。
- [@lateascent][sfo] 让 Claude Opus 5.6"先查一下 SFO 的真实布局，然后让每个航站楼站起来，拼成一个巨型机器人到处踩踏。物理上要可信。"；它把 b、f 航站楼变成腿，a、g 变成手臂，d 登机区变成头部，控制塔变成天线，每一步跨出用 12 秒。
- [@alexboge][pelican-post] 发了"一只骑自行车的鹈鹕。尽可能做到极致。"——Claude Opus 5.6，High，"One prompt - One Shot"（一条提示词，一次成型）。

综合两类来源可以看出：Claude Opus 5.6 没有实测结果，所以每一条质量评价都来自某位作者的一次运行。对比的结论并不一致——一位作者更喜欢 GPT Ada 的品味，其余对比帖把两个模型并排展示、没有选出一个赢家——而且现有的花费数字（$2.96、$3.60、$9.78）来自三个不同的任务。一致的地方是做法：几乎每条帖子都是一条提示词、一次成型、纯代码。

## 自己重跑，再决定信不信某个对比

结果对设置非常敏感：提示词的写法、推理强度（这里作者提到的是 High 和 Extra High）、是否允许用图片或现成模型、给运行留了多少时间。[教程](tutorial.md)里"在同一条提示词上对比模型"一节展示了怎么让两个模型跑同样的文字。把提示词粘进 [Lab 文本竞技场][arena]，勾选两三个模型，或者跟着[教程](tutorial.md)走。

## 更多实测

- [Lab Evals 榜单][evals]——Artificial Analysis 数据，2026-10-19 快照。快照有日期，查最新数据请看实时榜单。
- [Lab Pelican Test][pelican]——每个模型同一提示词，同样打分，作品直接可看。
- [SandBase Lab 的全部 AI 视频合集][collections]——其他模型的同类列表。

---

Lab 数据：[Evals 榜单][evals]（Artificial Analysis，2026-10-19 快照）和 [Pelican Test][pelican]（2026-10-20 读取）。两者都早于 Claude Opus 5.6（发布于 2026-12-21）。作者数据：来自他们的帖子，已附链接，未经独立核实。等 Claude Opus 5.6 有了自己的榜单行，请更新本页。

[evals]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[pelican]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[pelican-run]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6&utm_content=run
[arena]: https://www.sandbase.ai/arena/text?models=anthropic%2Fclaude-opus-5.6&utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[collections]: https://www.sandbase.ai/lab/ai-videos?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[sneaker]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135152253741011212?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[fugue]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135170535013454137?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[bottle]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135128241396404525?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[f1]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135143573309772287?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[samurai]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135121008453710057?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[pelican-post]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135183539247419886?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[eyewear]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135136938906521836?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[reef]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135147930021490764?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[mona]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135140344006402100?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[house]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135169608998953006?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[storm]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135197775709265993?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[sfo]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135110626682839278?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[fox]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135101644681756692?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[racing]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135161433281216835?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
