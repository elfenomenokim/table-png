<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/logo.svg" width="96" height="96" alt="table-png: a table turned into an image">

# table-png

[한국어](README.ko.md)

A command-line tool that renders Markdown, CSV or JSON tables as PNG images for places that do not display tables.

Python 3.9+ · Pillow

[![pypi](https://img.shields.io/pypi/v/table-png?label=pypi)](https://pypi.org/project/table-png/)
[![license](https://img.shields.io/github/license/elfenomenokim/table-png)](https://github.com/elfenomenokim/table-png/blob/main/LICENSE)

[Install](#install) · [Quick start](#quick-start) · [Why](#why)

</div>

<p align="center">
  <img src="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/demo/hero.png" width="900" alt="A plain-text Markdown table beside its rendered PNG">
</p>

## Install

```console
$ pipx install table-png
$ uv tool install table-png
```

Python 3.9 or newer; Pillow is the only runtime dependency.

## Quick start

```console
$ table-png docs/demo/status.md --out /tmp/table-status.png --title "Service status"
/private/tmp/table-status.png

$ table-png docs/demo/status.csv --out /tmp/table-status-csv.png --title "Service status"
/private/tmp/table-status-csv.png

$ table-png docs/demo/status.json --out /tmp/table-status-json.png --title "Service status" --theme dark
/private/tmp/table-status-json.png
```

`status.md` can contain a Markdown pipe table. The command also reads CSV and JSON, or a table piped to `table-png - --out status.png`. `--theme dark` draws the same input for a dark background.

```markdown
| Service | State | Response |
|---|---|---:|
| API | ✅ ready | 120 ms |
| Queue | ⚠️ delayed | 3.2 s |
| Mailer | ❌ stopped | — |
```

![The generated service status table as a PNG](https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/demo/status.png)

## Why

Some chat, notification and image-only fields display Markdown pipes as text. `table-png` draws the cells into an image. It searches for CJK-capable text and emoji fonts on macOS, Linux and Windows; when a CJK font is missing, it reports the font option to use.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/diagrams/render-flow.dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/diagrams/render-flow.light.png">
  <img src="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/diagrams/render-flow.light.png" width="560" alt="A Markdown, CSV or JSON table is drawn as one PNG up to 40 rows, and as several PNGs when it is longer">
</picture>

Cells wrap to fit the image. Tables longer than `--rows-per-page` (40 by default) produce numbered PNG pages. Width is clamped to 720–1600 pixels.

## Options

| Option | Default | Purpose |
|---|---|---|
| `INPUT` | `-` (stdin) | File path or standard input |
| `-o`, `--out PATH` | required | Output image path |
| `-f`, `--format` | `auto` | `auto`, `markdown`, `csv` or `json` |
| `--title TEXT` | none | Text above the table |
| `-w`, `--width PX` | `1080` | Image width, clamped to 720–1600 |
| `--font-size PX` | `30` | Body text size |
| `--rows-per-page N` | `40` | Rows in each image |
| `--theme` | `light` | `light` or `dark` |
| `--font PATH` | found on the computer | Text font with Korean, Chinese and Japanese; or set `TABLE_PNG_FONT` |
| `--emoji-font PATH` | found on the computer | Colour emoji font; or set `TABLE_PNG_EMOJI_FONT` |
| `--json` | off | Print output path and image dimensions as JSON |

## Limits

Pillow and a suitable local font are required. This project has been exercised on macOS, Ubuntu 24.04 and Windows 11. On Windows, flag emoji render as country letters and family emoji sequences render as separate faces.

Tables with too many columns for the selected width are rejected; increase `--width` or reduce the columns.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the check that matters: render an input and look at the image.

## License

MIT. See [LICENSE](LICENSE).