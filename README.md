# OpenAsk 官网

本仓库是 OpenAsk（`openask.ai`）官方静态网站源码，生产发布目录为 `site/`，视觉与交互规范沉淀于根目录 `DESIGN.md`（W33 瓷白蛋白石与磨砂亚克力光学焦散体系，中英双语一键切换）。

## 部署与线上地址

- **官方域名**：https://openask.ai/
- **Cloudflare Pages 默认域**：https://openask.pages.dev/
- **Cloudflare Pages 配置**：Root directory 留空，Build command 留空，Output directory = `site`，生产分支 = `main`。
- 推送 `main` 分支后由 Cloudflare Pages 自动构建并发布 `site/` 目录（如需手工触发，可运行 `npx wrangler pages deploy site --project-name openask --branch main`）。
- 切勿将 Cloudflare API Token、GitHub Token、签名密钥或 `.env` 文件提交到仓库。

## 仓库目录

- `site/index.html` — OpenAsk 中英双语响应式官网（支持 `?lang=en` 与右上角 `中文 / EN` 切换）
- `site/tokens.css`、`site/base.css`、`site/styles.css` — W33 设计令牌、无障碍重置与三层视差样式表
- `site/assets/` — 双声共鸣波 v2 品牌标识、Favicon 套件、真实手机录屏与 `site/assets/art/` 2K 净板/真透明前景层
- `DESIGN.md` — OpenAsk W33 视觉、色彩、字体、三层视差与无障碍设计规范
- `legacy/` — 历史版本归档，不作为线上入口发布

## 下载配置

- 顶栏与首屏主按钮平滑锚点定位至 `#download` 下载专区；
- `#download` 暮色收尾卡提供项目仓库 Releases 入口（`https://github.com/tongwei0715/OpenAsk/releases`），并说明安卓版本要求（Android 10+ 支持聊天/上网/文件，操作手机 App 需 Android 12+、推荐 14+，独立包名 `ai.openask.app`，免 Root）；
- 正式 `.apk` 直链上线后，只需更新 `site/index.html` 脚本顶部的 `const OPENASK_APK_URL = "";` 一行常量即可全站自动切换为直链下载。

## 本地预览

```sh
python3 -m http.server 8765 --directory site
```

访问 `http://127.0.0.1:8765/`（英文版可访问 `http://127.0.0.1:8765/?lang=en`）。
