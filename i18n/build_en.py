#!/usr/bin/env python3
"""Generate en/index.html from the Chinese index.html via string mapping.
Run after editing the Chinese page:  python3 i18n/build_en.py
Untranslated Chinese leftovers are reported so nothing ships half-translated.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

M = {
 # head / nav
 'lang="zh-CN"': 'lang="en"',
 'Open Ask — 开口问一句，剩下的交给它': 'Open Ask — Ask once. Leave the rest to it.',
 'Open Ask 是住在你手机里的 AI 助手：说一句，它在后台屏上替你操作 App、上网、跑代码、接打电话，把事办完。开源免费，没有服务器，不用 Root。':
 'Open Ask is the AI assistant that lives in your phone. Say one sentence and it operates apps, browses the web, runs code and handles calls on a hidden background screen. Open source, free, no server, no root.',
 '能办什么': 'What it does', '怎么做到的': 'How it works', '三步开始': 'Get started',
 '隐私': 'Privacy', '常见问题': 'FAQ', '下载 APK，免费': 'Download APK, free',
 '下载 APK（即将发布）': 'Download APK (coming soon)', '下载 APK': 'Download APK',
 'Open Ask 图标': 'Open Ask icon',
 # hero
 '开口问一句，<br>剩下的<span class="red">交给它</span>。':
 'Ask once.<br>Leave the rest <span class="red">to it</span>.',
 'Open Ask 是住在你手机里的 AI 助手。说一句话，它就在一块看不见的后台屏上替你操作 App、上网、跑代码、接打电话，把事办完，你的屏幕照常用。':
 'Open Ask is the AI assistant that lives in your phone. Say one sentence and it gets to work on a hidden background screen: operating apps, browsing the web, running code, handling calls. Your screen stays yours.',
 '先看它怎么干活': 'See how it works',
 '安卓 10+': 'Android 10+', '开源免费': 'Open source & free',
 '没有服务器': 'No server', '不用 Root': 'No root',
 '后台屏上': 'On the background screen',
 '它正在逐家比价，你的主屏一点不受影响。': 'It is comparing prices shop by shop. Your main screen is untouched.',
 '比比附近三家奶茶店，做成表格发我': 'Compare three bubble tea shops nearby and send me a table',
 '正在后台屏上干活': 'Working on the background screen',
 '打开外卖 App，定位到你附近': 'Opens the delivery app, locates you',
 '逐家看菜单和满减': 'Checks menus and discounts one by one',
 '整理成对比表格…': 'Building the comparison table…',
 '办完会把表格发回对话。': 'The table comes back to this chat. ',
 '花钱之前，一定先问你。': 'Before spending a cent, it asks you first.',
 '问问这一屏': 'Ask about this screen',
 'Open Ask 任务进行中的手机界面示意': 'Phone mockup of an Open Ask task in progress',
 # demo
 '随便说一句试试': 'Try saying one sentence',
 '不用学指令，不用找入口。像跟人说话一样交代一句，它自己拆步骤、自己动手，办完把结果交回来。':
 'No commands to learn, no menus to dig through. Say it like you would to a person; it breaks the job into steps, does them itself, and brings back the result.',
 '总结一下群里今天聊了啥': 'Sum up today’s group chat',
 '上次那家外卖，再来一份': 'Same takeout as last time, please',
 '我上个月钱都花哪了？画个图': 'Where did my money go last month? Chart it',
 '每天早上 8 点帮我签到': 'Check me in every morning at 8',
 '示例任务': 'Example tasks', '你说': 'You say',
 # capabilities
 '它能替你办什么': 'What it can do for you',
 '八类事，一句话交代。它像人一样看屏幕、找按钮，什么 App、什么网站都能用，不用逐个适配。登录、验证码、付款这类关口，它会停下来交还给你。':
 'Eight kinds of jobs, one sentence each. It reads the screen and finds buttons like a person, so any app or website works without per-app integration. Logins, verification codes and payments are handed back to you.',
 '操作任何 App': 'Operate any app',
 '「把小红书上这三家店收藏到大众点评」': '“Save these three cafés to Dianping”',
 '：它在后台屏上打开 App，一家一家找、一家一家收藏，你继续刷你的。':
 ': it opens the app on the background screen and saves them one by one while you keep scrolling.',
 '上网查、比、下载': 'Browse, compare, download',
 '「对比这两款手机，做成表格」': '“Compare these two phones in a table”',
 '：内置桌面级浏览器，读官网和评测，带出处交回对话；下载、上传、保持登录都行。':
 ': a built-in desktop-class browser reads official sites and reviews, and returns the table with sources. Downloads, uploads and staying signed in all work.',
 '文件与计算': 'Files and computing',
 '「把这张账单画成花销图」': '“Turn this bill into a spending chart”',
 '：每个对话自带 Linux 沙箱，Python、Node、Shell 都能跑；录音转纪要、截图拼 Excel 也不在话下。':
 ': every chat has its own Linux sandbox running Python, Node and shell. Transcribing recordings or merging screenshots into Excel is just as easy.',
 '做图、做视频': 'Images and videos',
 '「给周末读书会做张海报」': '“Make a poster for this weekend’s book club”',
 '：发张照片换背景、生成 5 秒视频都行，用你自己的模型 Key，不经任何中间服务器。':
 ': swap a photo background or generate a 5-second video, all on your own model key, never through a middleman server.',
 '接打电话': 'Answer and place calls',
 '替你接听、替你拨出：': 'It answers for you and dials for you: ',
 '「打给维修师傅，问明天几点能来修空调」': '“Call the repairman and ask what time he can come tomorrow”',
 '。挂断后给你一份摘要和待办，还能顺手拟好跟进消息。':
 '. After the call you get a summary, to-dos, and a drafted follow-up message.',
 '读写手机数据': 'Read and write phone data',
 '「这 7 天我哪个 App 用得最多？」': '“Which apps did I use most in the last 7 days?”',
 '：日程、短信、联系人、用量统计直接读，几秒出结果，不用它去翻界面。':
 ': calendar, texts, contacts and usage stats are read directly, answered in seconds, no app-hopping.',
 '定时与盯梢': 'Scheduled and watching',
 '「每天早上 8 点帮我签到」「这件东西降价超过 50 就告诉我」':
 '“Check me in every day at 8” · “Tell me if this drops by more than $50”',
 '：交代一次，它按时自己办。': ': say it once, it runs on time by itself.',
 '现做小工具': 'Mini tools on the spot',
 '「给我做个喝水记录」': '“Make me a water-intake tracker”',
 '：它在对话里当场造一个小应用，有自己的数据和界面，定时任务还能往里写。':
 ': it builds a little app right in the chat, with its own data and screen. Scheduled tasks can write into it too.',
 # how
 '它在一块你看不见的屏上干活': 'It works on a screen you never see',
 '大多数手机 Agent 要么抢你的屏幕，要么要 Root。Open Ask 用安卓原生的虚拟屏：在系统里开一块独立的后台屏，App 在那儿打开、点击、输入，你的主屏该干嘛干嘛。':
 'Most phone agents either hijack your screen or demand root. Open Ask uses Android’s native virtual display: a separate background screen where apps open, get tapped and typed into, while your main screen carries on as usual.',
 '你的主屏': 'Your main screen', '照常刷手机': 'Keep using your phone',
 '看视频、回消息、打游戏，都不受影响。想插话、改主意、叫停，随时说一句；停了之后说「继续」，它接着上次的进度办。':
 'Watch videos, reply to messages, play games, nothing is interrupted. Chime in, change your mind, or stop it any time; say “continue” and it picks up where it left off.',
 '后台屏': 'Background screen', '它在那儿动手': 'It does the tapping there',
 '读屏幕上的文字和按钮，像人一样点、划、打字。每一步做了什么都能回放给你看，花了多少 token 也一笔一笔列得清。':
 'It reads text and buttons and taps, swipes and types like a person. Every step can be replayed, and token usage is itemised down to the last call.',
 '装一个 APK 就行，不用一直连着电脑。操作 App 前做一次无线调试配对，之后全自动。':
 'One APK, no computer kept plugged in. Pair wireless debugging once before it operates apps, then it runs on its own.',
 '什么 App 都能用': 'Works with any app',
 '不靠各家开放接口，靠看屏幕。没适配过的 App、没见过的网站，照样能上手。':
 'No per-app APIs needed, it works by looking at the screen. Apps it has never seen and sites it has never visited are still fair game.',
 '越用越懂你': 'Gets better with use',
 '说过一次的偏好它记得住；办完的事能沉淀成技能，下次同类任务直接照着做。':
 'Preferences you mention once are remembered. Finished jobs turn into skills, so the next similar task runs the proven route.',
 '在哪都能叫它': 'Call it from anywhere',
 '任意 App 里点悬浮胶囊「问问这一屏」，长按电源键唤起，或者在微信、飞书里发一句话，电脑上的 AI 也能给它派活。':
 'Tap the floating capsule in any app, long-press the power button, send one line in WeChat or Feishu, or let the AI on your computer hand it a task.',
 # entries
 '不用先打开 Open Ask。你在哪，它就在哪应声。': 'No need to open Open Ask first. Wherever you are, it answers there.',
 '悬浮胶囊': 'Floating capsule',
 '在任何 App 里点一下胶囊，把眼前这一屏发给它：「这条怎么回？」「把这几家店收藏了」。':
 'In any app, tap the capsule and send it what you are looking at: “How should I reply?” “Save these places.”',
 '微信、飞书里发一句': 'One line in WeChat or Feishu',
 '人在外面，聊天软件里交代一句，它在手机上办完，结果发回同一个对话。':
 'Out and about, send one line in your chat app. It does the job on the phone and sends the result back to the same thread.',
 '电脑上的 AI 派活': 'AI on your computer delegates',
 'Claude Code、Codex 里一句话，任务落到手机上执行，办完把结果送回电脑。':
 'One sentence in Claude Code or Codex, the task runs on the phone, and the result returns to your computer.',
 '长按电源键': 'Long-press power',
 '设为默认数字助理后，长按唤起，自动带上你正在看的这一屏。':
 'Set it as the default digital assistant and long-press to call it, current screen attached.',
 '电话里': 'By phone',
 '代接来电、代拨电话，挂断后摘要和待办一起整理好给你。':
 'It answers and places calls, then hands you the summary and to-dos.',
 # start
 '没有账号体系，没有订阅墙。模型用你自己的，费用按服务商原价走，Open Ask 本身免费。':
 'No accounts, no subscription wall. Bring your own model and pay the provider’s price; Open Ask itself is free.',
 '第一步': 'Step one', '装上 APK': 'Install the APK',
 '从发布页下载安装。聊天、上网、文件从安卓 10 就能用；操作其他 App 需要安卓 12 以上，推荐安卓 14+。':
 'Download from the releases page. Chat, web and files work from Android 10; operating other apps needs Android 12 or later, Android 14+ recommended.',
 '第二步': 'Step two', '接上你的模型': 'Connect your model',
 '在设置里填一个 API Key，DeepSeek、通义、Kimi、智谱、OpenAI、Anthropic、Gemini 等二十多家预设好，也能直接登录 ChatGPT、xAI 或 OpenRouter 账号。':
 'Enter an API key in Settings. Over twenty providers are preset, including DeepSeek, Qwen, Kimi, Zhipu, OpenAI, Anthropic and Gemini, or just sign in with a ChatGPT, xAI or OpenRouter account.',
 '第三步': 'Step three', '配对一次': 'Pair once',
 '想让它动手操作 App，跟着设置里的向导做一次无线调试配对。只想聊天、上网、处理文件，这步可以跳过。':
 'To let it operate apps, follow the in-app wizard and pair wireless debugging once. Only want chat, web and files? Skip this step.',
 '然后试着说一句：': 'Then try saying: ',
 '「明天早上 9 点 40 和 10 点，各设一个闹钟。」': '“Set alarms for 9:40 and 10:00 tomorrow morning.”',
 '手边有电脑？让电脑上的 AI 帮你装': 'Got a computer handy? Let its AI install it',
 '把这句话发给电脑上的 AI 助手，它会照着指南把 Open Ask 装到你连着的安卓手机上。':
 'Send this line to the AI assistant on your computer and it will install Open Ask on the Android phone connected to it.',
 '按照 Open Ask 仓库 docs/install-with-agent.md 的指南，把 Open Ask 安装到这台电脑连着的安卓手机上。':
 'Follow docs/install-with-agent.md in the Open Ask repository to install Open Ask on the Android phone connected to this computer.',
 '复制这句话': 'Copy this line', '已复制': 'Copied',
 # privacy
 '你的数据，不经过我们': 'Your data never passes through us',
 '因为根本没有「我们」的服务器。Open Ask 只和你自己选的模型服务商说话。':
 'Because there is no “our server” at all. Open Ask talks only to the model provider you choose.',
 '<p class="big">0<em> 台</em></p>': '<p class="big">0<em> servers</em></p>',
 '没有 Open Ask 服务器': 'No Open Ask server',
 '你说的话、它看到的屏幕，只发给你配置的模型提供商。没有中转，没有留存。':
 'What you say and what it sees go only to your configured model provider. No relay, no retention.',
 '<p class="big">本机<em>加密</em></p>': '<p class="big">On-device<em> encrypted</em></p>',
 'Key 和记忆都在手机里': 'Keys and memory stay on the phone',
 'API Key 加密存在本机；对话、记忆、任务记录也都在设备上，换手机时随系统备份迁移，Key 不跟过去。':
 'API keys are stored encrypted on the device. Chats, memories and run records stay there too, moving with system backup to a new phone, keys excluded.',
 '<p class="big">花钱<em>先问</em></p>': '<p class="big">Ask<em> before spending</em></p>',
 '默认是「先问」模式': 'Ask mode by default',
 '下单、付款之前一定停下来等你点头，其余的事直接办。想要更放手，也可以切到自主模式。':
 'Before placing an order or paying, it stops and waits for your OK. Everything else just gets done. Prefer hands-off? Switch to Autonomous mode.',
 '<p class="big">开源<em>可查</em></p>': '<p class="big">Open<em> to inspect</em></p>',
 '代码全部公开': 'All code public',
 'Apache-2.0 协议，全部源码在 GitHub 上。信不过任何一句宣传，就自己去看代码。':
 'Apache-2.0 licensed, full source on GitHub. Don’t trust a word of this page? Read the code yourself.',
 '支持的模型服务商': 'Supported model providers',
 '通义千问': 'Qwen', '智谱': 'Zhipu', '火山方舟': 'Volcano Ark',
 '硅基流动': 'SiliconFlow', '腾讯混元': 'Tencent Hunyuan',
 # faq
 '我的手机能用吗？': 'Will it work on my phone?',
 '聊天、上网、处理文件：安卓 10 以上就行。让它动手操作其他 App：需要安卓 12 以上，安卓 14+ 体验最好。装好后在「设置 › 高级 › 兼容性自检」跑一分钟，就知道你的手机支持到哪一步。':
 'Chat, web and files: Android 10 or later. Operating other apps: Android 12 or later, best on Android 14+. After installing, run Settings › Advanced › Compatibility self-check for a minute to see exactly what your phone supports.',
 '要花钱吗？': 'Does it cost anything?',
 'Open Ask 本身开源免费。模型费用按你选的服务商原价结算，填自己的 Key 或登录已有账号都行，没有中间加价。':
 'Open Ask itself is open source and free. Model usage is billed at your provider’s own prices, with your key or your existing account. No markup in between.',
 '它会不会乱点、乱花钱？': 'Will it tap the wrong things or spend my money?',
 '默认「先问」模式：涉及下单付款一定先经你确认；登录、验证码、支付环节会把 App 交还到你手里。每一步操作都有记录可回放，随时能叫停。':
 'Ask mode is the default: orders and payments always wait for your confirmation, and logins, verification codes and checkout are handed back to you. Every step is recorded and replayable, and you can stop it any time.',
 '需要 Root 或一直连电脑吗？': 'Do I need root, or a computer always plugged in?',
 '都不需要。操作 App 只需在手机上做一次无线调试配对，之后独立运行。开屏广告它还能顺手帮你跳过。':
 'Neither. Operating apps needs one wireless-debugging pairing on the phone itself, then it runs independently. It even skips splash ads for you.',
 '它和别的手机助手有什么不同？': 'How is it different from other phone assistants?',
 '它不抢你的屏幕：所有操作发生在一块独立的后台虚拟屏上，你照常用手机；也不挑 App，像人一样看屏幕找按钮，没适配过的应用和网站照样能办。':
 'It never takes over your screen: everything happens on a separate background virtual display while you use your phone as usual. And it is not picky about apps, it reads the screen and finds buttons like a person, so unadapted apps and sites still work.',
 '数据会上传到哪里？': 'Where does my data go?',
 '只发给你自己配置的模型服务商。没有 Open Ask 服务器，Key 加密存在本机，检查更新只访问 GitHub 发布页，也可以关掉。':
 'Only to the model provider you configured. There is no Open Ask server, keys are encrypted on the device, and update checks only touch the GitHub releases page. You can turn those off too.',
 # final / footer
 '开口问一句，剩下的交给它。': 'Ask once. Leave the rest to it.',
 '首个版本正在打包中。开源、免费、没有服务器。装上，说一句，它在后台把事办完。':
 'The first release is being packaged. Open source, free, no server. Install it, say one sentence, and it gets the job done in the background.',
 '在 GitHub 上看源码': 'View source on GitHub',
 '通用版与 arm64 小包两种，附更新说明。聊天、上网、文件：安卓 10+；操作 App：安卓 12+，推荐安卓 14+。':
 'Universal and smaller arm64 builds, with release notes. Chat, web and files: Android 10+. Operating apps: Android 12+, Android 14+ recommended.',
 '提醒：自动操作第三方 App 和网站，可能触及对方的用户协议，请自行判断；重要的事用「先问」模式，并检查它交回的结果。':
 'Note: automating third-party apps and websites may run against their terms of service, so use your own judgment. For anything important, stay in Ask mode and check the result it hands back.',
 '下载 Open Ask': 'Download Open Ask', '免费 · 开源': 'Free · Open source',
 '基于开源项目': 'Built on the open-source project',
 '二次开发，遵循 Apache-2.0 协议。': ', under the Apache-2.0 license.',
 # demo script
 '「总结一下群里今天聊了啥」': '“Sum up today’s group chat”',
 '在后台屏打开微信，进到那个群': 'Opens WeChat on the background screen, enters the group',
 '把今天的消息从头读到尾': 'Reads today’s messages start to finish',
 '按话题归好类，@你的单独标出来': 'Groups them by topic, flags mentions of you',
 '摘要发回对话，你的主屏没被打扰': 'Summary lands in this chat, your screen untouched',
 '「上次那家外卖，再来一份」': '“Same takeout as last time, please”',
 '在后台屏打开外卖 App，找到上次的订单': 'Opens the delivery app on the background screen, finds your last order',
 '同样的菜加进购物车，优惠券也领好': 'Same dishes in the cart, coupons claimed',
 '停在结算页之前，等你点头': 'Stops before checkout and waits for your OK',
 '你确认后才下单，花钱的事，先问你': 'Only orders after you confirm. Spending means asking first',
 '「我上个月钱都花哪了？画个图」': '“Where did my money go last month? Chart it”',
 '读你发来的账单，在沙箱里跑 Python': 'Reads your bill, runs Python in the sandbox',
 '按类目汇总，算出占比': 'Totals by category, works out the shares',
 '画成图表，附上三条结论': 'Draws the chart with three takeaways',
 '图和结论一起发回对话': 'Chart and takeaways come back to this chat',
 '「每天早上 8 点帮我签到」': '“Check me in every morning at 8”',
 '先和你确认要签到的几个 App': 'Confirms which apps to check in to',
 '建好定时任务，明早 8 点准时开工': 'Creates the scheduled task for 8 tomorrow',
 '在后台屏逐个打开、逐个签到': 'Opens each app on the background screen and checks in',
 '办完发你一句「都签好了」': 'Sends you one line when done: “All checked in”',
}

M.update({
 '一天里的 Open Ask': 'A day with Open Ask',
 '不是演示视频里的酷炫功能，是每天重复的小事：签到、比价、整理、提醒。交代一句，它在后台办完，你只收结果。':
 'Not demo-video tricks, just the small things that repeat every day: check-ins, price comparisons, summaries, reminders. Say one sentence, it finishes in the background, you just get the result.',
 '07:30 · 出门前': '07:30 · Before heading out',
 '闹钟响之前，它先忙完': 'Done before your alarm',
 '定时任务自动跑：几个 App 逐个签到领积分，今天的天气和日程整理成一句发给你。':
 'Scheduled tasks run themselves: check-ins across your apps, today’s weather and calendar condensed into one line.',
 '「签好了。今天有雨，10 点有个会，记得带伞。」': '“All checked in. Rain today, meeting at 10, take an umbrella.”',
 '12:10 · 午饭': '12:10 · Lunch',
 '比价这件事，不用你刷': 'Price-checking without the scrolling',
 '附近几家店的菜单、满减、配送费逐家看完，做成表格。你只看结论，点确认。':
 'Menus, discounts and delivery fees from nearby shops, compared into one table. You read the conclusion and tap confirm.',
 '「比比附近三家，好吃不贵的排前面」': '“Compare three places nearby, good and cheap first”',
 '18:40 · 下班路上': '18:40 · On the way home',
 '群消息不用爬楼': 'No more scrolling the group chat',
 '工作群一整天的消息读完按话题归类，@你的单独标出来，待办顺手列好。':
 'A full day of work-chat messages, read and grouped by topic, mentions of you flagged, to-dos listed.',
 '「总结一下群里今天聊了啥，我要回哪几条」': '“Sum up today’s group chat, and which ones need my reply”',
 '22:15 · 睡前': '22:15 · Before bed',
 '账单自己变图表': 'Bills turn into charts',
 '把账单发给它，沙箱里跑完计算，花销图和三条结论一起回来。降价盯梢也挂好了。':
 'Send it your bill; the sandbox crunches it and returns a spending chart with three takeaways. Price-drop watching is set too.',
 '「我这个月钱都花哪了？画个图」': '“Where did my money go this month? Chart it”',
 '和别的助手比，差在哪': 'How it compares',
 '传统语音助手只能调起功能，抢屏型 Agent 办一件事你就得停下手里的事。Open Ask 的区别就三点：不抢屏、不挑 App、数据不经过中间商。':
 'Classic voice assistants only launch features, and screen-hijacking agents make you stop what you are doing. Open Ask differs in three ways: it never takes your screen, it works with any app, and your data skips the middleman.',
 '干活时你的屏幕': 'Your screen while it works',
 '照常用，后台屏上办': 'Yours, work happens behind',
 '只能问答和调起': 'Q&A and launching only',
 '被占用，看着它点': 'Taken over, you watch it tap',
 '能用的 App': 'Apps it can use',
 '任何 App、任何网站': 'Any app, any website',
 '只支持接入的服务': 'Integrated services only',
 '多为适配过的应用': 'Mostly adapted apps',
 '模型与费用': 'Model and cost',
 '自带 Key，原价结算': 'Your key, provider prices',
 '绑定厂商模型': 'Locked to the vendor model',
 '订阅制，另行收费': 'Subscription on top',
 '数据去向': 'Where data goes',
 '只发给你选的服务商': 'Only to your chosen provider',
 '厂商云端': 'Vendor cloud',
 '平台服务器中转': 'Relayed via platform servers',
 '花钱之前': 'Before spending',
 '先问模式，等你点头': 'Ask mode, waits for your OK',
 '不支持下单付款': 'Cannot order or pay',
 '视产品而定': 'Depends on the product',
 '传统语音助手': 'Voice assistants',
 '抢屏型 Agent': 'Screen-hijacking agents',
 '开源，所以能查、能改、能带走': 'Open source: inspect it, change it, take it with you',
 'Open Ask 基于开源项目 Mika 二次开发，全部源码公开在 GitHub，Apache-2.0 协议。信不过任何一句宣传，就自己去看代码；想要自己的版本，fork 一份就是你的。':
 'Open Ask is built on the open-source Mika project, with all source public on GitHub under Apache-2.0. Don’t trust a word of this page? Read the code. Want your own version? Fork it and it is yours.',
 '源码全公开': 'All source public',
 '应用、官网、构建脚本都在 GitHub 上，每一次更新都看得见改了什么。':
 'The app, this website and the build scripts are all on GitHub. Every update shows exactly what changed.',
 '没有账号墙': 'No account wall',
 '不用注册、不用订阅。下载 APK，填自己的模型 Key，就能开始用。':
 'No sign-up, no subscription. Download the APK, enter your model key, and start.',
 '跟着上游走': 'Tracks upstream',
 '上游 Mika 的新功能会持续合并进来，换壳层与核心分离，升级不丢品牌。':
 'New Mika features keep merging in. The branding layer stays separate from the core, so upgrades keep the identity.',
 '官网源码': 'Website source',
})

def main():
    src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    out = src
    # longest first so phrases win over fragments
    for zh, en in sorted(M.items(), key=lambda kv: -len(kv[0])):
        out = out.replace(zh, en)
    # paths + language switcher direction
    out = out.replace('assets/', '../assets/')
    out = out.replace('<link rel="alternate" hreflang="zh-CN" href="./">',
                      '<link rel="alternate" hreflang="zh-CN" href="../">')
    out = out.replace('<link rel="alternate" hreflang="en" href="en/">',
                      '<link rel="alternate" hreflang="en" href="./">')
    out = out.replace('<a class="lang" href="en/" hreflang="en">EN</a>',
                      '<a class="lang" href="../" hreflang="zh-CN">中文</a>')
    leftovers = sorted(set(re.findall(r'[\u4e00-\u9fff][^<>\n"]{0,40}', out)))
    leftovers = [x for x in leftovers if '中文' not in x]
    os.makedirs(os.path.join(ROOT, 'en'), exist_ok=True)
    with open(os.path.join(ROOT, 'en', 'index.html'), 'w', encoding='utf-8') as f:
        f.write(out)
    print('wrote en/index.html', len(out), 'bytes')
    if leftovers:
        print('UNTRANSLATED leftovers:')
        for x in leftovers:
            print(' ', x)
        sys.exit(1)

if __name__ == '__main__':
    main()
