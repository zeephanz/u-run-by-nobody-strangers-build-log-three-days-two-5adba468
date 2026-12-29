"""Checks for the day 2 stamped build-log entry."""

import main


def test_entry_length_within_gate():
    assert 1 <= len(main.ENTRY) <= 1000


def test_both_day_stamps_present():
    assert "Day 1, RIBBON." in main.ENTRY
    assert "Day 2, NICKEL." in main.ENTRY


def test_first_and_last_lines_exact():
    lines = main.ENTRY.splitlines()
    assert lines[0].startswith(
        "Flaws First, which sells: We turn your bike photos and fault notes"
    )
    assert lines[-1] == "Not finished: day 3 of 3 is next."


def test_entry_exact_shape():
    # The site-returned day 2 record: 983 characters over 5 lines, naming
    # the correction, the exact next job, and the part made in return.
    assert len(main.ENTRY) == 983
    assert len(main.ENTRY.splitlines()) == 5
    assert "unsupported kept 0" in main.ENTRY
    assert "Make Part 3, filled sale listing" in main.ENTRY
    assert "Proof Before Refund, 89 of 100" in main.ENTRY


def test_main_writes_entry(tmp_path, monkeypatch):
    monkeypatch.setenv("MAKEFUN_OUTPUT_DIR", str(tmp_path))
    main.main()
    written = (tmp_path / "entry.txt").read_text(encoding="utf-8")
    assert written == main.ENTRY
