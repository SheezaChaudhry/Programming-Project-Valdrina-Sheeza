def mark_as_completed(item):
    """Set the item to completed and return the message to show."""
    if item["status"] == "completed":
        return "This item is already completed."
    item["status"] = "completed"
    return "Marked as completed."
  
