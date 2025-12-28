# Tasks: Evolution of Todo - Phase I

**Input**: Design documents from `/specs/features/`
**Prerequisites**: All spec.md and plan.md files (required)

**Organization**: Tasks are grouped by phase and feature to enable independent implementation with clear sequencing.

---

## Format: `[ID] [P?] [Feature] Description`

- **[ID]**: Task number (1-20)
- **[P]**: Can run in parallel with other [P] tasks at same phase (different files, no dependencies)
- **[Feature]**: Which feature this task belongs to (ADD, LIST, UPDATE, DELETE, COMPLETE, SETUP)
- Exact file paths and success criteria included for each task

---

## Phase 1: Foundation (Task 1)

### Task 1: Define Task Model and Global Storage

**Feature**: SETUP
**Objective**: Create the Task data class and initialize in-memory task storage system.

**Files to Create/Modify**:
- `src/todo_console/models.py` (create)
- `src/todo_console/__init__.py` (create, export Task)

**Requirements**:
- MUST: Task class with attributes: id (int), title (str), description (str), completed (bool)
- MUST: Type hints on all attributes
- MUST: Docstring for Task class and __init__ method
- MUST: Initialize completed to False by default
- MUST: Global storage initialized as empty list
- MUST: Global ID counter initialized at 1

**Success Criteria**:
- [x] Task class defined with all 4 attributes
- [x] Type hints: id: int, title: str, description: str, completed: bool
- [x] Can instantiate: Task(1, "Buy milk") → completed defaults to False
- [x] Can instantiate: Task(1, "Buy milk", "2% milk") with description
- [x] Docstring present on Task class
- [x] Docstring present on __init__ method
- [x] Global storage: _tasks = []
- [x] Global counter: _next_id = 1
- [x] Files created at correct paths

**Dependencies**: None (foundational)

**Estimated Effort**: 15 minutes

---

## Phase 2: Core Business Logic (Tasks 2-7)

Tasks in this phase are **sequential** (each builds on previous). Do NOT run in parallel.

### Task 2: Implement add_task() Business Logic Function

**Feature**: ADD
**Objective**: Create the function to add tasks with validation per spec.

**Files to Create/Modify**:
- `src/todo_console/logic.py` (create)

**Requirements**:
- MUST: Function signature: `def add_task(title: str, description: str = "") -> Task:`
- MUST: Validate title: non-empty, ≤200 characters
- MUST: Validate description: if provided, ≤1000 characters
- MUST: Strip whitespace from title and description
- MUST: Assign auto-incrementing ID
- MUST: Create Task instance and append to global storage
- MUST: Return created Task
- MUST: Raise ValueError with exact spec error messages
- MUST: Type hints and docstring

**Success Criteria**:
- [x] Function accepts title and optional description
- [x] Rejects empty title: ValueError("Error: Title cannot be empty")
- [x] Rejects long title (>200): ValueError("Error: Title too long (max 200 characters)")
- [x] Rejects long description (>1000): ValueError("Error: Description too long (max 1000 characters)")
- [x] Strips whitespace: title.strip(), description.strip()
- [x] Assigns auto-incrementing ID (1, 2, 3, ...)
- [x] Creates Task with correct attributes
- [x] Appends to global _tasks list
- [x] Returns Task object
- [x] Type hints on all parameters and return
- [x] Docstring present

**Dependencies**: Task 1 (requires models.py)

**Estimated Effort**: 30 minutes

---

### Task 3: Implement list_tasks() Function

**Feature**: LIST
**Objective**: Create the function to retrieve all tasks from storage.

**Files to Create/Modify**:
- `src/todo_console/logic.py` (modify/enhance)

**Requirements**:
- MUST: Function signature: `def list_tasks() -> List[Task]:`
- MUST: Return all tasks from global storage in creation order
- MUST: Return empty list if no tasks exist
- MUST: Type hints: List[Task]
- MUST: Docstring

**Success Criteria**:
- [x] Function returns List[Task]
- [x] Returns all tasks in _tasks list
- [x] Returns empty list [] if _tasks is empty
- [x] Maintains creation order (ID ascending)
- [x] Type hints: List[Task] return type
- [x] Docstring present

**Dependencies**: Task 1 (requires models.py)

**Estimated Effort**: 15 minutes

---

### Task 4: Implement find_task_by_id() Helper Function

**Feature**: UPDATE, DELETE, COMPLETE
**Objective**: Create helper function to find and retrieve a task by its ID.

**Files to Create/Modify**:
- `src/todo_console/logic.py` (modify/enhance)

**Requirements**:
- MUST: Function signature: `def find_task_by_id(task_id: int) -> Optional[Task]:`
- MUST: Search storage for task with matching ID
- MUST: Return Task if found, None if not found
- MUST: Type hints: Optional[Task]
- MUST: Docstring

**Success Criteria**:
- [x] Function accepts task_id: int
- [x] Iterates through _tasks list
- [x] Compares task.id == task_id
- [x] Returns Task object if found
- [x] Returns None if not found
- [x] Type hints: int parameter, Optional[Task] return
- [x] Docstring present

**Dependencies**: Task 1 (requires models.py)

**Estimated Effort**: 15 minutes

---

### Task 5: Implement update_task() Function

**Feature**: UPDATE
**Objective**: Create the function to update task title and/or description.

**Files to Create/Modify**:
- `src/todo_console/logic.py` (modify/enhance)

**Requirements**:
- MUST: Function signature: `def update_task(task_id: int, title: str = None, description: str = None) -> Task:`
- MUST: Validate new title if provided (non-empty, ≤200 chars)
- MUST: Validate new description if provided (≤1000 chars)
- MUST: Update task in storage
- MUST: Preserve unchanged fields
- MUST: Raise ValueError with spec error messages
- MUST: Return updated Task
- MUST: Type hints and docstring

**Success Criteria**:
- [x] Function accepts task_id, optional title, optional description
- [x] Calls find_task_by_id(task_id)
- [x] Raises ValueError if task not found: "Error: Task [ID] not found"
- [x] Validates new title if provided (non-empty, ≤200)
- [x] Validates new description if provided (≤1000)
- [x] Updates task attributes in place
- [x] Preserves fields not being updated
- [x] Returns updated Task
- [x] Type hints and docstring present

**Dependencies**: Task 4 (requires find_task_by_id)

**Estimated Effort**: 30 minutes

---

### Task 6: Implement delete_task() Function

**Feature**: DELETE
**Objective**: Create the function to delete a task from storage.

**Files to Create/Modify**:
- `src/todo_console/logic.py` (modify/enhance)

**Requirements**:
- MUST: Function signature: `def delete_task(task_id: int) -> bool:`
- MUST: Find task by ID (use find_task_by_id)
- MUST: Remove task from storage
- MUST: Raise ValueError if task not found
- MUST: Return True on success
- MUST: Type hints and docstring

**Success Criteria**:
- [x] Function accepts task_id: int
- [x] Calls find_task_by_id(task_id)
- [x] Raises ValueError if not found: "Error: Task [ID] not found"
- [x] Removes task from _tasks list
- [x] Returns True on success
- [x] Type hints: int parameter, bool return
- [x] Docstring present

**Dependencies**: Task 4 (requires find_task_by_id)

**Estimated Effort**: 15 minutes

---

### Task 7: Implement toggle_task_complete() Function

**Feature**: COMPLETE
**Objective**: Create the function to toggle a task's completion status.

**Files to Create/Modify**:
- `src/todo_console/logic.py` (modify/enhance)

**Requirements**:
- MUST: Function signature: `def toggle_task_complete(task_id: int) -> Task:`
- MUST: Find task by ID (use find_task_by_id)
- MUST: Toggle completed status (False → True, True → False)
- MUST: Update task in storage
- MUST: Raise ValueError if task not found
- MUST: Return updated Task
- MUST: Type hints and docstring

**Success Criteria**:
- [x] Function accepts task_id: int
- [x] Calls find_task_by_id(task_id)
- [x] Raises ValueError if not found: "Error: Task [ID] not found"
- [x] Toggles: task.completed = not task.completed
- [x] Updates in place in storage
- [x] Returns updated Task
- [x] Type hints: int parameter, Task return
- [x] Docstring present

**Dependencies**: Task 4 (requires find_task_by_id)

**Estimated Effort**: 15 minutes

---

## Phase 3: CLI/User Interface (Tasks 8-13)

Tasks in this phase **can run in parallel** [P] after Phase 2 is complete (different feature modules).

### [P] Task 8: Implement Status Formatter Helper Function

**Feature**: LIST
**Objective**: Create helper function to format task status for display.

**Files to Create/Modify**:
- `src/todo_console/cli.py` (create)

**Requirements**:
- MUST: Function signature: `def format_status(completed: bool) -> str:`
- MUST: Return "[  ]" (two spaces) when completed=False
- MUST: Return "[✓]" (checkmark) when completed=True
- MUST: Type hints and docstring

**Success Criteria**:
- [x] Function accepts completed: bool
- [x] Returns "[  ]" exactly when completed is False
- [x] Returns "[✓]" exactly when completed is True
- [x] Type hints: bool parameter, str return
- [x] Docstring present

**Dependencies**: Task 2+ (Phase 2 complete)

**Estimated Effort**: 10 minutes

---

### [P] Task 9: Implement add_task_cli() Function with Error Handling

**Feature**: ADD
**Objective**: Create CLI prompts for adding tasks with comprehensive error handling.

**Files to Create/Modify**:
- `src/todo_console/cli.py` (create/enhance)

**Requirements**:
- MUST: Function signature: `def add_task_cli() -> Optional[Task]:`
- MUST: Display "Enter task title: " prompt
- MUST: Display "Enter description (optional, press Enter to skip): " prompt
- MUST: Call add_task(title, description)
- MUST: Catch ValueError and display error message
- MUST: Allow retry on error
- MUST: Display "✓ Task added (ID: [ID])" on success
- MUST: Return Task on success, None on failure
- MUST: Type hints and docstring

**Success Criteria**:
- [x] Function displays "Enter task title: " prompt
- [x] Accepts user input for title
- [x] Displays "Enter description (optional, press Enter to skip): " prompt
- [x] Accepts user input for description
- [x] Calls add_task(title, description)
- [x] Wraps in try/except to catch ValueError
- [x] Displays error messages from spec exactly
- [x] Allows retry after error
- [x] Displays "✓ Task added (ID: X)" with correct ID
- [x] Returns Task on success
- [x] Type hints and docstring present

**Dependencies**: Task 2 (requires add_task)

**Estimated Effort**: 30 minutes

---

### [P] Task 10: Implement list_tasks_display() Function

**Feature**: LIST
**Objective**: Create CLI function to display all tasks in formatted list.

**Files to Create/Modify**:
- `src/todo_console/cli.py` (create/enhance)

**Requirements**:
- MUST: Function signature: `def list_tasks_display() -> None:`
- MUST: Call list_tasks() to get tasks
- MUST: Display "No tasks. Add one to get started!" if empty
- MUST: Display "--- Tasks ---" separator if not empty
- MUST: Format: "[status] ID: [id] | [title]"
- MUST: Display description indented on next line if present
- MUST: Display blank line after list
- MUST: Use format_status() helper
- MUST: Docstring

**Success Criteria**:
- [ ] Function calls list_tasks()
- [ ] Checks if tasks list is empty
- [ ] Empty case: displays "No tasks. Add one to get started!"
- [ ] Non-empty case: displays "--- Tasks ---"
- [ ] Each task: "[status] ID: [id] | [title]"
- [ ] Description on next line indented: "    [description]"
- [ ] Blank line after list
- [ ] Uses format_status() for status indicator
- [ ] Docstring present

**Dependencies**: Task 3 (requires list_tasks), Task 8 (requires format_status)

**Estimated Effort**: 20 minutes

---

### [P] Task 11: Implement update_task_cli() Function with Error Handling

**Feature**: UPDATE
**Objective**: Create CLI prompts for updating tasks with error handling.

**Files to Create/Modify**:
- `src/todo_console/cli.py` (create/enhance)

**Requirements**:
- MUST: Function signature: `def update_task_cli() -> Optional[Task]:`
- MUST: Display "Enter task ID: " prompt
- MUST: Display "Enter new title (press Enter to skip): " prompt
- MUST: Display "Enter new description (press Enter to skip): " prompt
- MUST: Call update_task() with user input
- MUST: Validate task_id is integer
- MUST: Catch ValueError and display error message
- MUST: Allow retry on error
- MUST: Display "✓ Task [ID] updated" on success
- MUST: Return Task on success
- MUST: Type hints and docstring

**Success Criteria**:
- [ ] Function displays "Enter task ID: " prompt
- [ ] Validates task_id input is integer
- [ ] Displays "Enter new title (press Enter to skip): " prompt
- [ ] Displays "Enter new description (press Enter to skip): " prompt
- [ ] Pressing Enter skips field (empty string)
- [ ] Calls update_task(task_id, title, description)
- [ ] Wraps in try/except to catch ValueError
- [ ] Displays error messages from spec exactly
- [ ] Allows retry after error
- [ ] Displays "✓ Task [ID] updated" on success
- [ ] Returns Task on success
- [ ] Type hints and docstring present

**Dependencies**: Task 5 (requires update_task)

**Estimated Effort**: 30 minutes

---

### [P] Task 12: Implement delete_task_cli() Function with Error Handling

**Feature**: DELETE
**Objective**: Create CLI prompts for deleting tasks with confirmation.

**Files to Create/Modify**:
- `src/todo_console/cli.py` (create/enhance)

**Requirements**:
- MUST: Function signature: `def delete_task_cli() -> bool:`
- MUST: Display "Enter task ID to delete: " prompt
- MUST: Display confirmation: "Are you sure you want to delete task [ID]? (yes/no): "
- MUST: Validate task_id is integer
- MUST: Only delete if user confirms with "yes" or "y" (case-insensitive)
- MUST: Call delete_task() only if confirmed
- MUST: Display "✓ Task [ID] deleted" on success
- MUST: Display "Deletion cancelled" if declined
- MUST: Catch ValueError and display error message
- MUST: Return bool (True if deleted, False if cancelled)
- MUST: Type hints and docstring

**Success Criteria**:
- [ ] Function displays "Enter task ID to delete: " prompt
- [ ] Validates task_id input is integer
- [ ] Displays confirmation prompt with task ID
- [ ] Accepts "yes", "y" (case-insensitive) for confirmation
- [ ] Accepts "no", "n" (case-insensitive) to cancel
- [ ] Calls delete_task() only if confirmed
- [ ] Displays "✓ Task [ID] deleted" on success
- [ ] Displays "Deletion cancelled" if user declines
- [ ] Wraps in try/except to catch ValueError
- [ ] Displays error messages from spec exactly
- [ ] Returns True if deleted, False if cancelled
- [ ] Type hints and docstring present

**Dependencies**: Task 6 (requires delete_task)

**Estimated Effort**: 30 minutes

---

### [P] Task 13: Implement mark_complete_cli() Function with Error Handling

**Feature**: COMPLETE
**Objective**: Create CLI prompts for toggling task completion status.

**Files to Create/Modify**:
- `src/todo_console/cli.py` (create/enhance)

**Requirements**:
- MUST: Function signature: `def mark_complete_cli() -> Optional[Task]:`
- MUST: Display "Enter task ID: " prompt
- MUST: Validate task_id is integer
- MUST: Call toggle_task_complete(task_id)
- MUST: Display new status message based on result
- MUST: Catch ValueError and display error message
- MUST: Allow retry on error
- MUST: Return Task on success
- MUST: Type hints and docstring

**Success Criteria**:
- [ ] Function displays "Enter task ID: " prompt
- [ ] Validates task_id input is integer
- [ ] Calls toggle_task_complete(task_id)
- [ ] Checks completed status to determine message
- [ ] If toggled to complete: displays "✓ Task [ID] marked as complete"
- [ ] If toggled to incomplete: displays "✓ Task [ID] marked as incomplete"
- [ ] Wraps in try/except to catch ValueError
- [ ] Displays error messages from spec exactly
- [ ] Allows retry after error
- [ ] Returns Task on success
- [ ] Type hints and docstring present

**Dependencies**: Task 7 (requires toggle_task_complete)

**Estimated Effort**: 25 minutes

---

## Phase 4: Integration (Tasks 14-15)

Tasks in this phase are **sequential** (menu integration must happen after all CLI functions).

### Task 14: Implement Main Menu Display & Command Dispatch

**Feature**: SETUP
**Objective**: Create the main menu loop with command options and dispatch logic.

**Files to Create/Modify**:
- `src/todo_console/main.py` (create)

**Requirements**:
- MUST: Display menu with 7 options (Add, List, Update, Delete, Complete, Help, Exit)
- MUST: Accept numeric input (1-7)
- MUST: Dispatch to correct CLI function based on selection
- MUST: Implement while True loop that continues until user selects Exit
- MUST: Handle invalid menu selections gracefully
- MUST: Return to menu after each action
- MUST: Docstring

**Menu Options**:
```
--- Todo Console Menu ---
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Help
7. Exit
```

**Success Criteria**:
- [ ] Menu displays all 7 options clearly
- [ ] Accepts numeric input (1-7)
- [ ] Option 1 calls add_task_cli()
- [ ] Option 2 calls list_tasks_display()
- [ ] Option 3 calls update_task_cli()
- [ ] Option 4 calls delete_task_cli()
- [ ] Option 5 calls mark_complete_cli()
- [ ] Option 6 displays help message
- [ ] Option 7 exits application with "Goodbye!" message
- [ ] Invalid selection shows error message, returns to menu
- [ ] Menu loop continues until option 7 selected
- [ ] Docstring present

**Dependencies**: Tasks 9, 10, 11, 12, 13 (all CLI functions must be complete)

**Estimated Effort**: 30 minutes

---

### Task 15: Add Application Entry Point

**Feature**: SETUP
**Objective**: Create the entry point script that starts the application.

**Files to Create/Modify**:
- `src/main.py` (create)
- `pyproject.toml` (create/verify)

**Requirements**:
- MUST: `src/main.py` is executable entry point
- MUST: Contains main() function or entry logic
- MUST: Imports and calls menu loop from main.py in todo_console
- MUST: Handle KeyboardInterrupt (Ctrl+C) gracefully
- MUST: Display "Goodbye!" message on exit
- MUST: Docstring on module
- MUST: `pyproject.toml` configured for Python 3.13+
- MUST: Entry point script can be run: `python src/main.py` or `python -m src`

**Success Criteria**:
- [ ] `src/main.py` created and executable
- [ ] Contains main() function
- [ ] Imports menu function from main.py in todo_console
- [ ] Calls menu function when script runs
- [ ] Catches KeyboardInterrupt (Ctrl+C)
- [ ] Displays "Goodbye!" on exit
- [ ] Module docstring present
- [ ] `pyproject.toml` created with Python 3.13+ requirement
- [ ] Script can run: `python src/main.py`
- [ ] Application starts and displays menu

**Dependencies**: Task 14 (requires main menu implementation)

**Estimated Effort**: 20 minutes

---

## Phase 5: Testing & Validation (Optional)

After all 15 tasks complete, perform end-to-end testing:

### Manual Testing Checklist:
- [ ] Application starts: `python src/main.py`
- [ ] Menu displays correctly
- [ ] Add Task: Create 3 tasks (with/without description)
- [ ] List Tasks: Verify all tasks display correctly with status
- [ ] Update Task: Modify title/description of each task
- [ ] Delete Task: Delete one task with confirmation
- [ ] Mark Complete: Toggle status of remaining tasks
- [ ] Exit: Graceful exit with "Goodbye!" message
- [ ] Error handling: Test invalid IDs, empty titles, long descriptions
- [ ] All output matches spec examples exactly

---

## Task Dependency Summary

```
Phase 1: Foundation
  Task 1 (Models & Storage)
    ↓
Phase 2: Core Logic (Sequential)
  Task 2 (add_task)
  Task 3 (list_tasks)
  Task 4 (find_task_by_id)
    ↓
  Task 5 (update_task) ← depends on Task 4
  Task 6 (delete_task) ← depends on Task 4
  Task 7 (toggle_task_complete) ← depends on Task 4
    ↓
Phase 3: CLI/UI (Parallel after Phase 2)
  [P] Task 8 (format_status)
  [P] Task 9 (add_task_cli) ← depends on Task 2
  [P] Task 10 (list_tasks_display) ← depends on Task 3, Task 8
  [P] Task 11 (update_task_cli) ← depends on Task 5
  [P] Task 12 (delete_task_cli) ← depends on Task 6
  [P] Task 13 (mark_complete_cli) ← depends on Task 7
    ↓
Phase 4: Integration (Sequential)
  Task 14 (Menu & Dispatch) ← depends on Tasks 9-13
  Task 15 (Entry Point) ← depends on Task 14
```

---

## Execution Guidelines

1. **Phase 1**: Complete Task 1 (foundational)
2. **Phase 2**: Complete Tasks 2-7 sequentially (each depends on previous)
3. **Phase 3**: Complete Tasks 8-13 in parallel (no interdependencies, all in cli.py)
4. **Phase 4**: Complete Tasks 14-15 sequentially (integration)
5. **Phase 5**: Run manual testing checklist to validate all features

**Total Effort**: Approximately 4-5 hours for complete implementation

**Key Success Factor**: Follow task sequence strictly. Do NOT skip or reorder tasks without justification.

---

**Status**: Ready for Implementation
**Last Updated**: 2025-12-28
