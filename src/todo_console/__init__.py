"""Todo Console Application - Phase I Implementation.

This package provides an in-memory task management system with a console interface.
"""

from .models import Task

# Global task storage (in-memory list)
_tasks: list[Task] = []

# Global ID counter for auto-incrementing task IDs
_next_id: int = 1


def get_tasks() -> list[Task]:
    """Get the global task storage list.

    Returns:
        List of all Task objects in storage
    """
    return _tasks


def get_next_id() -> int:
    """Get the next task ID and increment the counter.

    Returns:
        The next available task ID
    """
    global _next_id
    current_id = _next_id
    _next_id += 1
    return current_id


def reset_storage() -> None:
    """Reset global storage and ID counter (useful for testing).

    This clears all tasks and resets the ID counter to 1.
    """
    global _tasks, _next_id
    _tasks = []
    _next_id = 1


__all__ = ["Task", "get_tasks", "get_next_id", "reset_storage"]
