from datetime import date


from milestones import (
    check_deadline_for_split,
    check_milestone_count,
    create_milestones,
    format_date,
    generate_milestone_dates,
    is_valid_milestone,
    parse_milestone_count,
    parse_number_in_list,
    sort_deadlines,
)


DEADLINE = {
    "id": "2",
    "subject": "Programming",
    "title": "Project",
    "due_date": "2026-12-06",
    "status": "open",
}


def test_generate_milestone_dates():
    """Check that milestone dates are evenly spaced."""
    today = date(2026, 11, 29)
    deadline_date = date(2026, 12, 2)
    result = generate_milestone_dates(today, deadline_date, 3)
    assert result == [
        date(2026, 11, 30),
        date(2026, 12, 1),
        date(2026, 12, 2),
    ]
    result = generate_milestone_dates(today, deadline_date, 2)
    assert result == [date(2026, 11, 30), date(2026, 12, 2)]


def test_parse_milestone_count():
    """Check that only whole numbers above zero are accepted."""
    assert parse_milestone_count("3") == 3
    assert parse_milestone_count(" 5 ") == 5
    assert parse_milestone_count("0") is None
    assert parse_milestone_count("abc") is None
    assert parse_milestone_count("") is None
    assert parse_milestone_count("-2") is None
    assert parse_milestone_count("2.5") is None


def test_check_milestone_count():
    """Check the error for too many milestones."""
    today = date(2026, 11, 29)
    deadline_date = date(2026, 12, 2)
    message = "Too many milestones. This deadline allows at most 3."
    assert check_milestone_count(today, deadline_date, 3) is None
    assert check_milestone_count(today, deadline_date, 4) == message


def test_check_deadline_for_split():
    """Check the errors for deadlines that cannot be split."""
    today = date(2026, 11, 29)
    due_day = date(2026, 12, 6)
    after_due_day = date(2026, 12, 7)
    existing = [{"deadline_id": "2", "step": "1",
                 "due_date": "2026-12-01", "status": "open"}]
    future = "The deadline must be in the future."
    already = "This deadline already has milestones."
    assert check_deadline_for_split(today, DEADLINE, []) is None
    assert check_deadline_for_split(due_day, DEADLINE, []) == future
    assert check_deadline_for_split(after_due_day, DEADLINE, []) == future
    assert check_deadline_for_split(today, DEADLINE, existing) == already


def test_create_milestones():
    """Check that milestone dictionaries are created correctly."""
    today = date(2026, 11, 29)
    result = create_milestones(today, DEADLINE, 2)
    assert len(result) == 2
    assert result[0] == {
        "deadline_id": "2",
        "step": "1",
        "due_date": "2026-12-02",
        "status": "open",
    }
    assert result[1]["step"] == "2"
    assert result[1]["due_date"] == "2026-12-06"


def test_sort_deadlines():
    """Check that deadlines are sorted by date, then by id."""
    deadlines = [
        {"id": "10", "due_date": "2026-12-06"},
        {"id": "2", "due_date": "2026-12-06"},
        {"id": "3", "due_date": "2026-11-30"},
    ]
    result = sort_deadlines(deadlines)
    ids = []
    for deadline in result:
        ids.append(deadline["id"])
    assert ids == ["3", "2", "10"]


def test_format_date():
    """Check that dates are shown as DD.MM.YYYY."""
    assert format_date("2026-12-06") == "06.12.2026"
    assert format_date("2026-01-02") == "02.01.2026"


def test_parse_number_in_list():
    """Check that only numbers inside the list are accepted."""
    assert parse_number_in_list("1", 3) == 1
    assert parse_number_in_list("3", 3) == 3
    assert parse_number_in_list("4", 3) is None
    assert parse_number_in_list("0", 3) is None
    assert parse_number_in_list("abc", 3) is None


def test_is_valid_milestone():
    """Check that invalid milestone rows are detected."""
    valid = {"deadline_id": "2", "step": "1",
             "due_date": "2026-12-01", "status": "open"}
    bad_date = {"deadline_id": "2", "step": "1",
                "due_date": "2026-13-45", "status": "open"}
    bad_status = {"deadline_id": "2", "step": "1",
                  "due_date": "2026-12-01", "status": "done"}
    missing_field = {"deadline_id": "2", "step": "1", "status": "open"}
    assert is_valid_milestone(valid) is True
    assert is_valid_milestone(bad_date) is False
    assert is_valid_milestone(bad_status) is False
    assert is_valid_milestone(missing_field) is False


if __name__ == "__main__":
    test_generate_milestone_dates()
    test_parse_milestone_count()
    test_check_milestone_count()
    test_check_deadline_for_split()
    test_create_milestones()
    test_sort_deadlines()
    test_format_date()
    test_parse_number_in_list()
    test_is_valid_milestone()
    print("All tests passed.")
