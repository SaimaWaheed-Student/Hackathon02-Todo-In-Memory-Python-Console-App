# Evolution of Todo - Phase I

A simple, in-memory todo console application built with Python 3.13+.

## Features

- ✅ **Add Task** — Create tasks with title (required) and optional description
- ✅ **List Tasks** — View all tasks with completion status
- ✅ **Update Task** — Modify task title and/or description
- ✅ **Delete Task** — Remove tasks with confirmation
- ✅ **Mark Complete** — Toggle task completion status

## Requirements

- Python 3.13 or higher
- Standard library only (no external dependencies)

## Installation

Clone the repository and install dependencies (if using `uv`):

```bash
# Clone the repository
git clone <repository-url>
cd evolution-of-todo

# If using uv (recommended)
uv sync

# Or with standard pip
pip install -e .
```

## Usage

### Running the Application

```bash
# Using Python directly
python src/main.py

# Or if installed via pip
todo
```

### Main Menu Options

```
--- Todo Console Menu ---
1. Add Task       - Create a new task
2. List Tasks     - Display all tasks
3. Update Task    - Modify a task
4. Delete Task    - Remove a task
5. Mark Complete  - Toggle completion status
6. Help           - Display help
7. Exit           - Quit the application
```

### Example Workflow

```
Welcome to Todo Console - Phase I

--- Todo Console Menu ---
1. Add Task
2. List Tasks
...
7. Exit

Select an option (1-7): 1
Enter task title: Buy groceries
Enter description (optional, press Enter to skip): Get milk and eggs
✓ Task added (ID: 1)

Select an option (1-7): 1
Enter task title: Study Python
Enter description (optional, press Enter to skip):
✓ Task added (ID: 2)

Select an option (1-7): 2

--- Tasks ---
[ ] ID: 1 | Buy groceries
    Get milk and eggs
[ ] ID: 2 | Study Python

Select an option (1-7): 5
Enter task ID: 1
✓ Task 1 marked as complete

Select an option (1-7): 2

--- Tasks ---
[✓] ID: 1 | Buy groceries
    Get milk and eggs
[ ] ID: 2 | Study Python

Select an option (1-7): 7
Goodbye!
```

## Project Structure

```
evolution-of-todo/
├── src/
│   ├── main.py                  # Entry point
│   └── todo_console/
│       ├── __init__.py          # Package initialization and global storage
│       ├── models.py            # Task data model
│       ├── logic.py             # Business logic (CRUD operations)
│       ├── cli.py               # Console user interface
│       └── main.py              # Main menu loop
├── specs/
│   ├── features/                # Feature specifications
│   │   ├── add-task.md
│   │   ├── add-task.plan.md
│   │   ├── list-tasks.md
│   │   ├── list-tasks.plan.md
│   │   ├── update-task.md
│   │   ├── update-task.plan.md
│   │   ├── delete-task.md
│   │   ├── delete-task.plan.md
│   │   ├── mark-complete.md
│   │   ├── mark-complete.plan.md
│   │   └── main-menu.plan.md
├── pyproject.toml               # Python project configuration
├── README.md                    # This file
├── sp.constitution              # Project constitution
├── sp.specify                   # Specification guidelines
├── sp.plan                      # Planning guidelines
├── sp.task                      # Task management guidelines
├── sp.implement                 # Implementation guidelines
└── tasks.md                     # Master task list
```

## Data Model

### Task

```python
class Task:
    id: int                  # Unique auto-incrementing identifier
    title: str              # Task title (required, max 200 characters)
    description: str        # Optional description (max 1000 characters)
    completed: bool         # Completion status (default: False)
```

## Storage

- **In-memory only** — Data is cleared when the application exits
- **No persistence** — Tasks are not saved to disk
- **Single session** — Each application run starts with an empty task list

## Development Notes

This application was developed following **Spec-Driven Development (SDD)** principles:

1. Specifications first (`/specs/features/*.md`)
2. Implementation plans (`/specs/features/*.plan.md`)
3. Task breakdown (`tasks.md`)
4. Code generation (`src/`)

All code is generated according to specifications with full type hints, docstrings, and comprehensive error handling.

## Code Quality

- ✅ Type hints on all functions
- ✅ Docstrings on all modules, classes, and functions
- ✅ PEP 8 compliant
- ✅ Clean code principles
- ✅ Comprehensive error handling
- ✅ User-friendly error messages

## Testing

To test the application manually:

```bash
# Start the application
python src/main.py

# Test each feature:
# 1. Add multiple tasks
# 2. List all tasks
# 3. Update task title/description
# 4. Mark tasks complete/incomplete
# 5. Delete a task
# 6. Test error cases (invalid IDs, empty titles)
# 7. Exit with Ctrl+C or option 7
```

## Phase II & Beyond

This Phase I implementation serves as the foundation for future enhancements:

- **Phase II**: Persistence (save/load from file)
- **Phase III**: Categories and tags
- **Phase IV**: Due dates and reminders
- **Phase V**: Web interface or mobile app

## License

MIT License - See LICENSE file for details

## Contact

For issues, questions, or contributions, please open an issue or submit a pull request.

---

**Created**: 2025-12-28
**Status**: Phase I Complete
**Python Version**: 3.13+
