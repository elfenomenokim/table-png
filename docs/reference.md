# table-png reference

[README](https://github.com/elfenomenokim/table-png/blob/main/README.md) · [한국어](https://github.com/elfenomenokim/table-png/blob/main/docs/ko/reference.md)

## Options

| Option | Default | Purpose |
|---|---|---|
| `INPUT` | `-` (standard input) | File path, or `-`. `--in PATH` is the same, kept for old scripts |
| `-o`, `--out PATH` | required | Output image. The file is always a PNG; missing folders are created |
| `-f`, `--format` | `auto` | `auto`, `markdown`, `csv` or `json` |
| `--title TEXT` | none | Text above the table |
| `-w`, `--width PX` | `1080` | Image width, clamped to 720–1600 |
| `--font-size PX` | `30` | Body text size |
| `--rows-per-page N` | `40` | Rows in each image |
| `--theme` | `light` | `light` or `dark` |
| `--font PATH` | found on the computer | Text font with Korean, Chinese and Japanese; or set `TABLE_PNG_FONT` |
| `--emoji-font PATH` | found on the computer | Colour emoji font; or set `TABLE_PNG_EMOJI_FONT` |
| `--json` | off | Print the result as JSON |
| `--version` | | Print the version |

## Input

- **Markdown:** the first pipe table in the text. Headings, prose and later tables are ignored, and so is a table inside a code fence. `:---`, `:---:` and `---:` set alignment. Bold, italics, code marks and links are removed, keeping their text; `<br>` starts a new line.
- **CSV:** the first record is the header. Tab-separated text is read the same way.
- **JSON:** an object with `headers` and `rows`, and an optional `align` of `l`, `c` or `r` per column.

```json
{"headers": ["Service", "Response"], "rows": [["API", "120 ms"]], "align": ["l", "r"]}
```

If `auto` guesses wrong, name the format with `--format`.

## Output

Without `--json` the command prints one path per image. A table longer than `--rows-per-page` becomes `name-001.png`, `name-002.png` and so on.

With `--json` it prints `{"ok":true,"png":…,"width":…,"height":…,"rows":…}`. For several images, `png` and `height` are arrays. On failure the exit code is 1 and it prints `{"error":"…"}`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/diagrams/render-flow.dark.png">
  <img src="https://raw.githubusercontent.com/elfenomenokim/table-png/main/docs/diagrams/render-flow.light.png" width="560" alt="A Markdown, CSV or JSON table is drawn as one PNG up to 40 rows, and as several PNGs when it is longer">
</picture>

## Fonts

No font is bundled. table-png uses the fonts that macOS and Windows ship, and on Linux the usual Noto, Nanum and Unifont paths or what `fc-match` answers. Without a font for Korean, Chinese and Japanese it stops and says so, even for an English table. Without a colour emoji font the table is still drawn, and emoji may show as boxes.

## Emoji made of several characters

Flags, skin tones, keycaps (`1️⃣`) and joined people (`👨‍👩‍👧`) are several Unicode characters shown as one picture. Pillow joins them only when it can load the [fribidi](https://github.com/fribidi/fribidi) library. Without it, table-png says so on standard error and draws boxes or the separate parts.

- **macOS:** `brew install fribidi`. On Apple Silicon, run the command as `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib table-png …`.
- **Debian, Ubuntu:** the `libfribidi0` package, usually already installed.
- **Windows:** the system emoji font has no flags, so they show as two letters; joined family emoji show as separate faces.

To see whether your Pillow can join them, run `python -c "from PIL import features; print(features.check('raqm'))"` with the Python that runs table-png.

## Limits

- Columns too narrow for one character are an error, not a clipped image. Raise `--width` or drop columns.
- Very large tables make many images. Summarise first.
- Used on macOS, Ubuntu 24.04 and Windows 11. The automated tests install it and draw a table on Ubuntu, macOS and Windows; nobody checks those images by eye.

## Other tools

- [dataframe_image](https://github.com/dexplo/dataframe_image): saves a pandas DataFrame with its styling, and converts notebooks.
- [mdimg](https://github.com/LolipopJ/mdimg): draws a whole Markdown or HTML document with a headless browser and CSS templates.
- [md-table-png](https://github.com/dgtlchika/md-table-png): another Pillow command for Markdown tables, documented in Japanese, with every table in a file and a gold theme.
