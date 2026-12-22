# Claude Opus 5.6 vs. GPT-6.3 Astra, GPT Ada and Claude Opus 5.5

English · [简体中文](zh-CN/model-comparison.md) · [← Back to the collection](../README.md)

Two kinds of evidence, kept apart:

1. **What we measured.** The Lab [Evals boards][evals] show Artificial Analysis data, and the Lab [Pelican Test][pelican] runs the same fixed prompt on every model and scores the result. Small samples, but the same conditions for everyone.
2. **What creators reported.** Head-to-heads posted on X with their own prompts, costs and times. Useful context, not verified by us.

Claude Opus 5.6 was released on December 21, 2026, after both Lab reads quoted on this page (Evals snapshot 2026-10-19, Pelican Test read 2026-10-20). That matters for reading the numbers: **there is no measured score for Claude Opus 5.6 yet**, and everything below the line is either the previous generation's dated row or a creator's own run.

## What we measured: Lab Evals boards

**There is no Claude Opus 5.6 row on any Lab Evals board.** The boards read the Artificial Analysis snapshot of 2026-10-19 (index v4.3, 705 models), two months before Opus 5.6 existed, so nothing on this page can place it against the frontier. The previous generation is there, which is the closest measured reference point that exists:

| Model (row on the board) | Intelligence Index | Coding | Agentic | Output speed | Cost per task |
|---|---|---|---|---|---|
| **Claude Opus 5.6** | **not on the board** | — | — | — | — |
| Claude Opus 5.5 (Max) | 57.6 (#1) | not on the board | not on the board | 98 tok/s (#187) | $5.98 (#188) |
| Gemini 4 Argon (High) | 52.6 (#9) | — | — | not on the board | $1.99 (#158) |
| GPT-6.1 Sol (Max) | 51.8 (#13) | — | — | 60 tok/s (#281) | $0.724 (#112) |
| DeepSeek V4.1 Flash 1017 (Max) | 45.1 (#36) | — | — | 230 tok/s (#33) | $0.262 (#74) |
| GLM-5.3 (Max) | 44.8 (#38) | 74.8 (#29) | 53.1 (#8) | 95 tok/s (#194) | $2.01 (#160) |
| Kimi K3 (Max) | 43.6 (#45) | 76.2 (#20) | 50.0 (#22) | 42 tok/s (#337) | $2.00 (#159) |
| Claude Haiku 5.5 (Max) | 43.4 (#46) | — | — | 232 tok/s (#31) | $0.213 (#67) |

What this says, and what it doesn't:

- **Nothing about Claude Opus 5.6's score.** The previous Claude Opus tops this snapshot at 57.6 on the Intelligence Index, but that is Claude Opus 5.5. GPT-6.3 Astra and GPT Ada, the rivals creators ran against, have no row in the tables quoted here; they are creator-named comparisons, not rows from this board. Until Artificial Analysis measures Opus 5.6, treat every "beats Astra" claim on X as a creator's single run.
- **The price column spans more than 25x.** Cost per task runs from $0.213 for Claude Haiku 5.5 and $0.262 for DeepSeek V4.1 Flash 1017 up to $5.98 for Claude Opus 5.5. Claude Opus 5.6 lists at $4 per million input tokens and $20 per million output tokens on SandBase; per-task cost depends on how many tokens a task takes, so compare only runs that report `usage`.
- **No coding or agentic row for most of the field.** Only Kimi K3, GLM-5.3 and MiniMax-M3 have coding rows here, and only Kimi K3 and GLM-5.3 have agentic rows. Agent-style results are creator-run for that reason.

## What we measured: Lab Pelican Test

The [Pelican Test][pelican] asks each model for an SVG of a pelican riding a bicycle, once static and once animated (wheels spin, legs pedal, CSS/SMIL only). The page is rendered to PNG and scored 0 to 5 by an LLM judge on four questions: recognizable, actually riding, a bike that works, looks good. Cost is the real billed amount on SandBase.

**There is no Claude Opus 5.6 row on the Pelican Test.** Leaderboard rows from the [live leaderboard][pelican] on 2026-10-20 (22 models, 128 results), before Opus 5.6 was released:

| Rank | Model | Results | Score | Renders | Animation moves | Avg cost |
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

What this says:

- **The best Anthropic row is the previous generation.** Claude Opus 5.5 scored 3.46, rank 4 of 22, at $0.223 a drawing — below openai/gpt-6.1-sol (3.79) and google/gemini-4-argon (3.75). Opus 5.6 has not been run on this test yet.
- **A pair of creator pelicans is not this test.** [@alexboge][pelican-post] posted "A pelican riding a bicycle. Take it as far as it can possibly go." from Claude Opus 5.6 High, one prompt, one shot; the post does not claim the Lab test's static-plus-animated SVG format.
- **Sample size.** The leaders here have 2 to 6 results each. [Run it yourself][pelican-run] to add rows.

## What creators reported

Same-prompt comparisons posted on X. Numbers are as the creator stated them: one run each, different tools and prompts, sometimes an explicit effort setting. Click through to watch both results. GPT-6.3 Astra appears in three of the four comparison posts whose prompts are shared; GPT Ada in one.

| Creator | Task | Claude Opus 5.6 | Rival | Creator's verdict |
|---|---|---|---|---|
| [@chetaslua][sneaker] | 36-second sneaker commercial, same prompt, one shot | "in pure code" | GPT Ada, same prompt | "i would believe a real brand paid for Ada / it has taste that opus lack" |
| [@Joyingeth][bottle] | Voxel scrap ship and junk fortress in a glass bottle, one prompt, vanilla JS, no libraries | Bottom result | GPT-6.3 Astra, top result | "Same idea, two models … Watch the moment the camera pushes through the glass." |
| [@birmeya][samurai] | Third-person samurai game, same prompt, same task | Claude Opus 5.6 | GPT-6.3 Astra | Quotes a vendor figure: AutomationBench "jumped from 27.0% to 63.0%. Same $4 input, $20 output per MTok" |
| [@vuaxviet69][storm] | "Một cơn bão bên trong chai thủy tinh" (a storm inside a glass bottle), same prompt | Waves, sails and lightning built in code | GPT-6.3 Astra | "Một bên như phim, một bên như game. Bạn chọn bên nào?" ("One like a film, one like a game. Which do you choose?") |

Solo runs, with the numbers the creator gave:

- [@mathidenisq][mona] asked Claude Opus 5.6 to recreate the Mona Lisa and show the whole process, with a prompt that was basically "hacelo mejor que Astra" ("do it better than Astra"): painted in under 20 minutes, 450,000 strokes one by one, no image generator, "Quedó increíble" ("It came out incredible").

- [@vib3coded][f1] built a 3D Formula 1 racing game in a colored pencil art style: JavaScript + Three.js, 240 Hz physics, custom shaders and AI opponents, "28 minutes and $9.78", "the entire game is under 1 MB".
- [@Emberxbt][house] designed a whole house "for $2.96": 4 AI agents split power, plumbing, gas and heating; 2.4 minutes; 192 meters of pipe, wire and duct; 14 outlets, 7 lights, 5 radiators, a boiler and a gas line to the stove; "0 clashes".
- [@srikanthvaluri][fox] asked for "a running red fox in plain JS and Canvas 2D, every frame drawn in code": "Time : 17 mins, Cost : $3.60", and called it the "best one so far".
- [@Mr_nexp][racing] gave "ONE prompt on High effort": "Build a racing game where every checkpoint upgrades the graphics." It went "from 1980s pixels to an imagined 2050", "70 years of gaming evolution in 45 seconds", and "took 2 hours".
- [@aug5thmusic][fugue] asked for "In LilyPond, write a fugue for organ in the style of Bach." (Extra High effort) and got "Fugue in E minor".
- [@Scratcherrrr][eyewear] posted a 16-second eyewear campaign: red backdrop, black suit, one pair of glasses, a four-step shot list, the bob, earrings and frames identical in every shot, ending laughing.
- [@0xRhinoX][reef] posted an underwater one-take — yellow fish, coral canyon, a great white past the lens, a humpback from the deep — and said the full prompt is in the post.
- [@lateascent][sfo] asked Claude Opus 5.6 to "research the real layout of sfo, then make every terminal stand up into one giant robot and stomp around. keep the physics credible."; it turned terminals b and f into legs, a and g into arms, boarding area d into the head, the control tower into the antenna, and gave each stride 12 seconds.
- [@alexboge][pelican-post] posted "A pelican riding a bicycle. Take it as far as it can possibly go." — Claude Opus 5.6 High, "One prompt - One Shot".

The pattern across both sources: there is no measured result for Claude Opus 5.6, so every quality claim comes from a creator's single run. The comparisons do not agree on a winner — one creator preferred GPT Ada's taste, and the other comparison posts showed the two models side by side without picking a winner — and the cost figures that exist ($2.96, $3.60, $9.78) come from three different tasks. What is consistent is the setup: almost every post is one prompt, one shot, in code.

## Rerun before you trust a comparison

Results move a lot with the setup: prompt wording, effort setting (High and Extra High are the ones creators name here), whether images or prebuilt models are allowed, and how long a run is given. The Arena row of the [tutorial](tutorial.md) shows how to put two models on the same words. Paste a prompt into the [Lab text arena][arena] with two or three models selected, or follow the [tutorial](tutorial.md).

## More measurements

- [Lab Evals boards][evals] — Artificial Analysis data, snapshot 2026-10-19. The snapshot is dated; check the live board for a newer row.
- [Lab Pelican Test][pelican] — same prompt on every model, scored the same way, with the drawings on screen.
- [All AI video collections on SandBase Lab][collections] — the same list for other models.

---

Lab data: [Evals boards][evals] (Artificial Analysis, snapshot 2026-10-19) and [Pelican Test][pelican] (read 2026-10-20). Both predate Claude Opus 5.6 (released 2026-12-21). Creator data: their posts, linked; not independently verified. Update this page when Claude Opus 5.6 gets its own rows.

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
