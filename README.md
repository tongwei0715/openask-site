# OpenAsk 官网

本仓库是 OpenAsk（`openask.ai`）官方静态网站源码，生产发布目录为 `site/`，视觉与交互规范沉淀于根目录 `DESIGN.md`（W33 瓷白蛋白石与磨砂亚克力光学焦散体系，中英双语一键切换）。

## 部署与线上地址

- **官方域名**：https://openask.ai/
- **Cloudflare Pages 默认域**：https://openask.pages.dev/
- **Cloudflare Pages 配置**：Root directory 留空，Build command 留空，Output directory = `site`，生产分支 = `main`。
- 推送 `main` 分支后由 Cloudflare Pages 自动构建并发布 `site/` 目录（如需手工触发，可运行 `npx wrangler pages deploy site --project-name openask --branch main`）。
- 切勿将 Cloudflare API Token、GitHub Token、签名密钥或 `.env` 文件提交到仓库。

## 仓库目录

- `site/index.html` — OpenAsk 中英双语响应式官网（支持 `?lang=en` 与右上角 `中文 / EN` 切换，含内联 `AUTO_RELEASE_INFO` 零偏移兜底数据）
- `site/releases.json`、`site/update.json` — 结构化双语发版清单与客户端 `release.py` 兼容更新清单
- `site/tokens.css`、`site/base.css`、`site/styles.css` — W33 设计令牌、无障碍重置与三层视差样式表
- `site/assets/` — 双声共鸣波 v2 品牌标识、Favicon 套件、真实手机录屏与 `site/assets/art/` 2K 净板/真透明前景层
- `DESIGN.md` — OpenAsk W33 视觉、色彩、字体、三层视差与无障碍设计规范
- `legacy/` — 历史版本归档，不作为线上入口发布

## 三通道下载与 JSON 自动同步契约

- `#download` 暮色收尾卡默认呈现 3 条下载通道：**国内极速下载**（EdgeOne `https://edgeone.gh-proxy.org/<apkUrl>`）、**国内备用镜像**（`https://gh-proxy.com/<apkUrl>`）与 **海外 · GitHub 官方源**（`<apkUrl>` 或 `https://github.com/tongwei0715/OpenAsk/releases`）。
- **首发防空链保护**：当 `apkUrl` 与 `channels` 均为空时，页面展示诚实状态胶囊（`首发签名安装包准备中 · 上传后自动开启直下`），国内通道平滑锚点至 `#changelog`（绝不跳转 404），海外通道指向 GitHub Releases；一旦 `site/releases.json`、`site/update.json` 或 `site/index.html` 顶部 `OPENASK_APK_URL` 提供有效 `.apk` 地址，3 条通道与首屏按钮自动激活直链下载（首屏按钮中文默认走国内极速，英文默认走海外官方）。
- **双 JSON 自动同步**：页面加载后并行拉取 `./releases.json` 与 `./update.json`，自动取更高版本号（同版本优先采用已填直链与校验摘要的一方），并在 `#changelog` 与 `#download` 同步渲染版本号、日期、包大小、可选 `sha256` 及中英双语更新要点。

### 1. `site/releases.json` 字段契约

```json
{
  "schemaVersion": 1,
  "packageName": "ai.openask.app",
  "releasesPageUrl": "https://github.com/tongwei0715/OpenAsk/releases",
  "latest": {
    "version": "0.1.67-oa.1",
    "tag": "v0.1.67-oa.1",
    "date": "2026-12-18",
    "size": "48.2 MB",
    "sha256": "<optional-64-hex>",
    "apkUrl": "https://github.com/tongwei0715/OpenAsk/releases/download/v0.1.67-oa.1/OpenAsk-v0.1.67-oa.1-arm64.apk",
    "channels": {
      "cnPrimary": "",
      "cnBackup": "",
      "global": ""
    },
    "highlights": {
      "zh": ["中文要点 1", "中文要点 2"],
      "en": ["English bullet 1", "English bullet 2"]
    }
  },
  "history": [
    {
      "version": "0.1.61",
      "tag": "v0.1.61",
      "date": "2026-12-10",
      "size": "",
      "highlights": { "zh": ["..."], "en": ["..."] }
    }
  ]
}
```

- `channels.*` 为可选显式覆盖地址；留空时只要 `apkUrl` 非空即自动派生三通道地址。
- `site/index.html` 内 `// AUTO_RELEASE_INFO_START ... // AUTO_RELEASE_INFO_END` 保存同结构兜底数据，用于首帧零偏移渲染与离线降级。

### 2. `site/update.json` 兼容契约（对接客户端 `release.py`）

```json
{
  "version": "0.1.68",
  "tag": "v0.1.68",
  "publishedAt": "2026-12-20T08:00:00Z",
  "notes": "### 中文\n- 要点 1\n\n### English\n- Bullet 1",
  "assets": {
    "arm64": {
      "name": "OpenAsk-v0.1.68-arm64.apk",
      "size": 50541363,
      "sha256": "<optional-64-hex>",
      "url": "https://github.com/tongwei0715/OpenAsk/releases/download/v0.1.68/OpenAsk-v0.1.68-arm64.apk"
    }
  }
}
```

- `assets.arm64.size` 支持字节整数（自动格式化为 `MB`）或字符串；`notes` 支持按 `### 中文` / `### English` 分段解析双语要点；发版脚本只需更新 `site/update.json`（或 `site/releases.json`）即可驱动全站刷新。

### 3. 一键从客户端仓同步版本公告

在客户端仓库根目录执行 `python3 tools/release/sync_site.py --site-dir ../openask-site/site --version <版本> --notes-file <双语更新说明.md> [--apk <apk路径> | --pending]`，即可同步更新 `site/releases.json`、`site/update.json` 与 `site/index.html` 内联兜底数据；客户端执行 `release.py publish` 并在同级存在 `../openask-site/site` 时也会自动触发该同步。

## 本地预览

```sh
python3 -m http.server 8765 --directory site
```

访问 `http://127.0.0.1:8765/`（英文版可访问 `http://127.0.0.1:8765/?lang=en`）。
