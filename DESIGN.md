# OpenAsk 设计规范

更新：2026-12-18

## 方向
以 `W33 · 乳白蛋白石与磨砂亚克力光学焦散` 为视觉锚点，在纯净瓷白画布上呈现双机舞台与国际钴蓝焦散光影，中段以全幅深海夜墨竖纹折射带打破节奏，尾屏以暮色深钴静水倒影卡衔接无框纯白页脚（用户确认）。

## 品牌资产（不动）
- 品牌标志：4 弧对称圆头「双声共鸣波」图形标（零渐变，`site/assets/openask-mark.svg`、`site/assets/openask-mark-white.svg`、`site/assets/favicon.svg`）配小写无衬线 `openask.` 字标与钴蓝句点（用户确认）。
- 品牌主色：国际钴蓝 `#1B3FE4`（悬停/亮部 `#2454D8`，暗底光学蓝 `#5B82FF`），官方域名 openask.ai，包名 ai.openask.app（用户确认）。
- 真实产品录屏资产：`site/assets/product-hero.webp`、`site/assets/product-capsule-reply.webp`、`site/assets/product-capsule.webp`、`site/assets/product-web.webp`、`site/assets/product-files.webp`、`site/assets/product-calls.webp`，展示时保持原生比例、不加覆盖参数贴片（用户确认）。

## 语义角色
变量集中定义于 `site/tokens.css`，基础重置与减弱动态规则在 `site/base.css`，页面组件样式在 `site/styles.css`。
- `--color-porcelain`、`--color-paper`、`--color-paper-soft`：瓷白与画廊纯白底面，浅色首屏上半区保持干净高明度，不加脏暗顶渐变（用户确认）。
- `--color-ink`、`--color-ink-2`、`--color-muted`：深海夜墨主标题、正文与次级说明层级，不用纯黑描边框分组（用户确认）。
- `--color-accent`、`--color-accent-hover`、`--color-accent-text`、`--color-accent-dark`：唯一高亮强调色国际钴蓝；`--color-accent` 用于主行动胶囊与 Tab 激活线，`--color-accent-text` 用于浅底小字号序号与链接，`--color-accent-dark` 用于暗底折射带与安全门禁图标（用户确认）。
- `--color-nocturne`、`--color-nocturne-glass`、`--color-nocturne-ink`：全幅 `M13` 执行路由带与 `C1` 暮色收尾卡暗调底面及半透明磨砂玻璃面板（Agent 推断）。
- 字体：`--font-display` 仅用于 `h1` 与 `h2` 现代编辑衬线，中文字距舒展不硬缩；`--font-body` 用于正文、导航、标签与微缩控件，英文使用 Sentence Case；`--font-mono` 用于序号与包名标识并开启等宽数字（用户确认）。
- 形状：行动按钮与语言切换统一用 `--radius-pill`；信息面板与暮色收尾卡用 `--radius-card`（`16px`）；大艺术画框用 `--radius-art`（`18px`）；手机外框用 `--radius-device`（`34px`）；卡片与列表用留白、微弱色阶与 `1px` 结构细线 `--color-rule` 分组（用户确认）。
- 动效与视差：进场采用画廊指数减速曲线 `--ease-gallery` 与 `--dur-gallery`、`--dur-short`，退场采用 `--ease-exit`；首屏严格按 `--z-art-bg`（`0`，`site/assets/art/hero-w33-bg.webp`）→ `--z-stage`（`2`，双机真实界面）→ `--z-art-fg`（`3`，`pointer-events: none` 真透明蛋白石亚克力前景 `site/assets/art/hero-w33-fg.webp`）三层叠放并配轻量滚动视差；`@media (prefers-reduced-motion: reduce)` 下剥离位移与视差（写 `scale: none; transform: none;`），仅保留 `150ms` 原位淡入淡出（用户确认）。

## 可用组件
- 样式入口：`site/tokens.css`、`site/base.css`、`site/styles.css`（引用均带 `?v=20261218b` 防缓存参数）（Agent 推断）。
- 按钮体系与首屏版本胶囊：`.btn-primary`、`.btn-quiet`、`.btn-light`、`.btn-ghost-dark` 统一胶囊圆角；首屏标题上方配 `.hero-version-pill` 蛋白石版本号胶囊（`tabular-nums`）锚点至 `#changelog`；全站 `[data-apk-download]` 按钮由 `site/releases.json`、`site/update.json` 与 `OPENASK_APK_URL` 自动同步，有包时中文跳国内极速、英文跳海外官方，无包时平滑滚至 `#download`（用户确认）。
- 能力深潜分栏：`.cap-tabs`（`1px` 细下划线导轨，支持键盘方向键/Home/End）配 `.cap-stage` 双槽交叉过渡，右栏以 `site/assets/art/art-m2-opal.webp` 纯净俯视蛋白石画作托底（用户确认）。
- 全幅暗调分流带与静物问答：`.section-engine`（底图 `site/assets/art/m3-engine-bg.webp`）配 `.engine-card` 五路路由与付款确认闸；`.faq-wrap` 左栏嵌 `site/assets/art/art-m4-prism.webp` 静物方碑，右栏为 `1px` 细线手风琴（用户确认）。
- 双语版本更新公告与折叠账本：`#changelog` 采用 `.changelog-featured` 磨砂蛋白石主打卡（国际钴蓝发丝边框、等宽 `tabular-nums` 版本号/日期/包大小状态徽标与 2 列要点网格）配 `.changelog-archive` 无障碍折叠往期账本（同步 `aria-expanded`、`aria-hidden` 与 `inert`，支持 `prefers-reduced-motion`）；所有动态节点均通过 `document.createElement` + `.textContent` 构建，禁用 `innerHTML`（Agent 推断）。
- 暮色三通道下载控制台与无框页脚：`.closing-card`（底图 `site/assets/art/m5-closing-bg.webp`）内含诚实状态胶囊 `.closing-status-pill`、`.closing-channels` 三通道按钮（国内极速 EdgeOne `.btn-light`、国内备用镜像 `.btn-ghost-dark`、海外 GitHub 官方源 `.btn-ghost-dark`）与 `.closing-meta-stack`（永久统一签名覆盖升级说明、Android 10+/12+ 系统要求及可选 SHA-256 校验行）；首发前 `apkUrl` 为空时国内按钮锚点至 `#changelog` 杜绝 404 死链；下接无通栏硬分割线的 `.site-footer`（用户确认）。

## 样板页面
- `site/index.html`：OpenAsk 中英双语（`中文 / EN` + `?lang=en`）单页官网，已按本规范完整实现并作为后续页面参照（Agent 推断）。

## 用户取舍
- 2026-12-18：选定 `W33` 瓷白蛋白石与磨砂亚克力光学焦散体系，突出国际钴蓝 `#1B3FE4` 与真透明前景遮挡层次；禁用绿色状态圆点、旧版朱红 `#FF4A1F`、紫粉霓虹渐变、虚假合作伙伴 Logo 墙与未核实的许可证字样（用户确认）。

## 不要做
- 不要引入任何无关绿点、红/橙高亮色、多色霓虹渐变、第三方真实品牌 Logo 或旧品牌名残留（用户确认）。
- 不要在浅色首屏顶部叠加厚重灰暗遮罩，也不要在 `M2` 艺术画框上强贴白色数据贴片或改用厚重黑药丸 Tab（用户确认）。
- 不要在页脚加刺眼的通栏水平硬分割线，也不要将导航或首屏下载按钮硬链到 `https://openask.ai` 造成原地刷新循环（用户确认）。
- 不要对 `prefers-reduced-motion: reduce` 使用 `animation-duration: 0.01ms !important` 或 `scale: 1`（Agent 推断）。
