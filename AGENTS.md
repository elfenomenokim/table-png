# AGENTS.md — table-png

Instructions for an AI agent asked to put a table somewhere that cannot show a Markdown table.

## Set up for a user

Goal: `table-png` turns a Markdown, CSV or JSON table into a PNG (correct Korean, Chinese, Japanese and emoji) for places that cannot show a table. Nothing here needs the person.

1. Check what is present.
   - `uv --version` prints a version. If not: `curl -LsSf https://astral.sh/uv/install.sh | sh`, then `export PATH="$HOME/.local/bin:$PATH"` (or open a new shell).
   - Fonts: macOS and Windows have CJK and emoji fonts. On Linux check `fc-list | grep -i -E "noto.*cjk|noto.*emoji"`; if empty: `sudo apt install fonts-noto-cjk fonts-noto-color-emoji` (tell the user before using sudo).
2. Install: `uv tool install table-png`. It ends with `Installed 1 executable: table-png`; `table-png --version` prints `table-png 0.1.3` or newer. `uv tool update-shell` puts `~/.local/bin` on PATH for later shells. Pillow comes with it; uv fetches Python if needed. (`uvx table-png ...` runs it once without installing.)
3. Prove it:
   ```sh
   d=$(mktemp -d); printf '| Service | State |\n|---|---|\n| API | ✅ ready |\n| 대기열 | ⚠️ delayed |\n' > $d/t.md
   table-png $d/t.md --out $d/t.png --title "Service status"; file $d/t.png
   ```
   It prints the output path and `file` says `PNG image data, ... x ...`. Open the image once (`open $d/t.png` on macOS) and check the Korean text and emoji are drawn, not boxes. Delete `$d` afterwards.
4. If it fails, in this order:
   - `table-png: command not found`: `~/.local/bin` is not on PATH (step 2).
   - `no CJK-capable font found` (exit 1): install a font (step 1) or pass `--font /real/path.ttf`; do not invent a path.
   - Boxes instead of emoji: no emoji font; install it or pass `--emoji-font`.
   - Boxes or separate parts for flags, skin tones or joined emoji (stderr names the `fribidi` library): on macOS `brew install fribidi`, and on Apple Silicon run with `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib`; on Debian or Ubuntu `sudo apt install libfribidi0` (tell the user before using sudo).
   - Wrong columns: force `--format markdown|csv|json`, since detection can guess wrong.

## Repository work

- Python package: `src/table_png/`; CLI: `src/table_png/cli.py`; renderer: `src/table_png/render.py`.
- Run from this directory with `python -m table_png --help` or install the checkout with `python -m pip install -e .`.
- The only runtime dependency is Pillow. Keep parsing, font choice and drawing in their current modules.
- Run `python -m pytest tests` after changing emoji handling; there is no lint command. Do not claim additional platform coverage from a local macOS run.
- Preserve explicit font selection and the current failure message when a CJK font cannot be found.
- Demo inputs belong under `docs/demo/`; use made-up service rows and do not put user tables in committed examples.

## When to use it

Use it when the destination renders Markdown as plain text or drops tables: a chat message, a phone notification, a bot reply, an image-only field, a slide, a PDF, a social post, an issue comment that strips tables.

Do not use it when the destination already renders Markdown (GitHub, most wikis, most chat clients with Markdown on), or when the user asked for text. Do not use it to make a picture of something that is not a table.

## Use

```console
$ table-png table.md --out table.png --theme dark --title "제목"
```

- Input: a file path, or `-` for stdin (the default). JSON, Markdown pipe table, or CSV; `--format` forces one when detection would guess wrong.
- Output: `--out` is required. More than `--rows-per-page` rows (default 40) produce `table-001.png`, `table-002.png`, … — attach every page.
- Ask for the machine-readable result with `--json`: `{"ok":true,"png":…,"width":…,"height":…,"rows":…}`. `png` and `height` are arrays when paginated. On failure the exit code is 1 and the object is `{"error":"…"}`.
- Width is clamped to 720–1600 px. For a narrow chat column, `--width 720`; for a slide, `--width 1600`.

## Verify before you attach

1. The command exited 0 and printed a path.
2. The file exists and is larger than a few hundred bytes.
3. Open the image once and check that the header row, the numbers and any CJK text are visible and not clipped.

## Do not

- Do not paste the Markdown table into the message as well; send the image instead of both.
- Do not invent fonts or set `--font` to a font you have not checked exists. If the run fails with "no CJK-capable font found", install one or pass a real path.
- Do not use the tool for tables over a few hundred rows; pagination produces many files. Summarize first.
- Do not treat the rendered image as a data source later; keep the original table.

- If columns cannot fit their text at the chosen width, increase `--width` or reduce the columns.

## Code Review Rules

A change is a real defect when it:

- renders a table with CJK text or a colour emoji in a font that cannot draw it, or loses the explicit font failure message.
- drops rows or clips cells instead of paginating at `--rows-per-page`.
- lets the output width leave the documented 720–1600 px clamp.
- stops the `--json` result from being `{"ok":true,...}` with `png` and `height` as arrays for paginated output, or changes the exit code 1 plus `{"error":...}` failure shape.
- misdetects the input format, so a JSON, Markdown pipe table or CSV input is parsed into the wrong table.
- adds a runtime dependency beyond Pillow, or breaks Python 3.9.

Not defects: wording, formatting, comment style, requested extra tests, or a renamed helper.
