from datetime import date

from overview import (collect_upcoming, find_deadline, format_upcoming_row,
                      is_in_next_7_days, is_upcoming, upcoming_sort_key)

TODAY = date(2026, 12, 3)


def make_deadline(deadline_id, due_date, status):
    """Return a deadline dictionary for the tests."""
    return {"id": deadline_id, "subject": "Maths", "title": "Exam",
            "due_date": due_date, "status": status}


def make_milestone(deadline_id, step, due_date, status):
    """Return a milestone dictionary for the tests."""
    return {"deadline_id": deadline_id, "step": step,
            "due_date": due_date, "status": status}


def test_is_in_next_7_days():
    """Check the 7-day period: today and the next 6 days."""
    assert is_in_next_7_days(TODAY, date(2026, 12, 2)) is False
    assert is_in_next_7_days(TODAY, date(2026, 12, 3)) is True
    assert is_in_next_7_days(TODAY, date(2026, 12, 9)) is True
    assert is_in_next_7_days(TODAY, date(2026, 12, 10)) is False
    assert is_in_next_7_days(TODAY, date(2026, 12, 11)) is False


def test_is_upcoming():
    """Check that only open, upcoming items are included."""
    open_deadline = make_deadline("1", "2026-12-05", "open")
    done_deadline = make_deadline("1", "2026-12-05", "completed")
    overdue_deadline = make_deadline("1", "2026-12-01", "open")
    milestone = make_milestone("1", "1", "2026-12-06", "open")
    assert is_upcoming(TODAY, open_deadline) is True
    assert is_upcoming(TODAY, done_deadline) is False
    assert is_upcoming(TODAY, overdue_deadline) is False
    assert is_upcoming(TODAY, milestone) is True


def test_upcoming_sort_key():
    """Check the order: date, deadline first, then id and step."""
    deadline = ("deadline", make_deadline("3", "2026-12-05", "open"))
    milestone = ("milestone", make_milestone("1", "1", "2026-12-05", "open"))
    earlier = ("milestone", make_milestone("9", "1", "2026-12-04", "open"))
    entries = [milestone, deadline, earlier]
    assert sorted(entries, key=upcoming_sort_key) == [
        earlier, deadline, milestone]


def test_collect_upcoming():
    """Check that only open items of the next 7 days are collected."""
    deadlines = [
        make_deadline("2", "2026-12-20", "open"),
        make_deadline("3", "2026-12-05", "open"),
        make_deadline("4", "2026-12-04", "completed"),
        make_deadline("5", "2026-12-01", "open"),
    ]
    milestones = [
        make_milestone("2", "2", "2026-12-12", "open"),
        make_milestone("2", "1", "2026-12-05", "open"),
    ]
    entries = collect_upcoming(TODAY, deadlines, milestones)
    assert len(entries) == 2
    assert entries[0][0] == "deadline"
    assert entries[0][1]["id"] == "3"
    assert entries[1][0] == "milestone"
    assert entries[1][1]["step"] == "1"


def test_find_deadline():
    """Check that a deadline is found by id, or None if missing."""
    deadlines = [make_deadline("1", "2026-12-05", "open"),
                 make_deadline("2", "2026-12-06", "open")]
    assert find_deadline(deadlines, "2") == deadlines[1]
    assert find_deadline(deadlines, "9") is None


def test_format_upcoming_row():
    """Check the text of a row in the 7-day overview."""
    deadline = make_deadline("1", "2026-12-05", "open")
    milestone = make_milestone("1", "2", "2026-12-04", "open")
    assert (format_upcoming_row("deadline", deadline, deadline)
            == "05.12.2026 | Deadline | Maths | Exam")
    assert (format_upcoming_row("milestone", milestone, deadline)
            == "04.12.2026 | Milestone | Maths | Exam | Step 2")


if __name__ == "__main__":
    test_is_in_next_7_days()
    test_is_upcoming()
    test_upcoming_sort_key()
    test_collect_upcoming()
    test_find_deadline()
    test_format_upcoming_row()
    print("All tests passed.")
