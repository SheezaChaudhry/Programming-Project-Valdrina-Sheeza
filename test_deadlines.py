import os
from datetime import date

from deadlines import (days_left_text, format_deadline_row, load_deadlines,
                       next_id, parse_due_date, rows_to_lines, save_deadlines)
from milestones import build_rows

TEST_FILE = "test_deadlines.txt"


def make_deadline(deadline_id, due_date, status):
    """Return a deadline dictionary for the tests."""
    return {"id": deadline_id, "subject": "Maths", "title": "Exam",
            "due_date": due_date, "status": status}


def test_save_and_load():
    """Check that saved deadlines are loaded again unchanged."""
    deadlines = [make_deadline("1", "2026-12-06", "open")]
    save_deadlines(TEST_FILE, deadlines)
    assert load_deadlines(TEST_FILE) == deadlines
    os.remove(TEST_FILE)


def test_load_missing_file():
    """Check that a missing file gives an empty list."""
    assert load_deadlines("no_such_file.txt") == []


def test_load_skips_invalid_line():
    """Check that an invalid line in the file is skipped."""
    save_deadlines(TEST_FILE, [make_deadline("1", "2025-12-06", "open")])
    with open(TEST_FILE, "a", encoding="utf-8") as file:
        file.write("2,English,Essay,2026-13-01,open\n")
    assert len(load_deadlines(TEST_FILE)) == 1
    os.remove(TEST_FILE)


def test_parse_due_date():
    """Check that only real dates in DD.MM.YYYY are accepted."""
    assert parse_due_date("06.12.2026") == date(2026, 12, 6)
    assert parse_due_date(" 06.12.2026 ") == date(2026, 12, 6)
    assert parse_due_date("31.02.2026") is None
    assert parse_due_date("2026-12-06") is None
    assert parse_due_date("") is None


def test_next_id():
    """Check that the next id is the highest id plus one."""
    assert next_id([]) == 1
    deadlines = [make_deadline("1", "2026-12-06", "open"),
                 make_deadline("3", "2026-12-07", "open")]
    assert next_id(deadlines) == 4


def test_days_left_text():
    """Check the texts for overdue, today and days left."""
    today = date(2026, 11, 27)
    assert days_left_text(date(2026, 11, 20), today) == "OVERDUE"
    assert days_left_text(date(2026, 11, 27), today) == "Due today"
    assert days_left_text(date(2026, 11, 28), today) == "1 day left"
    assert days_left_text(date(2026, 12, 6), today) == "9 days left"


def test_completed_is_never_overdue():
    """Check that a completed deadline is never shown overdue."""
    deadline = make_deadline("1", "2026-11-20", "completed")
    row = format_deadline_row(1, deadline, date(2026, 11, 27))
    assert row == "1. Maths | Exam | 20.11.2026 | Completed"


def test_rows_to_lines():
    """Check the text lines, including the progress line."""
    deadlines = [make_deadline("1", "2026-12-06", "open")]
    milestones = [
        {"deadline_id": "1", "step": "1", "due_date": "2026-12-01",
         "status": "completed"},
        {"deadline_id": "1", "step": "2", "due_date": "2026-12-06",
         "status": "open"},
    ]
    rows = build_rows(deadlines, milestones)
    lines = rows_to_lines(rows, date(2026, 11, 27))
    assert lines == [
        "1. Maths | Exam | 06.12.2026 | 9 days left | Open",
        "2.    Step 1 | 01.12.2026 | Completed",
        "3.    Step 2 | 06.12.2026 | Open",
        "      1 of 2 milestones completed",
    ]


if __name__ == "__main__":
    test_save_and_load()
    test_load_missing_file()
    test_load_skips_invalid_line()
    test_parse_due_date()
    test_next_id()
    test_days_left_text()
    test_completed_is_never_overdue()
    test_rows_to_lines()
    print("All tests passed.")
