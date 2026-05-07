<div align="center">
  <img src="assets/previews/idle.gif" width="128" alt="Aemeath Mini idle preview">

  <h1>Aemeath Mini Codex Pet</h1>

  <p>
    Codex 데스크톱 앱에서 사용할 수 있는 Q 스타일 픽셀 Aemeath 커스텀 펫입니다. MIT 라이선스 픽셀 소재를 기반으로 만들었고, 공식 비주얼 특징을 참고해 Codex 고정 8x9 펫 아틀라스 형식으로 정리했습니다.
  </p>

  <p>
    <a href="README.md">简体中文</a>
    ·
    <a href="README_en.md">English</a>
    ·
    <a href="README_ja.md">日本語</a>
    ·
    <a href="README_ko.md"><strong>한국어</strong></a>
  </p>

  <p>
    <a href="#설치"><img src="https://img.shields.io/badge/Codex-Custom%20Pet-111827?style=flat-square" alt="Codex Custom Pet"></a>
    <a href="#미리보기"><img src="https://img.shields.io/badge/Pixel%20Art-Q--Style-ff8fb3?style=flat-square" alt="Q Style Pixel Art"></a>
    <img src="https://img.shields.io/badge/Atlas-8x9%20%7C%201536x1872-38bdf8?style=flat-square" alt="Atlas 8x9 1536x1872">
    <img src="https://img.shields.io/badge/States-9-8b5cf6?style=flat-square" alt="9 states">
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22c55e?style=flat-square" alt="MIT License"></a>
  </p>
</div>

> 이 자료는 팬 제작 커스텀 펫 리소스입니다. Kuro Games 또는 Wuthering Waves의 공식 프로젝트가 아닙니다.

## 미리보기

![액션 전체 보기](assets/contact-sheet.png)

### 액션 GIF

| 대기 | 오른쪽 이동 | 왼쪽 이동 |
| --- | --- | --- |
| ![idle](assets/previews/idle.gif) | ![running right](assets/previews/running-right.gif) | ![running left](assets/previews/running-left.gif) |

| 인사 | 점프 | 실패 / 혼란 |
| --- | --- | --- |
| ![waving](assets/previews/waving.gif) | ![jumping](assets/previews/jumping.gif) | ![failed](assets/previews/failed.gif) |

| 화면 대기 | 작업 중 | 리뷰 / 완료 |
| --- | --- | --- |
| ![waiting](assets/previews/waiting.gif) | ![running](assets/previews/running.gif) | ![review](assets/previews/review.gif) |

## 특징

- 분홍색 머리, 청록색 크리스털 장식, 기계식 날개 조각, 전자 유령 느낌을 살린 Q 스타일 픽셀 캐릭터입니다.
- Codex 커스텀 펫 사양에 맞춘 아틀라스: `1536x1872`, 8열 x 9행, 셀 크기 `192x208`.
- 9개의 Codex 상태 포함: `idle`, `running-right`, `running-left`, `waving`, `jumping`, `failed`, `waiting`, `running`, `review`.
- `waiting`은 화면 / 전자 유령 대기 소재, `running`은 선글라스 전자 유령 작업 소재, `review`는 완료 피드백 표정을 사용합니다.
- RGBA, 투명 배경, 미사용 셀 투명 처리를 검증했습니다.

## 설치

권장 방법: [Releases](https://github.com/cuNuo/aemeath-mini-codex-pet/releases/latest)에서 `aemeath-mini-codex-pet-v1.0.0.zip`을 다운로드하세요. 압축을 풀면 설치에 필요한 두 파일이 나옵니다.

```text
pet.json
spritesheet.webp
```

`dist` 폴더의 두 파일을 Codex 커스텀 펫 디렉터리에 복사합니다.

```text
%CODEX_HOME%\pets\aemeath-mini\
├── pet.json
└── spritesheet.webp
```

이 패키지를 만든 로컬 환경의 배치 경로는 다음과 같습니다.

```text
D:\.codex\pets\aemeath-mini\
```

바로 사용할 수 있는 파일은 이 저장소에 포함되어 있습니다.

- [dist/pet.json](dist/pet.json)
- [dist/spritesheet.webp](dist/spritesheet.webp)

Codex를 다시 시작한 뒤 커스텀 펫 목록에서 **Aemeath Mini**를 선택하세요.

## 패키지 구조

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

## 릴리스 노트

현재 공개 버전은 내부 v4 조정을 기반으로 합니다.

- `review`는 작업 완료 후의 피드백 표정을 사용합니다.
- `failed`는 물음표 / 혼란 화면 상태를 사용합니다.
- `jumping`과 `waving`의 소재는 최종 선호에 맞춰 서로 교체했습니다.
- 나머지 상태는 픽셀 캐릭터의 주요 시각 일관성을 유지합니다.

Codex 아틀라스는 각 상태 행마다 고정 프레임 수를 사용합니다. 따라서 정식 아틀라스는 Codex 행 사양에 맞춰 채워졌으며, 모든 상태를 같은 프레임 수로 억지로 맞추지는 않았습니다.

## 출처와 라이선스

- 픽셀 스프라이트 출처: [lzy-buaa-jdi/ameath](https://gitee.com/lzy-buaa-jdi/ameath), MIT License.
- 이 저장소에는 원본 MIT License가 포함되어 있으며, [NOTICE.md](NOTICE.md)에 출처를 기록했습니다.
- Aemeath, Wuthering Waves 및 관련 공식 디자인의 권리는 각 권리자에게 있습니다.
- 이 저장소는 공식 일러스트 원본을 재배포하지 않으며, Codex용으로 정리한 펫 패키지와 미리보기 자료만 포함합니다.
