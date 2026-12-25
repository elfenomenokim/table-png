# table-png 참고 문서

[README](https://github.com/elfenomenokim/table-png/blob/main/README.ko.md) · [English](https://github.com/elfenomenokim/table-png/blob/main/docs/reference.md)

## 옵션

| 옵션 | 기본값 | 기능 |
|---|---|---|
| `INPUT` | `-` (표준입력) | 파일 경로 또는 `-`. 예전 스크립트용 `--in PATH`도 같은 뜻 |
| `-o`, `--out PATH` | 필수 | 만들 이미지. 항상 PNG이고, 없는 폴더는 만듭니다 |
| `-f`, `--format` | `auto` | `auto`, `markdown`, `csv`, `json` |
| `--title TEXT` | 없음 | 표 위 제목 |
| `-w`, `--width PX` | `1080` | 이미지 너비, 720–1600으로 맞춤 |
| `--font-size PX` | `30` | 본문 글자 크기 |
| `--rows-per-page N` | `40` | 이미지 한 장에 넣을 행 수 |
| `--theme` | `light` | `light` 또는 `dark` |
| `--font PATH` | 컴퓨터에서 찾음 | 한글이 있는 글꼴. `TABLE_PNG_FONT`로도 지정 |
| `--emoji-font PATH` | 컴퓨터에서 찾음 | 컬러 이모지 글꼴. `TABLE_PNG_EMOJI_FONT`로도 지정 |
| `--json` | 끔 | 결과를 JSON으로 출력 |
| `--version` | | 버전 출력 |

## 입력

- **마크다운:** 글에서 처음 나오는 표 하나를 읽습니다. 제목, 본문, 두 번째 표, 코드 블록 안의 표는 건너뜁니다. 정렬은 `:---`, `:---:`, `---:`로 정합니다. 굵게, 기울임, 코드, 링크 표시는 지우고 글자만 남기며, `<br>`은 줄바꿈이 됩니다.
- **CSV:** 첫 줄이 열 이름입니다. 탭으로 나눈 텍스트도 읽습니다.
- **JSON:** `headers`와 `rows`가 있는 객체입니다. 열마다 `l`, `c`, `r`을 적는 `align`은 선택입니다.

```json
{"headers": ["서비스", "응답"], "rows": [["API", "120 ms"]], "align": ["l", "r"]}
```

`auto`가 형식을 잘못 짚으면 `--format`으로 정해 주세요.

## 출력

`--json`이 없으면 이미지 경로를 한 줄에 하나씩 출력합니다. `--rows-per-page`보다 긴 표는 `name-001.png`, `name-002.png` 순서로 나뉩니다.

`--json`을 붙이면 `{"ok":true,"png":…,"width":…,"height":…,"rows":…}`를 출력합니다. 여러 장이면 `png`와 `height`가 배열입니다. 실패하면 종료 코드 1과 `{"error":"…"}`가 나옵니다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/diagrams/render-flow.dark.ko.png">
  <img src="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/diagrams/render-flow.light.ko.png" width="560" alt="Markdown, CSV, JSON 표를 40행까지는 PNG 한 장으로, 더 길면 여러 장으로 그리는 그림">
</picture>

## 글꼴

글꼴은 함께 담지 않습니다. macOS와 Windows에서는 기본 글꼴을, 리눅스에서는 흔한 Noto, 나눔, Unifont 경로나 `fc-match`가 알려 주는 글꼴을 씁니다. 한글·한자·가나 글꼴이 없으면 영어 표라도 알려 주고 멈춥니다. 컬러 이모지 글꼴이 없으면 표는 그려지지만 이모지가 네모로 보일 수 있습니다.

## 여러 글자로 된 이모지

국기, 피부색, 숫자 버튼(`1️⃣`), 가족처럼 묶인 이모지(`👨‍👩‍👧`)는 유니코드 글자 여러 개가 그림 하나로 보이는 것입니다. Pillow는 [fribidi](https://github.com/fribidi/fribidi) 라이브러리를 읽을 수 있을 때만 이를 합칩니다. 없으면 table-png가 표준 오류로 알려 주고, 네모나 낱개 그림으로 그립니다.

- **macOS:** `brew install fribidi`. Apple Silicon에서는 `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib table-png …`처럼 실행합니다.
- **Debian, Ubuntu:** `libfribidi0` 패키지. 대개 이미 설치돼 있습니다.
- **Windows:** 기본 이모지 글꼴에 국기가 없어 알파벳 두 글자로 나오고, 가족 이모지는 얼굴 여러 개로 나옵니다.

내 Pillow가 합칠 수 있는지는 table-png를 실행하는 파이썬으로 `python -c "from PIL import features; print(features.check('raqm'))"`를 돌려 보면 됩니다.

## 한계

- 열이 글자 하나도 못 담을 만큼 좁으면 잘린 그림 대신 오류를 냅니다. `--width`를 늘리거나 열을 줄이세요.
- 아주 큰 표는 이미지가 많이 나옵니다. 먼저 요약하세요.
- macOS, Ubuntu 24.04, Windows 11에서 써 봤습니다. 자동 테스트는 Ubuntu, macOS, Windows에서 설치하고 표를 그려 보지만, 그 그림을 눈으로 확인하지는 않습니다.

## 다른 도구

- [dataframe_image](https://github.com/dexplo/dataframe_image): pandas DataFrame을 꾸밈 그대로 저장하고 노트북도 변환합니다.
- [mdimg](https://github.com/LolipopJ/mdimg): 마크다운이나 HTML 문서 전체를 브라우저와 CSS 템플릿으로 그립니다.
- [md-table-png](https://github.com/dgtlchika/md-table-png): 마크다운 표를 그리는 또 다른 Pillow 명령입니다. 문서는 일본어이고, 파일 안의 모든 표와 금색 테마를 지원합니다.
