<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/logo.svg" width="96" height="96" alt="table-png 로고: 표가 이미지로 바뀌는 모습">

# table-png

**표가 세로줄과 하이픈으로 깨져 보이나요? 깔끔한 이미지로 바꾸세요.**

[English](https://github.com/elfenomenokim/table-png/blob/main/README.md) · [설치](#설치) · [처음 쓰기](#처음-쓰기) · [참고 문서](https://github.com/elfenomenokim/table-png/blob/main/docs/ko/reference.md)

[![PyPI](https://img.shields.io/pypi/v/table-png)](https://pypi.org/project/table-png/) [![tests](https://github.com/elfenomenokim/table-png/actions/workflows/tests.yml/badge.svg)](https://github.com/elfenomenokim/table-png/actions/workflows/tests.yml) [![license](https://img.shields.io/github/license/elfenomenokim/table-png)](https://github.com/elfenomenokim/table-png/blob/main/LICENSE)

</div>

<p align="center">
  <img src="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/demo/hero.png" width="900" alt="세로줄 문자로 깨져 보이는 메시지와, 같은 서비스 현황표를 이미지로 그린 결과">
</p>

메신저나 알림에 마크다운 표를 붙이면 `|` 문자만 잔뜩 보일 때가 많습니다. table-png는 명령 한 줄로 그 표를 PNG 이미지로 그립니다.

이럴 때 씁니다.

- 스크립트나 봇이 만든 현황표를 메시지로 보낼 때
- 슬라이드나 SNS 글에 표를 넣을 때
- AI 에이전트에게 표를 그림으로 달라고 할 때

## 왜 쓰나

- **브라우저가 필요 없습니다.** 필요한 파이썬 패키지는 Pillow 하나뿐이라 서버에서도 가볍게 돕니다.
- **한글이 깨지지 않습니다.** 컴퓨터에 있는 글꼴을 찾아 한글, 한자, 가나, 이모지를 그립니다. 맞는 글꼴이 없으면 알려 주고 멈춥니다. 일부 이모지는 아래처럼 준비가 하나 더 필요합니다.
- **가진 데이터를 그대로 넣습니다.** 마크다운, CSV, JSON을 파일로 읽거나 다른 명령의 출력으로 받습니다.
- **잘린 표를 만들지 않습니다.** 40행이 넘으면 `name-001.png`, `name-002.png`로 나누고, 열이 다 들어가지 않으면 오류를 냅니다.

pandas DataFrame의 꾸밈을 그대로 살리거나 마크다운 문서 전체를 그림으로 바꾸려면 [다른 도구가 낫습니다](https://github.com/elfenomenokim/table-png/blob/main/docs/ko/reference.md#다른-도구).

## 설치

[uv](https://docs.astral.sh/uv/getting-started/installation/)를 쓰면 파이썬이 없어도 알아서 받아 옵니다. uv가 이미 있으면 첫 명령은 건너뛰세요.

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows는 PowerShell에서 이 명령을 대신 씁니다.

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

터미널을 새로 연 뒤 설치합니다.

```sh
uv tool install table-png
```

파이썬 3.9 이상이 있으면 `pipx install table-png`도 됩니다. 명령을 찾을 수 없다고 나오면 `uv tool update-shell`(pipx는 `pipx ensurepath`)을 실행하고 터미널을 새로 여세요.

## 처음 쓰기

**1. 위처럼 설치합니다.**

**2. 터미널이 열린 폴더에 아래 표를 `status.md`로 저장합니다.** Windows 메모장에서는 파일 형식을 "모든 파일"로 골라야 `status.md.txt`가 되지 않습니다.

```markdown
| Service | State | Response |
|---|---|---:|
| API | ✅ ready | 120 ms |
| Queue | ⚠️ delayed | 3.2 s |
| Mailer | ❌ stopped | — |
```

**3. 그립니다.**

```sh
table-png status.md --out status.png --title "Service status"
```

만들어진 `status.png`의 전체 경로가 출력됩니다. 파일을 열면 위 그림의 표가 보입니다.

**4. 내 표로 바꿔 봅니다.** 첫 줄에 열 이름이 있는 CSV도 똑같이 됩니다. 어두운 대화창에 보낼 때는 `--theme dark`를 붙입니다.

```sh
table-png sales.csv --out sales.png --theme dark
```

다른 명령이 출력하는 표는 파이프로 넘깁니다. `표_출력_명령` 자리에 내 명령을 넣으세요: `표_출력_명령 | table-png - --out report.png`

코딩 에이전트를 쓴다면 표를 붙여 넣고 이렇게 시키세요. "https://github.com/elfenomenokim/table-png/blob/main/AGENTS.md 를 따라 table-png를 설치하고 이 표를 그림으로 만들어 줘."

## 알아 둘 것

- **결과는 그림입니다.** 받은 사람이 숫자를 복사할 수 없고 화면 낭독기도 읽지 못합니다. 원본 표는 남겨 두세요.
- **리눅스는 글꼴을 설치해야 합니다.** Debian, Ubuntu라면 `sudo apt install fonts-noto-cjk fonts-noto-color-emoji`.
- **Mac에서 국기와 피부색 이모지는 라이브러리가 하나 더 필요합니다.** `✅ ⚠️ ❌`는 그냥 나옵니다. `🇰🇷 👍🏽 👨‍👩‍👧`를 쓰려면 [Homebrew](https://brew.sh)로 `brew install fribidi`를 실행하세요. Apple Silicon에서는 명령도 `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib table-png status.md --out status.png`처럼 실행합니다.
- **Windows에서는** 국기가 알파벳 두 글자로, 가족 이모지는 얼굴 여러 개로 나옵니다. Windows PowerShell 5.1에서는 파이프 대신 파일로 넘기세요. 파이프로 보낸 한글은 `?`가 됩니다.

[옵션, JSON 출력, 글꼴, 한계](https://github.com/elfenomenokim/table-png/blob/main/docs/ko/reference.md) · [변경 내역](https://github.com/elfenomenokim/table-png/blob/main/CHANGELOG.md) · [기여하기](https://github.com/elfenomenokim/table-png/blob/main/CONTRIBUTING.md)

---

화면을 캡처하는 수고를 덜었다면 별을 눌러 주세요. 다른 사람이 찾는 데 도움이 됩니다. 표가 이상하게 그려지면 [이슈로 알려 주세요](https://github.com/elfenomenokim/table-png/issues).

[MIT](https://github.com/elfenomenokim/table-png/blob/main/LICENSE)
