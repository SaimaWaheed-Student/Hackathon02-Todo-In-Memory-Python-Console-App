"""Task model definitions for the todo application."""


class Task:
    """Represents a single task in the todo list.

    Attributes:
        id: Unique identifier (auto-incremented integer)
        title: Task title (required, max 200 characters)
        description: Optional task description (max 1000 characters)
        completed: Whether the task is marked complete (default False)
    """

    def __init__(self, task_id: int, title: str, description: str = "") -> None:
        """Initialize a Task.

        Args:
            task_id: Unique identifier for the task (auto-assigned)
            title: Task title (required, non-empty)
            description: Optional task description (default: empty string)
        """
        self.id: int = task_id
        self.title: str = title
        self.description: str = description
        self.completed: bool = False  # Initially incomplete

    def mark_complete(self) -> None:
        """Mark this task as complete."""
        self.completed = True

    def mark_incomplete(self) -> None:
        """Mark this task as incomplete."""
        self.completed = False

    def __repr__(self) -> str:
        """Return a string representation of the task."""
        status = "[✓]" if self.completed else "[ ]"
        return f"{status} ID: {self.id} | {self.title}"
