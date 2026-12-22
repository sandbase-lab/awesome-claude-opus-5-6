# Claude Opus 5.6 教程：从提示词到视频

[English](../tutorial.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

四步把一条提示词变成一个 MP4 视频。Opus 5.6 写出一个网页，你播放它并录下来。

## 1. 从喜欢的视频出发

打开[合集](../../README.zh-CN.md)里的任意标题，进入它在 [SandBase Lab][lab] 的页面：视频、原帖，以及作者分享过的提示词。点 **复刻**。Lab 会在文本竞技场中加载这条帖子并选中 Claude Opus 5.6。登录、运行，就能拿回 HTML 和实时预览。

作者没公开提示词？用[提示词写法](prompt-guide.md)自己写一条，里面有填空模板。

## 2. 在同一条提示词上对比模型

在[文本竞技场][arena]里，在 Opus 5.6 旁边再加一两个模型（比如 `anthropic/claude-opus-5.5`、`openai/gpt-6.1-sol` 或 `google/gemini-4-argon`），运行一次。每个模型拿到的是同样的文字，每条结果都会显示自己的花费和耗时。

这个合集里的作者大多把 Opus 5.6 和 GPT-6.3 Astra 放在一起跑——四条附提示词的同提示词对比帖里有三条点名了它——还有一条对比的是 GPT Ada；本列表发布时 GPT-6.3 Astra 和 GPT Ada 都不在 Lab 的榜单上，所以想试它们得自己去竞技场。截至写作时，这里的 131 条视频里有 32 条属于"测试对比"分类。想按自己的任务核实[模型对比页](model-comparison.md)里的说法，竞技场也是最快的办法。

## 3. 或者直接调用 API

Claude Opus 5.6 在 SandBase 上的模型 ID 是 `anthropic/claude-opus-5.6`，兼容 OpenAI 接口。

1. 在[控制台][keys]创建一个 Key 并导出：`export SANDBASE_API_KEY="<你的 SandBase Key>"`
2. 把提示词保存为 `prompt.txt`。
3. 运行：

```bash
jq -n --rawfile prompt prompt.txt '{
  model: "anthropic/claude-opus-5.6",
  max_tokens: 128000,
  messages: [{role: "user", content: $prompt}]
}' |
curl -sS --max-time 3600 https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- > response.json

jq -r '.choices[0].message.content' response.json | sed '/^```/d' > claude-opus.html
jq '.usage' response.json
```

- `max_tokens: 128000`：一个自包含的页面可以很长。有作者的 3D 一级方程式游戏跑了 28 分钟后输出"不到 1 MB"，整套房屋设计包含 192 米管道、电线和风管；如果响应中途被截断，就提高上限。`npx -y @sandbaseai/cli inspect anthropic/claude-opus-5.6` 能看到当前限制。
- `--max-time 3600`：这个合集里作者报告的构建耗时从 2.4 分钟到 2 小时（[@Emberxbt][house]、[@Mr_nexp][racing]）；17 分钟的红狐（[@srikanthvaluri][fox]）和 28 分钟的赛车游戏（[@vib3coded][f1]）在两者之间。有些页面还会从 CDN 加载资源，这个示例没有处理这种情况。
- `sed '/^```/d'` 用来去掉模型偶尔加上的 Markdown 代码围栏。
- `usage` 显示实际计费的 token 数。输入每百万 token $4，输出每百万 token $20，缓存读取按输入价的 0.05 倍计费；价格见[模型页][model]。
- 推理强度：提到了设置的作者用的是 High（[@alexboge][pelican]、[@Mr_nexp][racing]）或 Extra High（[@aug5thmusic][fugue]）。加这个字段之前，先运行 `npx -y @sandbaseai/cli inspect anthropic/claude-opus-5.6` 确认支持的请求字段。

用浏览器打开 `claude-opus.html`。如果是空白页，打开开发者控制台看看：常见原因是文件被截断（提高 `max_tokens`），或者某个库没加载成功（要求全部内联，或者只用原生 JavaScript）。

### 用 SandBase CLI 调用

同样的调用也可以通过 [SandBase CLI](https://www.npmjs.com/package/@sandbaseai/cli) 完成，它同样读取 `SANDBASE_API_KEY`：

```bash
npx -y @sandbaseai/cli@latest inspect anthropic/claude-opus-5.6   # 输入字段和价格，免费
jq -n --rawfile prompt prompt.txt '{max_tokens: 128000, messages: [{role: "user", content: $prompt}]}' > input.json
npx -y @sandbaseai/cli@latest run sandbase_anthropic_claude_opus_5_6 -f input.json --timeout 3600 -o result.json
```

`-o result.json` 会保存响应；页面内容在助手消息里，和走 API 时一样。

## 4. 把页面变成视频

大多数作者是直接录屏。想每次都录出一模一样的片段，可以用 [`scripts/record.mjs`](../scripts/record.mjs) 无头录制：

```bash
npm i -D playwright@1.56.1
npx playwright install chromium          # 或者用本机已装的 Chrome：export RECORD_CHANNEL=chrome
node scripts/record.mjs claude-opus.html claude-opus.mp4 12 1920 1080   # 1080p 录制 12 秒
```

它会按你给的尺寸打开页面，录制指定的秒数，再用 ffmpeg 转成 H.264 MP4。想要更干净的效果，就在提示词里要求自动播放的镜头运动或固定时长的循环（见[提示词写法：录制页面](prompt-guide.md#录制页面)），这样就不依赖鼠标操作。

想要声音？录制脚本只录画面，音频在剪辑时再加。如果页面本身会发声，要录的是标签页音频，而不是麦克风。

这个列表里很多视频都来自一条提示词、一次成型："One prompt - One Shot"（[@alexboge][pelican]）、"One prompt, vanilla JS, no libraries"（[@Joyingeth][bottle]）、"ONE prompt on High effort"（[@Mr_nexp][racing]）。也有一位作者改为把工作分给四个智能体（[@Emberxbt][house]）。

## 安全地运行生成的代码

这些 HTML 是你没读过的代码。单文件页面直接从磁盘打开通常问题不大，但它仍可能加载脚本、发出网络请求。对任何不放心的代码，或者想批量自动运行页面，用 [SandBase Sandbox][sandbox]：一个隔离环境，有时限，访问不到你的文件或密钥。

## 分享你的作品

把视频、提示词一起发到 X 并提及 Claude Opus 5.6。想让它出现在这里，[提交作品](https://github.com/sandbase-lab/awesome-claude-opus-5-6/issues/new?template=submit-video.yml)；通过的帖子会加入 Lab 合集，并在下一次每日同步后出现在本列表中。

[lab]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[arena]: https://www.sandbase.ai/arena/text?models=anthropic%2Fclaude-opus-5.6&utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[keys]: https://www.sandbase.ai/console/keys?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[model]: https://www.sandbase.ai/model/anthropic/claude-opus-5.6?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[sandbox]: https://www.sandbase.ai/landing/sandbox?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[house]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135169608998953006?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[fox]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135101644681756692?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[f1]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135143573309772287?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[racing]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135161433281216835?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[pelican]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135183539247419886?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[bottle]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135128241396404525?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
[fugue]: https://www.sandbase.ai/lab/ai-videos/claude-opus-5-6/2135170535013454137?utm_source=github&utm_medium=docs&utm_campaign=awesome-claude-opus-5-6
