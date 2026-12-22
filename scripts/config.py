"""Every model-specific value for this list. The other scripts are generic and read from here."""
import os

ORIGIN = os.environ.get('LAB_ORIGIN', 'https://www.sandbase.ai').rstrip('/')
SITE = 'https://www.sandbase.ai'  # public links in READMEs and docs always use the canonical host

SLUG = 'claude-opus-5-6'
REPO = 'sandbase-lab/awesome-claude-opus-5-6'

CFG = dict(
    slug=SLUG,
    name='Claude Opus 5.6',
    short='Opus 5.6',  # how the prose refers to the model after the first mention
    vendor='Anthropic',
    model_id='anthropic/claude-opus-5.6',
    repo=REPO,
    repo_url=f'https://github.com/{REPO}',
    campaign='awesome-claude-opus-5-6',
    lab_collection=f'{SITE}/lab/ai-videos/{SLUG}',
    lab_data=f'{ORIGIN}/lab/data/ai-videos/{SLUG}.json',
    media_prefix=f'{SITE}/lab/media/x/{SLUG}/',
    model_page=f'{SITE}/model/anthropic/claude-opus-5.6',
    arena=f'{SITE}/arena/text?models=anthropic%2Fclaude-opus-5.6',
    evals=f'{SITE}/leaderboards',
    pelican=f'{SITE}/arena/pelican-test',
    keys=f'{SITE}/console/keys',
    sandbox=f'{SITE}/landing/sandbox',
    lab_home=f'{SITE}/lab/',
    all_collections=f'{SITE}/lab/ai-videos',
    user_agent=f'awesome-claude-opus-5-6-sync/1.0 (+https://github.com/{REPO})',
    html_out='claude-opus.html',
    # Output limit for the curl example. Creators in this collection report builds running from
    # 2.4 minutes to 2 hours and pages of hundreds of thousands of strokes; 128,000 leaves room
    # for a long one-shot page. `sandbase inspect anthropic/claude-opus-5.6` reported no output
    # cap when the list shipped, so max_tokens_limit stays None rather than inventing one.
    max_tokens=128000,
    max_tokens_limit=None,
    context_length=1000000,
    guide_patterns=7,  # numbered sections in docs/prompt-guide.md
    banner_title='Awesome Claude Opus 5.6',
    banner_sub='Videos · prompts · tutorial · model comparison',
    # Finished pieces only on the banner: no comparisons or other models' names.
    banner_skip=('vs', 'versus', 'comparison', 'compar', 'benchmark', 'test', 'opus', 'sonnet',
                 'haiku', 'gpt', 'gemini', 'argon', 'deepseek', 'kimi', 'grok', 'qwen', 'glm',
                 'claude'),
    not_affiliated={'en': 'Not affiliated with or endorsed by Anthropic.', 'zh-CN': '与 Anthropic 无隶属或背书关系。'},
    # No SandBase blog post on this model existed when the list shipped; build_readme.py skips
    # the reading section while this is empty — do not invent links here.
    reading=[],
)

# README and prompt-index copy. Placeholders in {braces} are filled by build_readme.py
# ({name}, {short}, {model_id}, {html_out}, links such as {lab_stats} or {model_page}, counts {n}/{a}/{p}).
# Every fact here is sourced: `sandbase inspect anthropic/claude-opus-5.6`, the Lab collection's
# own posts (linked), the Lab Pelican Test leaderboard read 2026-10-20, and the Lab Evals boards
# (Artificial Analysis snapshot 2026-10-19), which have no row for this model yet.
COPY = {
    'en': {
        'switch': 'English · [简体中文](README.zh-CN.md)',
        'tagline': 'A curated list of **Claude Opus 5.6 examples**: videos, prompts and demos made with Claude Opus 5.6, Anthropic\'s model released on December 21, 2026. 3D scenes, games, motion graphics, launch films, product UI and same-prompt comparisons, most of them written as one self-contained web page from a prompt — HTML with Three.js, vanilla JavaScript, Canvas 2D or plain code — each one credited to its creator and linked to the original post.',
        'alt': 'Awesome Claude Opus 5.6: videos, prompts, tutorial and model comparison',
        'stats': '**{n} videos** from **{a} creators** · **{p}** with the creator\'s prompt · synced daily from [SandBase Lab]({lab_stats})',
        'start': 'Start here',
        'start_rows': [
            ('Watch the videos', '[Browse by category](#contents) below, or [play them full-size on SandBase Lab]({lab_quickstart})'),
            ('Copy a prompt', '[Prompt index](docs/prompts.md): every video that comes with its prompt'),
            ('Write your own prompt', '[Prompt guide](docs/prompt-guide.md): {guide_patterns} patterns and a fill-in template'),
            ('Make a video', '[Tutorial](docs/tutorial.md): prompt → HTML → MP4, with the API, the CLI and a recording script'),
            ('Pick a model', '[Claude Opus 5.6 vs. GPT-6.3 Astra, GPT Ada and Claude Opus 5.5](docs/model-comparison.md)'),
            ('Try it now', '[Run Claude Opus 5.6 in the Lab arena]({arena_quickstart}), next to other models'),
        ],
        'goal': 'I want to…', 'where': 'Go to',
        'how': 'Click a preview to play the video. Click a title for the post, the prompt and **Recreate** on SandBase Lab. **@handle** links to the creator\'s post on X.',
        'contents': 'Contents',
        'featured': 'Featured',
        'show_all': 'Show all {n}',
        'recreate': 'Recreate a video with {name}',
        'recreate_body': [
            'Every video page on [SandBase Lab]({lab_recreate}) has a **Recreate** button: it sends the post to {short} in the Lab text arena and returns the code, ready to play in the browser.',
            '',
            'With the API, {name} is `{model_id}` on SandBase (OpenAI-compatible). Put a prompt in `prompt.txt`, create a key in the [console]({keys}), and run:',
        ],
        'recreate_after': 'Open `{html_out}` in a browser, or run it in a [SandBase Sandbox]({sandbox}) to keep generated code isolated. The call above asks for 128,000 `max_tokens`; creator builds in this collection ran from 2.4 minutes to 2 hours. Full walkthrough: [tutorial](docs/tutorial.md). Pricing: [model page]({model_page}).',
        'prompt_tag': 'prompt',
        'more': '**[See all {n} on SandBase Lab →]({lab_section})**',
        'faq': 'FAQ',
        'faq_items': [
            ('What is Claude Opus 5.6?', 'Claude Opus 5.6 is Anthropic\'s model released on December 21, 2026. On SandBase it is `{model_id}`, with a 1,000,000-token context window. The list price is $4 per million input tokens and $20 per million output tokens, and cached input reads are billed at 0.05x the input rate. Source: `sandbase inspect anthropic/claude-opus-5.6`.'),
            ('How are these Claude Opus 5.6 videos made?', 'The model doesn\'t render video. It writes a web page — HTML with Three.js, vanilla JavaScript, Canvas 2D or plain code — and the creator records the page playing. One creator asked for a sneaker commercial "in pure code" and another for a fox in "plain JS and Canvas 2D, every frame drawn in code"; no image generator or prebuilt 3D model is involved. See the [tutorial](docs/tutorial.md).'),
            ('Where do I find the prompt for a video?', 'Videos tagged **prompt** come with the creator\'s prompt on their Lab page. The [prompt index](docs/prompts.md) lists all of them.'),
            ('How do I write a good Claude Opus 5.6 prompt?', 'Name the medium (pure code, vanilla JS, Three.js or Canvas 2D), describe the piece as an ordered sequence of shots or steps, art-direct the look, and write down the numbers and rules it must respect. Say how far it may go, and ground real-world scenes in real data. Details and a template: [prompt guide](docs/prompt-guide.md).'),
            ('How do I use the Claude Opus 5.6 API?', 'On SandBase the model id is `{model_id}` on the OpenAI-compatible `/v1/chat/completions` endpoint. One key works for every model; `npx -y @sandbaseai/cli inspect anthropic/claude-opus-5.6` lists the accepted input fields and price for free. See [Recreate](#recreate) and the [model page]({model_page}).'),
            ('Is Claude Opus 5.6 better than GPT-6.3 Astra or GPT Ada?', 'Creators mostly ran it against GPT-6.3 Astra, with one against GPT Ada, and their verdicts split — one called GPT Ada the one with taste, another asked "one like a film, one like a game. Which do you choose?", and one said only "hacelo mejor que Astra" ("do it better than Astra") before calling the result incredible. There is no measured answer yet: the Lab [Evals boards]({evals}) (Artificial Analysis, snapshot 2026-10-19) and the Lab [Pelican Test]({pelican}) (read 2026-10-20) both predate Claude Opus 5.6, so neither has a row for it. The closest measured reference is Claude Opus 5.5. Details: [model comparison](docs/model-comparison.md).'),
            ('How much does one video cost?', 'Creators who stated a cost report $2.96 (a whole-house design), $3.60 (a running red fox, 17 minutes) and $9.78 (a 3D Formula 1 game, 28 minutes). The list price on SandBase is $4 per million input tokens and $20 per million output tokens; cached input reads bill at 0.05x the input rate. One creator also quoted a vendor figure of AutomationBench rising from 27.0% to 63.0% at the same $4/$20 per-million-token price.'),
            ('Can I reuse these videos?', 'No, not by default. They belong to their creators. See [MEDIA-RIGHTS](MEDIA-RIGHTS.md).'),
        ],
        'contribute': 'Suggest a video',
        'contribute_body': 'Know a Claude Opus 5.6 creation that should be here? [Open a submission]({repo_url}/issues/new?template=submit-video.yml) with the original X post. Accepted posts are added on SandBase Lab and show up here on the next daily sync. If this list helped you, a ⭐ helps others find it.',
        'credits': 'Credits & rights',
        'credits_body': [
            'Every video, prompt and post belongs to its creator. Cards credit the author and link to the original post. The MIT license covers this repository\'s scripts only. To correct a credit or remove a video, see [MEDIA-RIGHTS](MEDIA-RIGHTS.md).',
            '{not_affiliated}',
        ],
        'footer': 'Maintained by [SandBase Lab]({lab_home}) · [All AI video collections]({all_collections})',
        'p_title': 'Claude Opus 5.6 prompts',
        'p_switch': 'English · [简体中文](zh-CN/prompts.md) · [← Back to the collection](../README.md)',
        'p_intro': '{n} Claude Opus 5.6 videos whose creators shared the prompt. Open one to read the prompt, watch the video and **Recreate** it with {short} on SandBase Lab. New to prompting {short}? Start with the [prompt guide](prompt-guide.md).',
        'p_note': 'Each entry quotes the creator\'s post as published on X, where the prompt is shared. Some creators describe the task rather than pasting the whole prompt, and some put the full text in a reply or below the fold: open the post on X to read the thread. Posts keep the creator\'s language.',
        'p_watch': 'Watch',
        'p_open': 'Recreate on SandBase Lab',
    },
    'zh-CN': {
        'switch': '[English](README.md) · 简体中文',
        'tagline': '精选 **Claude Opus 5.6 案例**合集：用 Anthropic 于 2026 年 12 月 21 日发布的 Claude Opus 5.6 做出的视频、提示词和演示。包括 3D 场景、游戏、动效、发布片、产品界面和同提示词对比，大多是模型根据提示词写成的单文件网页（HTML 配 Three.js、原生 JavaScript、Canvas 2D 或纯代码），均注明作者并链接原帖。',
        'alt': 'Awesome Claude Opus 5.6：视频、提示词、教程和模型对比',
        'stats': '共 **{n} 条视频**，来自 **{a} 位创作者** · **{p} 条**附作者提示词 · 每天从 [SandBase Lab]({lab_stats}) 同步',
        'start': '从这里开始',
        'start_rows': [
            ('看视频', '在下方 [按分类浏览](#contents)，或 [在 SandBase Lab 大屏播放]({lab_quickstart})'),
            ('复制提示词', '[提示词索引](docs/zh-CN/prompts.md)：所有附带提示词的视频'),
            ('自己写提示词', '[提示词写法](docs/zh-CN/prompt-guide.md)：{guide_patterns} 条写法和一个填空模板'),
            ('做一个视频', '[教程](docs/zh-CN/tutorial.md)：提示词 → HTML → MP4，含 API、CLI 调用和录屏脚本'),
            ('选模型', '[Claude Opus 5.6 对比 GPT-6.3 Astra、GPT Ada 和 Claude Opus 5.5](docs/zh-CN/model-comparison.md)'),
            ('马上试试', '[在 Lab 竞技场运行 Claude Opus 5.6]({arena_quickstart})，和其他模型并排对比'),
        ],
        'goal': '我想…', 'where': '去这里',
        'how': '点击预览图播放视频；点击标题前往 SandBase Lab 查看原帖、提示词，并一键 **复刻**；**@作者** 链接到 X 原帖。',
        'contents': '目录',
        'featured': '精选',
        'show_all': '展开全部 {n} 条',
        'recreate': '用 {name} 复刻视频',
        'recreate_body': [
            '[SandBase Lab]({lab_recreate}) 的每个视频页都有 **复刻** 按钮：在 Lab 文本竞技场把帖子内容发给 {short}，返回可在浏览器直接播放的代码。',
            '',
            '用 API 的话，{name} 在 SandBase 上的模型 ID 是 `{model_id}`（兼容 OpenAI）。把提示词写进 `prompt.txt`，在 [控制台]({keys}) 创建 Key，然后运行：',
        ],
        'recreate_after': '用浏览器打开 `{html_out}`，或在 [SandBase Sandbox]({sandbox}) 中运行，让生成的代码保持隔离。上面的示例给到 128000 `max_tokens`；这个合集里作者报告的构建耗时从 2.4 分钟到 2 小时。完整步骤见 [教程](docs/zh-CN/tutorial.md)，价格见 [模型页]({model_page})。',
        'prompt_tag': '提示词',
        'more': '**[在 SandBase Lab 查看全部 {n} 条 →]({lab_section})**',
        'faq': '常见问题',
        'faq_items': [
            ('Claude Opus 5.6 是什么？', 'Claude Opus 5.6 是 Anthropic 于 2026 年 12 月 21 日发布的模型。在 SandBase 上模型 ID 是 `{model_id}`，上下文窗口 100 万 token。标价为每百万输入 token $4、每百万输出 token $20，缓存读取按输入价的 0.05 倍计费。来源：`sandbase inspect anthropic/claude-opus-5.6`。'),
            ('这些 Claude Opus 5.6 视频是怎么做出来的？', '模型并不直接渲染视频。它写出一个网页（HTML 配 Three.js、原生 JavaScript、Canvas 2D 或纯代码），作者再把页面播放过程录下来。有作者要的是"纯代码"运动鞋广告，有作者要的是"原生 JS 和 Canvas 2D 画的红狐，每一帧都由代码绘制"；不涉及图像生成器或现成的 3D 模型。见 [教程](docs/zh-CN/tutorial.md)。'),
            ('在哪里找到视频的提示词？', '标有 **提示词** 的视频，其 Lab 页面上有作者的提示词。[提示词索引](docs/zh-CN/prompts.md) 列出了全部。'),
            ('怎么写好 Claude Opus 5.6 提示词？', '指明形式（纯代码、原生 JS、Three.js 或 Canvas 2D），把作品写成按顺序排列的镜头或步骤，给画面定好美术风格，并写下必须遵守的数字和规则。说清楚可以做到什么程度，真实场景要基于真实资料。详细写法和模板见 [提示词写法](docs/zh-CN/prompt-guide.md)。'),
            ('怎么调用 Claude Opus 5.6 API？', '在 SandBase 上模型 ID 是 `{model_id}`，使用兼容 OpenAI 的 `/v1/chat/completions` 接口，一个 Key 调用所有模型；`npx -y @sandbaseai/cli inspect anthropic/claude-opus-5.6` 可免费查看支持的输入字段和价格。见 [复刻](#recreate) 和 [模型页]({model_page})。'),
            ('Claude Opus 5.6 比 GPT-6.3 Astra 或 GPT Ada 更强吗？', '创作者大多拿它和 GPT-6.3 Astra 对比，有一位对的是 GPT Ada，结论并不一致：有人说 GPT Ada 才有品味，有人问"一个像电影、一个像游戏，你选哪个"，也有人说自己的提示词只是"做得比 Astra 更好"，并称结果"不可思议"。目前没有实测结论：Lab [Evals 榜单]({evals})（Artificial Analysis，2026-10-19 快照）和 Lab [Pelican Test]({pelican})（2026-10-20 读取）都早于 Claude Opus 5.6，还没有它的数据。最接近的实测参照是上一代 Claude Opus 5.5。详见 [模型对比](docs/zh-CN/model-comparison.md)。'),
            ('做一个视频要花多少钱？', '给出花费的作者报告了 $2.96（整套房屋设计）、$3.60（奔跑的红狐，17 分钟）和 $9.78（3D 一级方程式赛车游戏，28 分钟）。SandBase 标价为每百万输入 token $4、每百万输出 token $20，缓存读取按输入价的 0.05 倍计费。还有一位作者引用厂商数据称 AutomationBench 从 27.0% 提升到 63.0%，价格仍是每百万 $4 输入、$20 输出。'),
            ('可以转用这些视频吗？', '默认不可以，视频归作者所有。见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。'),
        ],
        'contribute': '推荐作品',
        'contribute_body': '发现了应该收录的 Claude Opus 5.6 作品？附上 X 原帖 [提交给我们]({repo_url}/issues/new?template=submit-video.yml)。通过后会先加入 SandBase Lab，下一次每日同步时出现在这里。觉得有用的话，点个 ⭐ 能让更多人看到。',
        'credits': '致谢与权利',
        'credits_body': [
            '所有视频、提示词和帖子归作者所有。每张卡片都注明作者并链接原帖。MIT 许可证只覆盖本仓库的脚本。更正署名或下架视频请见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。',
            '{not_affiliated}',
        ],
        'footer': '由 [SandBase Lab]({lab_home}) 维护 · [全部 AI 视频合集]({all_collections})',
        'p_title': 'Claude Opus 5.6 提示词',
        'p_switch': '[English](../prompts.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)',
        'p_intro': '共 {n} 条 Claude Opus 5.6 视频，作者公开了提示词。打开即可查看提示词、观看视频，并在 SandBase Lab 上用 {short} 一键 **复刻**。第一次写 {short} 提示词？先看 [提示词写法](prompt-guide.md)。',
        'p_note': '每条都按 X 上发布的原文引用作者帖子。有的作者描述的是任务而不是完整提示词，有的把全文放在回复里或折叠内容中，请打开 X 原帖查看讨论串。帖子原文保留作者语言。',
        'p_watch': '观看',
        'p_open': '在 SandBase Lab 复刻',
    },
}

# Labels mirror shared/ai-videos.ts VIDEO_CATEGORIES in the Lab repo.
CATEGORIES = {
    '3d-scene': ('3D scenes', '3D 场景'),
    'motion-graphics': ('Motion graphics', '动效'),
    'game': ('Games', '游戏'),
    'ui-demo': ('Product UI', '产品界面'),
    'particles': ('Particles & shapes', '粒子与形状'),
    'data-viz': ('Charts & diagrams', '图表图解'),
    'kinetic-type': ('Kinetic type', '文字动效'),
    'explainer': ('Explainers', '讲解'),
    'launch-film': ('Launch films', '发布片'),
    'short-film': ('Short films', '短片'),
    'music-video': ('Music videos', '音乐视频'),
    'anime': ('Anime', '动画'),
    'action': ('Action', '动作'),
    'ad': ('Ads', '广告'),
    'comparison': ('Tests & comparisons', '测试对比'),
    'showcase': ('Model showcases', '模型展示'),
}


def utm(medium, content=None):
    q = f'utm_source=github&utm_medium={medium}&utm_campaign={CFG["campaign"]}'
    return q + (f'&utm_content={content}' if content else '')
