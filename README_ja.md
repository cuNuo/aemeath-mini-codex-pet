<div align="center">
  <img src="assets/previews/idle.gif" width="128" alt="Aemeath Mini idle preview">

  <h1>Aemeath Mini Codex Pet</h1>

  <p>
    Codex デスクトップアプリ向けの、Q 版ピクセル風「愛弥斯」カスタムペットです。MIT ライセンスのピクセル素材を元に、公式ビジュアル設定を参考にしながら、Codex の固定 8x9 ペットアトラス形式へ整理しました。
  </p>

  <p>
    <a href="README.md">简体中文</a>
    ·
    <a href="README_en.md">English</a>
    ·
    <a href="README_ja.md"><strong>日本語</strong></a>
    ·
    <a href="README_ko.md">한국어</a>
  </p>

  <p>
    <a href="#インストール"><img src="https://img.shields.io/badge/Codex-Custom%20Pet-111827?style=flat-square" alt="Codex Custom Pet"></a>
    <a href="#プレビュー"><img src="https://img.shields.io/badge/Pixel%20Art-Q--Style-ff8fb3?style=flat-square" alt="Q Style Pixel Art"></a>
    <img src="https://img.shields.io/badge/Atlas-8x9%20%7C%201536x1872-38bdf8?style=flat-square" alt="Atlas 8x9 1536x1872">
    <img src="https://img.shields.io/badge/States-9-8b5cf6?style=flat-square" alt="9 states">
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22c55e?style=flat-square" alt="MIT License"></a>
  </p>
</div>

> これはファンメイドのカスタムペット素材です。Kuro Games または《鳴潮》の公式プロジェクトではありません。

## プレビュー

![アクション一覧](assets/contact-sheet.png)

### アクション GIF

| 待機 | 右移動 | 左移動 |
| --- | --- | --- |
| ![idle](assets/previews/idle.gif) | ![running right](assets/previews/running-right.gif) | ![running left](assets/previews/running-left.gif) |

| 手を振る | ジャンプ | 失敗 / 困惑 |
| --- | --- | --- |
| ![waving](assets/previews/waving.gif) | ![jumping](assets/previews/jumping.gif) | ![failed](assets/previews/failed.gif) |

| 画面待機 | 作業中 | レビュー / 完了 |
| --- | --- | --- |
| ![waiting](assets/previews/waiting.gif) | ![running](assets/previews/running.gif) | ![review](assets/previews/review.gif) |

## 特徴

- ピンク髪、青い結晶飾り、メカニカルな翼パーツ、電子幽霊らしさを持つ Q 版ピクセル小人。
- Codex 仕様のアトラス：`1536x1872`、8 列 x 9 行、1 セル `192x208`。
- 9 種類の Codex 状態に対応：`idle`、`running-right`、`running-left`、`waving`、`jumping`、`failed`、`waiting`、`running`、`review`。
- `waiting` は画面 / 電子幽霊の待機素材、`running` はサングラス電子幽霊の作業素材、`review` は完了フィードバック表情を使用しています。
- RGBA、透明背景、未使用セル透明で検証済み。

## インストール

推奨方法：[Releases](https://github.com/cuNuo/aemeath-mini-codex-pet/releases/latest) から `aemeath-mini-codex-pet-v1.0.0.zip` をダウンロードしてください。解凍すると、インストールに必要な 2 ファイルが得られます。

```text
pet.json
spritesheet.webp
```

`dist` 内の 2 ファイルを Codex のカスタムペットディレクトリへコピーします。

```text
%CODEX_HOME%\pets\aemeath-mini\
├── pet.json
└── spritesheet.webp
```

このパッケージを作成した環境では、配置先は次の通りです。

```text
D:\.codex\pets\aemeath-mini\
```

すぐに使えるファイルはこのリポジトリに含まれています。

- [dist/pet.json](dist/pet.json)
- [dist/spritesheet.webp](dist/spritesheet.webp)

Codex を再起動し、カスタムペット一覧から **Aemeath Mini** を選択してください。

## パッケージ構成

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

## リリースノート

現在の公開版は内部 v4 調整を元にしています。

- `review` はタスク完了後のフィードバック表情を使用。
- `failed` は疑問符 / 困惑した画面状態を使用。
- `jumping` と `waving` の素材は最終的な好みに合わせて入れ替え済み。
- その他の状態は、ピクセル小人としての主な見た目を維持しています。

Codex のアトラスは状態ごとに固定フレーム数を使うため、正式な図集は Codex の行仕様に合わせて埋めています。すべての状態を同じフレーム数へ無理に揃えてはいません。

## クレジットとライセンス

- ピクセル素材の出典：[lzy-buaa-jdi/ameath](https://gitee.com/lzy-buaa-jdi/ameath)、MIT License。
- このリポジトリには元の MIT License を含め、[NOTICE.md](NOTICE.md) に出典を記録しています。
- 愛弥斯、《鳴潮》および関連する公式デザインは、それぞれの権利者に帰属します。
- このリポジトリには公式立ち絵の原画像を含めていません。Codex 用に整理したペットパッケージとプレビュー素材のみを配布しています。
