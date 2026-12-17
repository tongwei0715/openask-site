# OpenAsk Website (`site/`)

Production static site for **OpenAsk** (`openask.ai` / `openask.pages.dev`), built with the W33 Porcelain Opal & Frosted Acrylic bilingual (`中文 / EN` + `?lang=en`) 3-layer parallax design system documented in `../DESIGN.md`.

## Structure

- `index.html` — Semantic bilingual single-page landing site with inline `AUTO_RELEASE_INFO` fallback, `#changelog` release ledger, and 3-channel `#download` console (`OPENASK_APK_URL` optional override at top of inline script)
- `releases.json` — Primary structured bilingual release manifest (`latest` + `history` + optional `channels` overrides)
- `update.json` — Release-script (`release.py`) compatible manifest (`version`, `tag`, `publishedAt`, bilingual `notes`, `assets.arm64`)
- `tokens.css`, `base.css`, `styles.css` — W33 porcelain white & International Cobalt (`#1B3FE4`) design tokens, accessible base defaults (`prefers-reduced-motion: reduce`), and responsive layout rules
- `assets/` — OpenAsk v2 Reciprocal Dialogue Waves SVG/favicon kit, real product WebP recordings, and `assets/art/` 2K cleanplates + true-alpha foreground occlusion layer

## Local Preview

From the repository root:

```sh
python3 -m http.server 8765 --directory site
```

Open `http://127.0.0.1:8765/` (or `http://127.0.0.1:8765/?lang=en` for English).

## Release JSON Contracts & 3-Channel Downloads

The page renders immediately from inline `AUTO_RELEASE_INFO_START ... AUTO_RELEASE_INFO_END` data in `index.html`, then asynchronously fetches `./releases.json` and `./update.json` and merges the latest version automatically:

- **3 Download Channels**:
  1. `cnPrimary` (China Fast Mirror): `channels.cnPrimary` or auto-derived `https://edgeone.gh-proxy.org/<apkUrl>`
  2. `cnBackup` (CN Backup Mirror): `channels.cnBackup` or auto-derived `https://gh-proxy.com/<apkUrl>`
  3. `global` (Global GitHub Release): `channels.global` or `<apkUrl>` (falls back to `https://github.com/tongwei0715/OpenAsk/releases` when pre-release)
- **Zero-404 Pre-Release Protection**: When `apkUrl` and `channels` are empty, China mirror buttons scroll smoothly to `#changelog`, Global links to GitHub Releases, and the status pill states that signed APK packaging is in progress. Once `releases.json`, `update.json`, or `OPENASK_APK_URL` provides a valid `http(s)` `.apk` URL, all 3 channels and hero CTAs activate automatically (ZH hero CTA -> `cnPrimary`; EN hero CTA -> `global`).
- **`releases.json` schema**: `{ schemaVersion, packageName, releasesPageUrl, latest: { version, tag, date, size, sha256, apkUrl, channels: { cnPrimary, cnBackup, global }, highlights: { zh[], en[] } }, history: [...] }`.
- **`update.json` schema (`release.py` compatible)**: `{ version, tag, publishedAt, notes: "### 中文\n...\n### English\n...", assets: { arm64: { name, size, sha256, url } } }`. Numeric `size` in bytes is formatted to `MB` automatically.

## Deployment

Published via Cloudflare Pages (`openask.pages.dev` and custom domain `openask.ai`) with Output directory set to `site`. Updating either `site/releases.json` or `site/update.json` automatically refreshes the version pill, `#changelog` ledger, and all 3 download channels site-wide.
