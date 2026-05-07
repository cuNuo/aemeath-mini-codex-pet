<div align="center">
  <img src="assets/previews/idle.gif" width="128" alt="Aemeath Mini idle preview">

  <h1>Aemeath Mini Codex Pet</h1>

  <p>
    A Q-style pixel Aemeath custom pet for the Codex desktop app. It is adapted from MIT-licensed pixel desktop pet materials, follows Aemeath's official visual motifs, and is packed into Codex's fixed 8x9 pet atlas format.
  </p>

  <p>
    <a href="README.md">简体中文</a>
    ·
    <a href="README_en.md"><strong>English</strong></a>
    ·
    <a href="README_ja.md">日本語</a>
    ·
    <a href="README_ko.md">한국어</a>
  </p>

  <p>
    <a href="#installation"><img src="https://img.shields.io/badge/Codex-Custom%20Pet-111827?style=flat-square" alt="Codex Custom Pet"></a>
    <a href="#preview"><img src="https://img.shields.io/badge/Pixel%20Art-Q--Style-ff8fb3?style=flat-square" alt="Q Style Pixel Art"></a>
    <img src="https://img.shields.io/badge/Atlas-8x9%20%7C%201536x1872-38bdf8?style=flat-square" alt="Atlas 8x9 1536x1872">
    <img src="https://img.shields.io/badge/States-9-8b5cf6?style=flat-square" alt="9 states">
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22c55e?style=flat-square" alt="MIT License"></a>
  </p>
</div>

> This is a fan-made custom pet resource. It is not an official Kuro Games or Wuthering Waves project.

## Preview

![Contact sheet](assets/contact-sheet.png)

### Action GIFs

| Idle | Run Right | Run Left |
| --- | --- | --- |
| ![idle](assets/previews/idle.gif) | ![running right](assets/previews/running-right.gif) | ![running left](assets/previews/running-left.gif) |

| Wave | Jump | Failed / Confused |
| --- | --- | --- |
| ![waving](assets/previews/waving.gif) | ![jumping](assets/previews/jumping.gif) | ![failed](assets/previews/failed.gif) |

| Waiting | Working | Review / Done |
| --- | --- | --- |
| ![waiting](assets/previews/waiting.gif) | ![running](assets/previews/running.gif) | ![review](assets/previews/review.gif) |

## Features

- Q-style pixel character with pink hair, cyan crystal ornament, mechanical wing pieces, and electronic-ghost flavor.
- Codex-ready atlas: `1536x1872`, 8 columns x 9 rows, `192x208` cells.
- Includes all 9 Codex states: `idle`, `running-right`, `running-left`, `waving`, `jumping`, `failed`, `waiting`, `running`, and `review`.
- `waiting` uses the screen / electronic ghost idle material, `running` uses the sunglasses electronic ghost working material, and `review` uses the completion-feedback expression.
- Validated RGBA atlas with transparent background and transparent unused cells.

## Installation

Recommended: download `aemeath-mini-codex-pet-v1.0.0.zip` from [Releases](https://github.com/cuNuo/aemeath-mini-codex-pet/releases/latest). After extraction, you will get the two files needed for installation:

```text
pet.json
spritesheet.webp
```

Copy the two files from `dist` into your Codex custom pet directory:

```text
%CODEX_HOME%\pets\aemeath-mini\
├── pet.json
└── spritesheet.webp
```

On the local setup used to build this package, the target path is:

```text
D:\.codex\pets\aemeath-mini\
```

The ready-to-use files are included here:

- [dist/pet.json](dist/pet.json)
- [dist/spritesheet.webp](dist/spritesheet.webp)

Restart Codex and select **Aemeath Mini** from the custom pet list.

## Package Layout

```text
.
├── assets/
│   ├── contact-sheet.png
│   ├── source-gif-samples.png
│   └── previews/*.gif
├── dist/
│   ├── pet.json
│   ├── spritesheet.webp
│   ├── spritesheet.png
│   └── validation.json
├── docs/
│   └── sources-manifest.json
├── LICENSE
├── NOTICE.md
├── README.md
├── README_en.md
├── README_ja.md
└── README_ko.md
```

## Release Notes

This public package is based on the internal v4 arrangement:

- `review` uses the completion-feedback expression.
- `failed` uses the confused / question-mark screen state.
- The source materials for `jumping` and `waving` were swapped according to the final preference.
- Other states keep the main pixel-character visual style consistent.

Codex uses fixed frame counts per atlas row, so the final atlas fills each row according to the Codex state specification instead of forcing every state to use the same number of frames.

## Credits and License

- Pixel sprite source: [lzy-buaa-jdi/ameath](https://gitee.com/lzy-buaa-jdi/ameath), MIT License.
- This repository includes the original MIT License and records source details in [NOTICE.md](NOTICE.md).
- Aemeath, Wuthering Waves, and related official designs belong to their respective rights holders.
- This repository does not redistribute official splash art; it only includes the prepared Codex pet package and preview assets.
