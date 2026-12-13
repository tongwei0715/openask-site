# Open Ask 官网 / Website

Open Ask 的官方网站源码，GitHub Pages 发布。中文版在根目录，英文版在 `en/`，
顶栏可互相切换。后续绑定自定义域名 openask.ai 时，在仓库 Settings → Pages 里填域名即可。

The official Open Ask website, published with GitHub Pages. Chinese at the root,
English under `en/`, switchable from the top bar.

## 结构 / Layout

- `index.html` — 中文版（单文件，样式与脚本内嵌）
- `en/index.html` — English version, generated, do not edit by hand
- `i18n/build_en.py` — 改完中文版后运行它重新生成英文版；有漏译会报错列出
- `assets/logo.svg` — 站点图标

## 改文案 / Editing

1. 改 `index.html`
2. `python3 i18n/build_en.py` 重新生成英文版（新文案要在脚本的映射表里补英文）
3. 提交推送，GitHub Pages 自动更新

下载与 GitHub 按钮目前是占位链接（搜 `data-placeholder`），
App 仓库建好后换成真实地址。

## 出处 / Attribution

Open Ask 基于开源项目 [Mika](https://github.com/wangzan101/Mika) 二次开发，
遵循 Apache-2.0 协议。Open Ask is built on the open-source Mika project
under the Apache-2.0 license.
