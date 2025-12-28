"""Console user interface for todo application."""

from typing import Optional

from . import get_tasks
from .logic import (
    add_task,
    delete_task,
    find_task_by_id,
    list_tasks,
    toggle_task_complete,
    update_task,
)
from .models import Task


def format_status(completed: bool) -> str:
    """Format task status for display.

    Args:
        completed: Whether the task is completed

    Returns:
        Status string ("[  ]" for incomplete, "[✓]" for complete)
    """
    return "[✓]" if completed else "[ ]"


def add_task_cli() -> Optional[Task]:
    """Prompt user to add a new task with error handling.

    Displays prompts for task title and optional description.
    Validates input and handles errors gracefully, allowing retries.

    Returns:
        The created Task if successful, None if user cancels or error occurs
    """
    try:
        # Get title from user
        title = input("Enter task title: ").strip()

        # Get optional description
        description = (
            input("Enter description (optional, press Enter to skip): ")
            .strip()
        )

        # Call business logic with error handling
        task = add_task(title, description)
        print(f"✓ Task added (ID: {task.id})")
        return task

    except ValueError as e:
        print(str(e))
        return None


def list_tasks_display() -> None:
    """Display all tasks in formatted list.

    Shows empty message if no tasks exist, otherwise displays a formatted
    table with task ID, status, title, and description.

    Returns:
        None
    """
    tasks = list_tasks()

    if not tasks:
        print("No tasks. Add one to get started!")
        return

    print("\n--- Tasks ---")
    for task in tasks:
        status = format_status(task.completed)
        print(f"{status} ID: {task.id} | {task.title}")
        if task.description:
            print(f"    {task.description}")
    print()


def update_task_cli() -> Optional[Task]:
    """Prompt user to update a task's title and/or description.

    Displays prompts for task ID, new title, and new description.
    Allows user to skip either field (enter empty). Validates input
    and handles errors gracefully.

    Returns:
        The updated Task if successful, None if error occurs
    """
    try:
        # Get task ID
        task_id_input = input("Enter task ID: ").strip()
        task_id = int(task_id_input)

        # Get optional new title
        new_title = input("Enter new title (press Enter to skip): ").strip()

        # Get optional new description
        new_description = input(
            "Enter new description (press Enter to skip): "
        ).strip()

        # Prepare parameters (None if skipped)
        title_param = new_title if new_title else None
        description_param = new_description if new_description else None

        # Call business logic
        task = update_task(task_id, title_param, description_param)
        print(f"✓ Task {task.id} updated")
        return task

    except ValueError as e:
        # Handle both int() conversion errors and business logic errors
        if "invalid literal" in str(e):
            print("Error: Invalid task ID")
        else:
            print(str(e))
        return None


def delete_task_cli() -> bool:
    """Prompt user to delete a task with confirmation.

    Displays prompts for task ID and deletion confirmation.
    Validates input and only deletes if user explicitly confirms.

    Returns:
        True if task was deleted, False if cancelled or error occurs
    """
    try:
        # Get task ID
        task_id_input = input("Enter task ID to delete: ").strip()
        task_id = int(task_id_input)

        # Get confirmation
        confirmation = input(
            f"Are you sure you want to delete task {task_id}? (yes/no): "
        ).strip().lower()

        if confirmation not in ["yes", "y"]:
            print("Deletion cancelled")
            return False

        # Call business logic
        delete_task(task_id)
        print(f"✓ Task {task_id} deleted")
        return True

    except ValueError as e:
        # Handle both int() conversion errors and business logic errors
        if "invalid literal" in str(e):
            print("Error: Invalid task ID")
        else:
            print(str(e))
        return False


def mark_complete_cli() -> Optional[Task]:
    """Prompt user to toggle a task's completion status.

    Displays prompt for task ID and immediately toggles the task's
    completion status. Validates input and handles errors gracefully.

    Returns:
        The updated Task if successful, None if error occurs
    """
    try:
        # Get task ID
        task_id_input = input("Enter task ID: ").strip()
        task_id = int(task_id_input)

        # Toggle completion status
        task = toggle_task_complete(task_id)

        # Display new status
        if task.completed:
            print(f"✓ Task {task.id} marked as complete")
        else:
            print(f"✓ Task {task.id} marked as incomplete")

        return task

    except ValueError as e:
        # Handle both int() conversion errors and business logic errors
        if "invalid literal" in str(e):
            print("Error: Invalid task ID")
        else:
            print(str(e))
        return None
