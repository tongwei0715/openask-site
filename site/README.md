# OpenAsk Website (`site/`)

Production static site for **OpenAsk** (`openask.ai` / `openask.pages.dev`), built with the W33 Porcelain Opal & Frosted Acrylic bilingual (`中文 / EN` + `?lang=en`) 3-layer parallax design system documented in `../DESIGN.md`.

## Structure

- `index.html` — Semantic bilingual single-page landing site (`OPENASK_APK_URL` centralized release hook at top of inline script)
- `tokens.css`, `base.css`, `styles.css` — W33 porcelain white & International Cobalt (`#1B3FE4`) design tokens, accessible base defaults (`prefers-reduced-motion: reduce`), and responsive layout rules
- `assets/` — OpenAsk v2 Reciprocal Dialogue Waves SVG/favicon kit, real product WebP recordings, and `assets/art/` 2K cleanplates + true-alpha foreground occlusion layer

## Local Preview

From the repository root:

```sh
python3 -m http.server 8765 --directory site
```

Open `http://127.0.0.1:8765/` (or `http://127.0.0.1:8765/?lang=en` for English).

## Deployment

Published via Cloudflare Pages (`openask.pages.dev` and custom domain `openask.ai`) with Output directory set to `site`. Direct APK downloads can be switched site-wide by setting `OPENASK_APK_URL` in `site/index.html`; until a direct `.apk` URL is configured, the `#download` card directs users to GitHub Releases (`https://github.com/tongwei0715/OpenAsk/releases`).
