"""A table with a flag says once how to fix it when Pillow cannot join emoji."""

from table_png import render
from table_png.inputs import Table


def _draw(tmp_path, cell):
    render._shaping_hint.cache_clear()
    render.render_table(Table(["a"], [[cell]]), tmp_path / "t.png", render.RenderOptions())


def test_hint_only_when_emoji_need_joining_and_pillow_cannot(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("sys.platform", "linux")
    monkeypatch.setattr(render.features, "check", lambda name: False)
    _draw(tmp_path, "\U0001F1F0\U0001F1F7")
    assert capsys.readouterr().err.count("libfribidi0") == 1

    _draw(tmp_path, "\u2705 ready")
    assert "fribidi" not in capsys.readouterr().err

    monkeypatch.setattr(render.features, "check", lambda name: True)
    _draw(tmp_path, "\U0001F1F0\U0001F1F7")
    assert "fribidi" not in capsys.readouterr().err
