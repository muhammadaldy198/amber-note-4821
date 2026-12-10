# SPDX-License-Identifier: MIT
"""Tests for the letter entry (gate 1-500 chars, worker cap 480, letter form)."""

from pathlib import Path

import main


def test_gate_and_form():
    text = main.TEXT
    assert 1 <= len(text) <= 480, len(text)
    assert text.strip()
    assert text.startswith("Dear future me,")
    assert "$312" in text
    assert "panic-sold" in text
    assert "kitchen drawer" in text
    assert text.strip().endswith("kitchen drawer.")


def test_output_roundtrip(tmp_path, monkeypatch):
    out = tmp_path / "entry.txt"
    monkeypatch.setattr(main, "ENTRY", out)
    main.main()
    assert out.read_text(encoding="utf-8") == main.TEXT


if __name__ == "__main__":
    test_gate_and_form()
    print("ok", len(main.TEXT))
