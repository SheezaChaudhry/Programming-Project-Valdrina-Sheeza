def mark_as_completed(item):
    """Set the item to completed and return the message to show."""
    if item["status"] == "completed":
        return "This item is already completed."
    item["status"] = "completed"
    return "Marked as completed."


def count_progress(milestones, deadline_id):
    """Return (done, total) for the milestones of one deadline."""
    done = 0
    total = 0
    for milestone in milestones:
        if milestone["deadline_id"] == deadline_id:
            total = total + 1
            if milestone["status"] == "completed":
                done = done + 1
    return (done, total)


def progress_line(milestones, deadline_id):
    """Return the progress line, e.g. '2 of 5 milestones completed'."""
    done, total = count_progress(milestones, deadline_id)
    return f"{done} of {total} milestones completed"
