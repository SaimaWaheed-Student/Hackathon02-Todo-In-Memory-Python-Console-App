"""Business logic for task operations."""

from typing import Optional, List

from . import _tasks, get_next_id
from .models import Task


def add_task(title: str, description: str = "") -> Task:
    """Add a new task to storage.

    Validates title and description per specification, creates a Task instance,
    assigns auto-incrementing ID, and appends to global storage.

    Args:
        title: Task title (required, non-empty, max 200 characters)
        description: Optional task description (max 1000 characters)

    Returns:
        The newly created Task object with assigned ID

    Raises:
        ValueError: If title is empty/invalid or description exceeds limit
    """
    # Validate and normalize title
    if not title or not title.strip():
        raise ValueError("Error: Title cannot be empty")

    title = title.strip()

    if len(title) > 200:
        raise ValueError("Error: Title too long (max 200 characters)")

    # Validate and normalize description
    if description:
        description = description.strip()

        if len(description) > 1000:
            raise ValueError("Error: Description too long (max 1000 characters)")

    # Create and store task
    task_id = get_next_id()
    task = Task(task_id, title, description)
    _tasks.append(task)

    return task


def list_tasks() -> List[Task]:
    """Retrieve all tasks from storage.

    Returns all Task objects currently stored in memory, in creation order
    (by ID ascending).

    Returns:
        List of all Task objects in storage (empty list if no tasks)
    """
    return _tasks.copy()


def find_task_by_id(task_id: int) -> Optional[Task]:
    """Find and retrieve a task by its ID.

    Searches the global task storage for a task matching the given ID.

    Args:
        task_id: The task's unique identifier

    Returns:
        The Task object if found, None otherwise
    """
    for task in _tasks:
        if task.id == task_id:
            return task
    return None


def update_task(
    task_id: int, title: str = None, description: str = None
) -> Task:
    """Update a task's title and/or description.

    Finds the task by ID, validates new values, updates in place in storage,
    and returns the updated Task.

    Args:
        task_id: The task's unique identifier
        title: New title (optional, validated if provided)
        description: New description (optional, validated if provided)

    Returns:
        The updated Task object

    Raises:
        ValueError: If task not found, or new values are invalid
    """
    task = find_task_by_id(task_id)
    if task is None:
        raise ValueError(f"Error: Task {task_id} not found")

    # Validate and update title if provided
    if title is not None:
        if not title or not title.strip():
            raise ValueError("Error: Title cannot be empty")

        title = title.strip()

        if len(title) > 200:
            raise ValueError("Error: Title too long (max 200 characters)")

        task.title = title

    # Validate and update description if provided
    if description is not None:
        description = description.strip()

        if len(description) > 1000:
            raise ValueError("Error: Description too long (max 1000 characters)")

        task.description = description

    return task


def delete_task(task_id: int) -> bool:
    """Delete a task from storage by ID.

    Finds the task by ID and removes it from global storage.

    Args:
        task_id: The task's unique identifier

    Returns:
        True if task was deleted successfully

    Raises:
        ValueError: If task not found
    """
    task = find_task_by_id(task_id)
    if task is None:
        raise ValueError(f"Error: Task {task_id} not found")

    _tasks.remove(task)
    return True


def toggle_task_complete(task_id: int) -> Task:
    """Toggle a task's completion status.

    Finds the task by ID and toggles its completed flag (False → True, True → False).

    Args:
        task_id: The task's unique identifier

    Returns:
        The updated Task object with new completion status

    Raises:
        ValueError: If task not found
    """
    task = find_task_by_id(task_id)
    if task is None:
        raise ValueError(f"Error: Task {task_id} not found")

    task.completed = not task.completed
    return task
