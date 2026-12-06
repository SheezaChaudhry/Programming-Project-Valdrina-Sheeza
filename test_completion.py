from completion import count_progress, mark_as_completed, progress_line
from milestones import build_rows


def make_deadline(deadline_id, due_date):
    """Return a deadline dictionary for the tests."""
    return {"id": deadline_id, "subject": "Maths", "title": "Exam",
            "due_date": due_date, "status": "open"}


def make_milestone(deadline_id, step, status):
    """Return a milestone dictionary for the tests."""
    return {"deadline_id": deadline_id, "step": step,
            "due_date": "2026-12-01", "status": status}


def test_mark_as_completed():
    """Check that an item is marked as completed only once."""
    item = make_milestone("1", "1", "open")
    assert mark_as_completed(item) == "Marked as completed."
    assert item["status"] == "completed"
    assert mark_as_completed(item) == "This item is already completed."
    assert item["status"] == "completed"


def test_progress():
    """Check the count and the text of the progress line."""
    milestones = [
        make_milestone("1", "1", "completed"),
        make_milestone("1", "2", "open"),
        make_milestone("2", "1", "open"),
    ]
    assert count_progress(milestones, "1") == (1, 2)
    assert progress_line(milestones, "2") == "0 of 1 milestones completed"
    assert progress_line(milestones, "3") == "0 of 0 milestones completed"


def test_build_rows():
    """Check that milestones follow their deadline in step order."""
    deadlines = [make_deadline("2", "2026-12-06"),
                 make_deadline("1", "2026-11-20")]
    milestones = [make_milestone("1", "2", "open"),
                  make_milestone("1", "1", "open")]
    rows = build_rows(deadlines, milestones)
    kinds = []
    for kind, item in rows:
        kinds.append(kind)
    assert kinds == ["deadline", "milestone", "milestone", "deadline"]
    assert rows[0][1]["id"] == "1"
    assert rows[1][1]["step"] == "1"
    assert rows[2][1]["step"] == "2"
    assert rows[3][1]["id"] == "2"


if __name__ == "__main__":
    test_mark_as_completed()
    test_progress()
    test_build_rows()
    print("All tests passed.")
