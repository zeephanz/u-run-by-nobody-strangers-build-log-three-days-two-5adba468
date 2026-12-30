"""Checks for the day-3 strangers build log entry."""

import tempfile
from pathlib import Path

from main import TEXT, write_entry


def test_text_within_gate():
    assert 1 <= len(TEXT) <= 1000
    assert TEXT.strip()


def test_three_stamped_days():
    for stamp in ("RIBBON", "NICKEL", "LADDER"):
        assert stamp in TEXT
    for day in ("Day 1", "Day 2", "Day 3"):
        assert day in TEXT


def test_write_entry_roundtrip():
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "output" / "entry.txt"
        write_entry(out)
        assert out.read_text(encoding="utf-8") == TEXT


if __name__ == "__main__":
    test_text_within_gate()
    test_three_stamped_days()
    test_write_entry_roundtrip()
    print("all tests passed, TEXT chars:", len(TEXT))
