# Claude Opus 5.6 tutorial: from prompt to video

English · [简体中文](zh-CN/tutorial.md) · [← Back to the collection](../README.md)

From a prompt to an MP4 in four steps. Opus 5.6 writes a web page; you play it and record it.

## 1. Start from a video you like

Open any title in the [collection](../README.md) to reach its page on [SandBase Lab][lab]: the video, the original post and, when the creator shared one, the prompt. Press **Recreate**. Lab opens the text arena with the post loaded and Claude Opus 5.6 selected. Sign in, run it, and you get the HTML back, with a live preview.

No prompt shared? Write one with the [prompt guide](prompt-guide.md). It has a fill-in template.

## 2. Compare models on the same prompt

In the [text arena][arena], add one or two more models next to Opus 5.6 (for example `anthropic/claude-opus-5.5`, `openai/gpt-6.1-sol` or `google/gemini-4-argon`) and run once. Every model gets the same words, and each result shows its cost and time.

Creators in this collection mostly ran Opus 5.6 against GPT-6.3 Astra — three of the four prompt-shared comparison posts name it — and one against GPT Ada; GPT-6.3 Astra and GPT Ada were not on the Lab leaderboards when this list shipped, so the arena is the place to try them yourself. At the time of writing, 32 of the 131 videos here sit in the Tests & comparisons category. The arena is also the quickest way to check a claim from the [comparison page](model-comparison.md) on your own task.

## 3. Or call the API

Claude Opus 5.6 is `anthropic/claude-opus-5.6` on SandBase, OpenAI-compatible.

1. Create a key in the [console][keys] and export it: `export SANDBASE_API_KEY="<your SandBase key>"`
2. Save your prompt as `prompt.txt`.
3. Run:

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

- `max_tokens: 128000`: one self-contained page can be long. A creator's 3D Formula 1 game came out "under 1 MB" after 28 minutes, and the whole-house design carried 192 meters of pipe, wire and duct; if the response stops early, raise the limit. `npx -y @sandbaseai/cli inspect anthropic/claude-opus-5.6` shows the current limits.
- `--max-time 3600`: creator builds in this collection ran from 2.4 minutes to 2 hours ([@Emberxbt][house], [@Mr_nexp][racing]); the 17-minute red fox ([@srikanthvaluri][fox]) and 28-minute racing game ([@vib3coded][f1]) are in between. Some pages also stream from a CDN, which this example does not do.
- `sed '/^```/d'` removes Markdown fences if the model added them.
- `usage` shows the tokens you were billed for. Input is $4 per million tokens and output $20 per million, with cached input reads billed at 0.05x the input rate; prices are on the [model page][model].
- Effort: creators who mention a setting used High ([@alexboge][pelican], [@Mr_nexp][racing]) or Extra High ([@aug5thmusic][fugue]). Run `npx -y @sandbaseai/cli inspect anthropic/claude-opus-5.6` for the accepted request fields before adding one.

Open `claude-opus.html` in a browser. If it is blank, open the developer console: the usual causes are a truncated file (raise `max_tokens`) or a library that did not load (ask for everything inline or in plain JavaScript).

### With the SandBase CLI

The same call through the [SandBase CLI](https://www.npmjs.com/package/@sandbaseai/cli), which reads `SANDBASE_API_KEY` as well:

```bash
npx -y @sandbaseai/cli@latest inspect anthropic/claude-opus-5.6   # input fields and price, free
jq -n --rawfile prompt prompt.txt '{max_tokens: 128000, messages: [{role: "user", content: $prompt}]}' > input.json
npx -y @sandbaseai/cli@latest run sandbase_anthropic_claude_opus_5_6 -f input.json --timeout 3600 -o result.json
```

`-o result.json` saves the response; the page is in the assistant message, as with the API.

## 4. Turn the page into a video

Most creators screen-record the page. To get the same clip every time, record it headlessly with [`scripts/record.mjs`](../scripts/record.mjs):

```bash
npm i -D playwright@1.56.1
npx playwright install chromium          # or use your installed Chrome: export RECORD_CHANNEL=chrome
node scripts/record.mjs claude-opus.html claude-opus.mp4 12 1920 1080   # 12 seconds at 1080p
```

It opens the page at the size you give, records for that many seconds, and converts to H.264 MP4 with ffmpeg. For a clean result, ask in the prompt for an autoplay camera move or a fixed-length loop (see [prompt guide: recording the page](prompt-guide.md#recording-the-page)), so nothing depends on a mouse.

Want sound? The recording is picture only, so add audio in the edit. If the page itself plays sound, capture the tab audio, not the microphone.

Many videos in this list came from a single prompt, one shot: "One prompt - One Shot" ([@alexboge][pelican]), "One prompt, vanilla JS, no libraries" ([@Joyingeth][bottle]), "ONE prompt on High effort" ([@Mr_nexp][racing]). One creator split the work across four agents instead ([@Emberxbt][house]).

## Run generated code safely

The HTML is code you haven't read. Opening it from disk is usually fine for a single-file page, but it can still load scripts and make network requests. For anything you don't trust, or to run many pages automatically, use a [SandBase Sandbox][sandbox]: an isolated environment with a time limit and no access to your files or keys.

## Share it

Post your video on X with the prompt and mention Claude Opus 5.6. To have it added here, [submit it](https://github.com/sandbase-lab/awesome-claude-opus-5-6/issues/new?template=submit-video.yml); accepted posts go into the Lab collection and show up in this list on the next daily sync.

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
