# OpenAsk website

This directory is the reviewable website implementation. It uses the current
OpenAsk brand assets and only copy that can be supported by the repository
documentation. No release APK is bundled here.

## Preview

From the repository root:

```sh
python3 -m http.server 8765 --directory website
```

Open `http://127.0.0.1:8765/`.

## Validation

```sh
node /Users/stark-tw/.agents/skills/hallmark/scripts/sloplint.mjs website --genre atmospheric --render
rg -n -i 'm[iı]ka' website
```

The Hallmark render captures are written to `website/.hallmark/shots/`.
The local preview is for review only; this task does not deploy the site.

## Download state

The page shows an explicit `下载地址待接入` disabled control. The repository has
no verified OpenAsk signed APK or release URL, so no download link is presented
as live.
