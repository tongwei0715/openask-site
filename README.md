# OpenAsk 官网

本仓库是 OpenAsk 独立官网源码。当前发布内容位于 `site/`，由已完成的
OpenAsk 响应式官网设计迁移而来，来源提交为
`3942be24496bdbdd1f1616d0a4b9f1d709b81a00`。

## 发布

- Cloudflare Pages 项目：`openask`
- 正式地址：https://openask.pages.dev/
- GitHub Pages：https://tongwei0715.github.io/openask-site/
- Cloudflare 手工发布目录：`site/`
- GitHub Actions 在 `main` 推送后自动发布 `site/` 到 GitHub Pages。

Cloudflare Pages 项目的构建配置已改为 `site/`，但当前 Git 源连接因 Cloudflare
Pages Git installation 内部错误暂时无法切到本仓库；在重新安装/授权 Cloudflare
GitHub 集成前，本仓库的 GitHub Pages 工作流不会自动刷新 `openask.pages.dev`。
更新 Cloudflare 正式站时，请使用仓库约定的 Wrangler 命令发布 `site/`：

```sh
npx wrangler pages deploy site --project-name openask --branch main
```

不要把 Cloudflare API Token、GitHub Token、签名密钥或 `.env` 文件提交到仓库。

## 站点内容

- `site/index.html` — OpenAsk 中文响应式官网
- `site/base.css`、`site/tokens.css`、`site/styles.css` — 样式与设计令牌
- `site/assets/` — OpenAsk 标识、产品录屏与图标资产
- `legacy/` — 上一版中英双语官网及生成脚本，保留用于历史追溯，不再作为入口发布

## 本地预览

```sh
python3 -m http.server 8765 --directory site
```

然后访问 `http://127.0.0.1:8765/`。

## 验收检查

```sh
node /Users/stark-tw/.agents/skills/hallmark/scripts/sloplint.mjs site --genre atmospheric --render
rg -n -i 'm[iı]ka' site
```

当前官网没有已验证的 OpenAsk 签名 APK 或正式下载 URL，因此下载入口保留为
“下载地址待接入”。
