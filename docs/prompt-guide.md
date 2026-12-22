# Claude Opus 5.6 prompt guide: how to prompt Opus 5.6 for video

English · [简体中文](zh-CN/prompt-guide.md) · [← Back to the collection](../README.md)

Claude Opus 5.6 doesn't output video. It writes code — an HTML page with Three.js, vanilla JavaScript, Canvas 2D or plain code — and the creator records that page playing. The patterns below come from the prompts creators posted with their videos in this collection; the guide grows with the collection as more creators share theirs. Each example links to the video it produced.

## 1. Say it is code

The strongest pieces here say so in the first line. Naming the medium — and the stack, when it matters — tells the model not to reach for an image or video generator:

- "...take a person's weight. in pure code" ([@chetaslua][sneaker]) — a 36-second sneaker commercial, one shot.
- "JavaScript + Three.js. 240 Hz physics, custom shaders and AI opponents. Everything generated through code" ([@vib3coded][f1]).
- "a running red fox in plain JS and Canvas 2D. Every frame is drawn in code" ([@srikanthvaluri][fox]).
- "Nothing hand-drawn. One prompt, vanilla JS, no libraries." ([@Joyingeth][bottle]).
- No images and no prebuilt 3D models: "từng con sóng / cánh buồm / tia sét đều dựng bằng code" — every wave, sail and lightning bolt built in code ([@vuaxviet69][storm]).
- "sin generador de imágenes" — 450,000 strokes, one by one, with no image generator ([@mathidenisq][mona]).

## 2. Write the piece as an ordered sequence

Posts that relied on a shot list or a step-by-step process got a piece that plays through in order. Write the order down:

- Thread first, then sole, then the reveal: "One taut thread knits the upper row by row, then the knit bonds to the sole. The shoe collapses as the rigid mold slides out, springs back into shape and takes a person's weight" ([@chetaslua][sneaker]).
- An explicit shot list, written with arrows: "→ profile close-up, then full body, then she sits on a stool / → lowers the glasses and looks right through the lens / → ... ends laughing like someone on set just said something funny" ([@Scratcherrrr][eyewear]).
- One continuous take, in order: "a yellow fish leads you through a coral canyon, then a great white swims right past the lens and a humpback comes up out of the deep. all one take" ([@0xRhinoX][reef]).
- Point at the moment that matters: "Watch the moment the camera pushes through the glass." ([@Joyingeth][bottle]).

## 3. Art-direct the look, and list what must stay identical

Vague style words leave the look to the model. The posts that hit a specific look name the objects, palette and lighting — and, for a character, what has to stay the same across shots:

- "a colored pencil art style", with custom shaders ([@vib3coded][f1]).
- "Red backdrop, black suit, one pair of glasses", and "the bob, the earrings and the frames stay identical in every shot" ([@Scratcherrrr][eyewear]).
- A full scene brief in one sentence: "a voxel scrap ship and a junk fortress trapped inside a glass bottle, drifting through a dark storm with rain, green lights and cannon fire" ([@Joyingeth][bottle]).
- Tell the model what to look at: "look at the light coming through the water and the shark's teeth up close" ([@0xRhinoX][reef]).
- For a game, the setting does the art direction: "bandits in golden grass, red maples, torii gates and a low sun on the mountain" ([@birmeya][samurai]).

## 4. Put the numbers in, and split the job across agents

Write down the counts, rates and durations you can check afterwards. Several creators also gave the model several jobs to run at once:

- "4 AI agents split the job: power, plumbing, gas, heating. 2.4 minutes later every pipe, wire and duct is in. 192 meters of it. 14 outlets, 7 lights, 5 radiators, a boiler, a gas line to the stove. 0 clashes. not one pipe runs through a wire." ([@Emberxbt][house]) — the counts are the brief and "0 clashes" is the pass condition.
- "240 Hz physics, custom shaders and AI opponents" ([@vib3coded][f1]).
- "each stride takes 12 seconds" ([@lateascent][sfo]).
- "sneaker commercial, 36 seconds" ([@chetaslua][sneaker]).
- "450.000 trazos, uno por uno" — 450,000 strokes, one at a time ([@mathidenisq][mona]).

## 5. Give it the real domain: a notation, a trade vocabulary, a real floor plan

When the piece stands in for real work, hand over the real format or make it look it up. The model fills in the rest:

- "In LilyPond, write a fugue for organ in the style of Bach." ([@aug5thmusic][fugue]) — the output format is the brief.
- Trades and parts named the way an engineer would: power, plumbing, gas, heating, a boiler, a gas line to the stove ([@Emberxbt][house]).
- "research the real layout of sfo, then make every terminal stand up into one giant robot and stomp around. keep the physics credible." ([@lateascent][sfo]) — the creator reports it pulled the real terminal map, turned b and f into the legs, a and g into the arms, boarding area d into the head and the control tower into the antenna.

## 6. Say how far it may go, and name the effort setting

Some of the best results here came from a very short prompt plus permission to keep going:

- "A pelican riding a bicycle. Take it as far as it can possibly go." — Claude Opus 5.6 High, "One prompt - One Shot" ([@alexboge][pelican]). This is a creator's pelican, not the Lab Pelican Test; the Lab test has no Claude Opus 5.6 row yet.
- One prompt on High effort: "Build a racing game where every checkpoint upgrades the graphics." It went "from 1980s pixels to an imagined 2050 … This took 2 hours" ([@Mr_nexp][racing]).
- A fugue with an explicit effort setting: "In LilyPond, write a fugue for organ in the style of Bach." (Extra High effort) ([@aug5thmusic][fugue]).
- Even "hacelo mejor que Astra" ("do it better than Astra") worked as the brief for a Mona Lisa recreation that took under 20 minutes ([@mathidenisq][mona]).

## 7. Budget the run: minutes to hours, and the bill

Creator-reported runs in this collection range from a couple of minutes to two hours, and three creators stated their cost:

- 2.4 minutes and $2.96 for the whole-house design ([@Emberxbt][house]).
- 17 minutes and $3.60 for the running red fox ([@srikanthvaluri][fox]).
- Under 20 minutes for the 450,000-stroke Mona Lisa ([@mathidenisq][mona]).
- 28 minutes and $9.78 for the 3D Formula 1 game, "under 1 MB" ([@vib3coded][f1]).
- 2 hours for the checkpoint-upgrade racing game ([@Mr_nexp][racing]).
- The SandBase list price is $4 per million input tokens and $20 per million output tokens, with cached input reads billed at 0.05x the input rate. Check the `usage` block of each response to see what you were billed.

## Recording the page

[`scripts/record.mjs`](../scripts/record.mjs) opens the page at the size you give, records for N seconds and converts to H.264 MP4 (see the [tutorial](tutorial.md#4-turn-the-page-into-a-video)). Ask for an autoplay camera move or a fixed-length loop in the prompt so nothing depends on a mouse.

## A prompt to start from

```text
Build [subject] as ONE self-contained HTML file that opens directly from disk.

Medium: [plain JavaScript + Canvas 2D / Three.js / both]. Everything generated in code:
no image generator, no external assets.
Look: [style, e.g. colored pencil / voxel / cinematic], [palette, lighting, mood].
Sequence: [shot 1] → [shot 2] → [shot 3]. Autoplay a [12]-second camera move on load, then loop.
Numbers: [the counts, rates and durations it must respect: seconds, outlets, frames, 0 clashes].
Interaction: [drag = …, click = …, keys = …] (only if it is a game or demo).

Technical:
- No external images, fonts or audio: generate textures in code, sound with Web Audio.
- Fill the viewport, no scrolling, [60] fps.
- Before you finish, check that the page loads with zero console errors and that every control works.
- Return only the complete HTML, from <!DOCTYPE html> to </html>. Do not abbreviate.
```

Try it on the [Lab text arena][arena] to run it on Opus 5.6 and other models side by side, or with the API in the [tutorial](tutorial.md).

## Settings

- **Output budget.** The README's curl example asks for 128,000 `max_tokens`. Check `npx -y @sandbaseai/cli inspect anthropic/claude-opus-5.6` for the current limits and price.
- **Reasoning effort.** Creators who named a setting used High ([@alexboge][pelican], [@Mr_nexp][racing]) and Extra High ([@aug5thmusic][fugue]). Longer runs in this collection took 17 minutes to 2 hours.
- **One shot vs. iteration.** Almost every post here is one prompt, one shot: "One prompt - One Shot" ([@alexboge][pelican]), "Same idea, two models … One prompt, vanilla JS, no libraries" ([@Joyingeth][bottle]), "ONE prompt on High effort" ([@Mr_nexp][racing]). One creator ran four agents in parallel instead ([@Emberxbt][house]).

---

Quotes are short excerpts credited to their authors; follow the links for full prompts and videos. Translations from Spanish and Vietnamese are ours.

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
