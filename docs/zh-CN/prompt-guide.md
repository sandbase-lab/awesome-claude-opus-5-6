# Claude Opus 5.6 提示词写法：如何为视频给 Opus 5.6 写提示词

[English](../prompt-guide.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

Claude Opus 5.6 并不直接输出视频。它写的是代码——一个 HTML 页面，可以用 Three.js、原生 JavaScript、Canvas 2D 或纯代码写成——作者再把页面播放的过程录下来。下面的写法来自这个合集里作者随视频公开发布的提示词；随着更多作者分享自己的提示词，这份指南也会持续更新。每条示例都链接到它生成的作品。

## 1. 先说明是代码

这里最出彩的作品都在第一行就说清楚了。点明媒介——必要时连技术栈一起写明——模型就不会去调用图像或视频生成器：

- "……支撑起一个人的体重。in pure code"（纯代码完成）（[@chetaslua][sneaker]）——36 秒的运动鞋广告，一次成型。
- "JavaScript + Three.js。240 Hz 物理，自定义着色器和 AI 对手。全部由代码生成"（[@vib3coded][f1]）。
- "一只奔跑的红狐，用原生 JS 和 Canvas 2D 绘制。每一帧都由代码画出来"（[@srikanthvaluri][fox]）。
- "没有任何手绘。一条提示词，原生 JS，不用任何库。"（[@Joyingeth][bottle]）。
- 不用图片，也不用现成的 3D 模型："từng con sóng / cánh buồm / tia sét đều dựng bằng code"——每一道浪、每一面帆、每一道闪电都由代码搭出来（[@vuaxviet69][storm]）。
- "sin generador de imágenes"——没有图像生成器，450,000 笔画，一笔一笔画出来（[@mathidenisq][mona]）。

## 2. 把作品写成按顺序推进的序列

写了镜头表或分步流程的帖子，拿到的作品都按顺序完整播放。把顺序写下来：

- 先鞋面，再鞋底，最后揭晓："一根绷紧的线一排一排织出鞋面，然后编织面与鞋底结合。刚性鞋楦抽出时鞋子塌下去，随后回弹恢复形状，支撑起一个人的体重"（[@chetaslua][sneaker]）。
- 用箭头写明的镜头表："→ 侧脸特写，接着全身，然后她坐上凳子 / → 摘下眼镜，透过镜片直视镜头 / → …… 最后像片场有人说了句好笑的话那样笑起来"（[@Scratcherrrr][eyewear]）。
- 一个连续长镜头，按顺序推进："一条黄色小鱼领着你穿过珊瑚峡谷，接着一条大白鲨从镜头前游过，一头座头鲸从深海里升上来。一镜到底"（[@0xRhinoX][reef]）。
- 指出最关键的那一刻："留意镜头穿过玻璃的那一瞬间。"（[@Joyingeth][bottle]）。

## 3. 定好美术风格，列出必须保持一致的元素

含糊的风格词会把画面交给模型自由发挥。真正做出特定质感的帖子，都写明了物件、配色和光线——如果是角色，还会写清哪些东西必须在每个镜头里保持一致：

- "彩色铅笔艺术风格"，搭配自定义着色器（[@vib3coded][f1]）。
- "红色背景，黑色西装，一副眼镜"，以及"波波头、耳环和镜框在每一个镜头里都保持一模一样"（[@Scratcherrrr][eyewear]）。
- 一句话写完整个场景："一艘由废品拼成的体素船和一座垃圾堡垒困在玻璃瓶里，在暴风雨中漂流，有雨、绿光和炮火"（[@Joyingeth][bottle]）。
- 告诉模型该看哪里："留意透过水面的光，以及近景里的鲨鱼牙齿"（[@0xRhinoX][reef]）。
- 做游戏时，场景设定本身就完成了美术指导："金色草丛里的强盗、红枫、鸟居，以及山上的低垂太阳"（[@birmeya][samurai]）。

## 4. 写清数字，必要时把任务拆给多个智能体

把事后再核对时能用上的数量、频率和时长写进去。还有几位作者把工作同时分给多路任务来做：

- "4 个 AI 智能体分工：供电、给排水、燃气、供暖。2.4 分钟后每根管道、电线和风管都到位了，总共 192 米。14 个插座、7 盏灯、5 组暖气、一台锅炉、一条到灶台的燃气管线。0 处碰撞，没有任何一根管道穿过电线。"（[@Emberxbt][house]）——这些数字就是需求单，"0 处碰撞"就是验收条件。
- "240 Hz 物理，自定义着色器和 AI 对手"（[@vib3coded][f1]）。
- "每一步跨出用 12 秒"（[@lateascent][sfo]）。
- "运动鞋广告，36 秒"（[@chetaslua][sneaker]）。
- "450.000 trazos, uno por uno"——450,000 笔画，一笔一笔（[@mathidenisq][mona]）。

## 5. 给它真实的专业语境：记谱法、工种词汇、真实平面图

当作品要模拟真实工作时，把真实的格式交给它，或者让它自己去查。剩下的模型会补上：

- "用 LilyPond 写一首巴赫风格的管风琴赋格。"（[@aug5thmusic][fugue]）——输出格式本身就是提示词。
- 用工程师的说法点明工种和部件：供电、给排水、燃气、供暖、锅炉、到灶台的燃气管线（[@Emberxbt][house]）。
- "先查一下 SFO 的真实布局，然后让每个航站楼站起来，拼成一个巨型机器人到处踩踏。物理上要可信。"（[@lateascent][sfo]）——作者说它真的调出了航站楼平面图，把 b 和 f 变成腿，a 和 g 变成手臂，d 登机区变成头部，控制塔变成天线。

## 6. 说明可以做到什么程度，并注明推理强度

这里一些最好的结果来自一条很短的提示词，加上"可以继续做下去"的许可：

- "一只骑自行车的鹈鹕。尽可能做到极致。"——Claude Opus 5.6，High，"One prompt - One Shot"（[@alexboge][pelican]）。这是作者自己做的鹈鹕，不是 Lab 的 Pelican Test；Lab 的测试里目前还没有 Claude Opus 5.6 的数据。
- 在 High 推理强度下只给一条提示词："做一个赛车游戏，每过一个检查点图形就升级一次。"结果"从 1980 年代的像素一路做到想象中的 2050 年……花了 2 小时"（[@Mr_nexp][racing]）。
- 明确标注推理强度的一首赋格："用 LilyPond 写一首巴赫风格的管风琴赋格。"（Extra High 推理强度）（[@aug5thmusic][fugue]）。
- 哪怕只是"hacelo mejor que Astra"（做得比 Astra 更好），也成了一条《蒙娜丽莎》复刻作品的提示词，耗时不到 20 分钟（[@mathidenisq][mona]）。

## 7. 预估耗时和花费：从几分钟到几小时

这个合集里作者报告的运行时长从几分钟到两小时不等，有三位作者写出了花费：

- 整套房屋设计：2.4 分钟，$2.96（[@Emberxbt][house]）。
- 奔跑的红狐：17 分钟，$3.60（[@srikanthvaluri][fox]）。
- 450,000 笔画的《蒙娜丽莎》：不到 20 分钟（[@mathidenisq][mona]）。
- 3D 一级方程式游戏，文件"不到 1 MB"：28 分钟，$9.78（[@vib3coded][f1]）。
- 检查点升级画面的赛车游戏：2 小时（[@Mr_nexp][racing]）。
- SandBase 的标价是每百万输入 token $4、每百万输出 token $20，缓存读取按输入价的 0.05 倍计费。每次响应里的 `usage` 字段能看到实际计费情况。

## 录制页面

[`scripts/record.mjs`](../scripts/record.mjs) 会按你指定的尺寸打开页面，录制 N 秒，然后转成 H.264 MP4（见[教程](tutorial.md#4-把页面变成视频)）。在提示词里要求自动播放的镜头运动或固定时长的循环，这样就不依赖鼠标操作。

## 一个可以直接用的提示词模板

```text
把 [主题] 做成一个可以直接从磁盘打开的、自包含的 HTML 文件。

媒介：[原生 JavaScript + Canvas 2D / Three.js / 两者都用]。全部由代码生成：
不用图像生成器，不用外部素材。
画面：[风格，例如彩色铅笔 / 体素 / 电影感]，[配色、光线、氛围]。
序列：[镜头 1] → [镜头 2] → [镜头 3]。加载后自动播放一段 [12] 秒的镜头运动，然后循环。
数字：[必须遵守的数量、频率和时长：秒数、插座数、帧数、0 处碰撞]。
交互：[拖动 = ……，点击 = ……，按键 = ……]（只在做游戏或演示时填写）。

技术：
- 不用外部图片、字体或音频：纹理用代码生成，声音用 Web Audio。
- 铺满视口，不滚动，[60] fps。
- 完成前自查：页面加载时控制台零报错，每个控件都能用。
- 只返回完整的 HTML，从 <!DOCTYPE html> 到 </html>。不要省略。
```

可以在 [Lab 文本竞技场][arena] 把它同时跑在 Opus 5.6 和其他模型上，或者按[教程](tutorial.md)通过 API 调用。

## 设置

- **输出预算。** README 里的 curl 示例设置了 128,000 `max_tokens`。运行 `npx -y @sandbaseai/cli inspect anthropic/claude-opus-5.6` 查看当前限制和价格。
- **推理强度。** 注明了推理强度的作者用的是 High（[@alexboge][pelican]、[@Mr_nexp][racing]）和 Extra High（[@aug5thmusic][fugue]）。这个合集里耗时较长的运行从 17 分钟到 2 小时不等。
- **一次成型还是反复迭代。** 这里几乎每条帖子都是一条提示词、一次成型："One prompt - One Shot"（[@alexboge][pelican]）、"Same idea, two models …… One prompt, vanilla JS, no libraries"（[@Joyingeth][bottle]）、"ONE prompt on High effort"（[@Mr_nexp][racing]）。有一位作者则改为同时开四个智能体（[@Emberxbt][house]）。

---

引文均为署名作者的简短摘录；完整提示词和视频请点击链接查看。西班牙语和越南语译文由我们翻译。

[sneaker]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135152253741011212?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[fugue]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135170535013454137?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[bottle]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135128241396404525?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[f1]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135143573309772287?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[samurai]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135121008453710057?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[pelican]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135183539247419886?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[eyewear]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135136938906521836?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[reef]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135147930021490764?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[mona]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135140344006402100?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[house]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135169608998953006?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[storm]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135197775709265993?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[sfo]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135110626682839278?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[fox]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135101644681756692?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[racing]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135161433281216835?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[arena]: https://www.sandbase.ai/arena/text?models=anthropic%2Fclaude-opus-5.6&utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
