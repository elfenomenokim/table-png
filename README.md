<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/logo.svg" width="96" height="96" alt="table-png logo: a table turned into an image">

# table-png

**Your table shows up as pipes and dashes? Turn it into a clean image.**

[한국어](https://github.com/elfenomenokim/table-png/blob/main/README.ko.md) · [Install](#install) · [First use](#first-use) · [Reference](https://github.com/elfenomenokim/table-png/blob/main/docs/reference.md)

[![PyPI](https://img.shields.io/pypi/v/table-png)](https://pypi.org/project/table-png/) [![tests](https://github.com/elfenomenokim/table-png/actions/workflows/tests.yml/badge.svg)](https://github.com/elfenomenokim/table-png/actions/workflows/tests.yml) [![license](https://img.shields.io/github/license/elfenomenokim/table-png)](https://github.com/elfenomenokim/table-png/blob/main/LICENSE)

</div>

<p align="center">
  <img src="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/demo/hero.png" width="900" alt="A chat message full of pipe characters beside the same service status table drawn as an image">
</p>

Chat messages, phone notifications and image-only fields often cannot show a Markdown table. table-png draws it as a PNG with one command.

Use it to:

- send a status report from a script or a bot;
- put a table on a slide or in a social post;
- let your AI agent attach a table as a picture.

## Why use it

- **No browser.** Its one Python dependency is Pillow, so it runs on a server too.
- **Korean, Chinese, Japanese and emoji.** It uses the fonts already on the computer, and stops with a message if none has these letters. Some emoji need one more step, below.
- **Takes what you have.** Markdown, CSV or JSON, from a file or from another command's output.
- **No clipped tables.** Past 40 rows you get `name-001.png`, `name-002.png`; columns that do not fit are an error.

Need to keep the styling of a pandas DataFrame, or draw a whole Markdown document? [Another tool fits better](https://github.com/elfenomenokim/table-png/blob/main/docs/reference.md#other-tools).

## Install

With [uv](https://docs.astral.sh/uv/getting-started/installation/), which brings Python if you have none. Skip the first block if you have uv.

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

On Windows, in PowerShell, use this instead:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Open a new terminal, then:

```sh
uv tool install table-png
```

`pipx install table-png` works too, with Python 3.9 or later. Command not found? Run `uv tool update-shell` (or `pipx ensurepath`) and open a new terminal.

## First use

**1. Install it** as above.

**2. Save this table** as `status.md` in the folder your terminal is in. In Windows Notepad, choose "All files" so the name does not become `status.md.txt`.

```markdown
| Service | State | Response |
|---|---|---:|
| API | ✅ ready | 120 ms |
| Queue | ⚠️ delayed | 3.2 s |
| Mailer | ❌ stopped | — |
```

**3. Draw it.**

```sh
table-png status.md --out status.png --title "Service status"
```

It prints the full path of `status.png`. Open the file: it is the table in the picture above.

**4. Use your own.** A CSV file with a header row works the same way, and `--theme dark` suits a dark chat.

```sh
table-png sales.csv --out sales.png --theme dark
```

To draw what another command prints, pipe it in. Put your command in place of `your-command`: `your-command | table-png - --out report.png`.

Using a coding agent? Paste your table and ask: "Follow https://github.com/elfenomenokim/table-png/blob/main/AGENTS.md to install table-png and give me this table as a picture."

## Before you use it

- **It is a picture.** Nobody can copy a number from it, and a screen reader cannot read it. Keep the text table.
- **Linux needs fonts.** On Debian or Ubuntu: `sudo apt install fonts-noto-cjk fonts-noto-color-emoji`.
- **Flags and skin tones on a Mac need one more library.** `✅ ⚠️ ❌` work as they are. For `🇰🇷 👍🏽 👨‍👩‍👧`, run `brew install fribidi` ([Homebrew](https://brew.sh)). On Apple Silicon, also start the command like this: `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib table-png status.md --out status.png`.
- **On Windows**, flags show as two letters and family emoji as separate faces. In Windows PowerShell 5.1, pass a file instead of piping: it sends other alphabets to programs as `?`.

[All options, JSON output, fonts and limits](https://github.com/elfenomenokim/table-png/blob/main/docs/reference.md) · [Changes](https://github.com/elfenomenokim/table-png/blob/main/CHANGELOG.md) · [Contributing](https://github.com/elfenomenokim/table-png/blob/main/CONTRIBUTING.md)

---

If it saved you a screenshot, a star helps others find it. A table drawn wrong? [Open an issue](https://github.com/elfenomenokim/table-png/issues).

[MIT](https://github.com/elfenomenokim/table-png/blob/main/LICENSE)
