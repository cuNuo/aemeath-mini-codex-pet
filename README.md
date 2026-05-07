<div align="center">
  <img src="assets/previews/idle.gif" width="128" alt="Aemeath Mini idle preview">

  <h1>Aemeath Mini Codex Pet</h1>

  <p>
    给 Codex 桌面端使用的 Q 版像素爱弥斯自定义宠物。基于 MIT 像素小人素材制作，并参考《鸣潮》爱弥斯官方视觉设定，整理为 Codex 固定 8x9 精灵图格式。
  </p>

  <p>
    <a href="README.md"><strong>简体中文</strong></a>
    ·
    <a href="README_en.md">English</a>
    ·
    <a href="README_ja.md">日本語</a>
    ·
    <a href="README_ko.md">한국어</a>
  </p>

  <p>
    <a href="#安装"><img src="https://img.shields.io/badge/Codex-Custom%20Pet-111827?style=flat-square" alt="Codex Custom Pet"></a>
    <a href="#预览"><img src="https://img.shields.io/badge/Pixel%20Art-Q--Style-ff8fb3?style=flat-square" alt="Q Style Pixel Art"></a>
    <img src="https://img.shields.io/badge/Atlas-8x9%20%7C%201536x1872-38bdf8?style=flat-square" alt="Atlas 8x9 1536x1872">
    <img src="https://img.shields.io/badge/States-9-8b5cf6?style=flat-square" alt="9 states">
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22c55e?style=flat-square" alt="MIT License"></a>
  </p>
</div>

> 这是粉丝制作的自定义宠物资源，不是库洛游戏或《鸣潮》的官方项目。

## 预览

![动作总览](assets/contact-sheet.png)

### 动作 GIF

| 待机 | 右移 | 左移 |
| --- | --- | --- |
| ![idle](assets/previews/idle.gif) | ![running right](assets/previews/running-right.gif) | ![running left](assets/previews/running-left.gif) |

| 招呼 | 跳跃 | 异常 / 困惑 |
| --- | --- | --- |
| ![waving](assets/previews/waving.gif) | ![jumping](assets/previews/jumping.gif) | ![failed](assets/previews/failed.gif) |

| 屏幕待机 | 执行任务 | 完成反馈 |
| --- | --- | --- |
| ![waiting](assets/previews/waiting.gif) | ![running](assets/previews/running.gif) | ![review](assets/previews/review.gif) |

## 特色

- Q 版像素小人风格，保留粉发、蓝色晶体头饰、机械翼片与电子幽灵气质。
- 适配 Codex 自定义宠物固定规格：`1536x1872`、8 列 x 9 行、每格 `192x208`。
- 包含 9 个 Codex 状态：`idle`、`running-right`、`running-left`、`waving`、`jumping`、`failed`、`waiting`、`running`、`review`。
- `waiting` 使用屏幕 / 电子幽灵待机素材，`running` 使用墨镜电子幽灵执行任务素材，`review` 使用完成反馈表情。
- 已通过 atlas 校验：RGBA、透明背景、未使用格透明。

## 安装

推荐从 [Releases](https://github.com/cuNuo/aemeath-mini-codex-pet/releases/latest) 下载 `aemeath-mini-codex-pet-v1.0.0.zip`。解压后会得到可直接安装的两个文件：

```text
pet.json
spritesheet.webp
```

把 `dist` 目录里的两个文件复制到你的 Codex 自定义宠物目录：

```text
%CODEX_HOME%\pets\aemeath-mini\
├── pet.json
└── spritesheet.webp
```

如果你使用默认 Windows 路径，可以放在：

```text
D:\.codex\pets\aemeath-mini\
```

本仓库已经包含可直接使用的文件：

- [dist/pet.json](dist/pet.json)
- [dist/spritesheet.webp](dist/spritesheet.webp)

重启 Codex 后，在自定义宠物列表中选择 **Aemeath Mini**。

## 文件结构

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

## 版本说明

当前发布版基于内部 v4 调整：

- `review` 使用任务完成后的反馈表情素材。
- `failed` 使用问号 / 困惑屏幕状态素材。
- `jumping` 与 `waving` 的素材已按最终偏好对换。
- 其余状态保持像素小人的主视觉一致性。

Codex atlas 使用固定帧数排布，所以正式图集按 Codex 行规格填满，而不是把所有状态强行统一成相同帧数。

## 来源与授权

- 像素小人素材来源：[lzy-buaa-jdi/ameath](https://gitee.com/lzy-buaa-jdi/ameath)，原项目为 MIT License。
- 本仓库包含原 MIT License，并在 [NOTICE.md](NOTICE.md) 中记录来源。
- 爱弥斯、《鸣潮》及相关官方视觉设定归其权利方所有。
- 仓库没有打包官方立绘原图，仅发布整理后的 Codex 自定义宠物资源与预览图。
