# Implementation Plan: Add Task

**Spec Reference**: `/specs/features/add-task.md`
**Phase**: Phase I – In-Memory Python Console App
**Created**: 2025-12-28
**Status**: Ready for Implementation

## Overview

This plan breaks down the Add Task feature into 5 sequential tasks covering data model definition, validation logic, CLI prompts, menu integration, and comprehensive error handling. After completion, users will be able to create new tasks with required titles and optional descriptions, with automatic ID assignment and in-memory storage.

## Task Sequence

### Task 1: Define Task Model and Global Storage

**Objective**: Create the Task data class and initialize in-memory task storage system.

**Scope**:
- `src/todo_console/models.py` (create)
- `src/todo_console/__init__.py` (modify to export Task)

**Requirements** (from spec):
- MUST: Task class with attributes: id, title, description, completed
- MUST: Support auto-incrementing ID counter starting at 1
- MUST: Initialize task status as incomplete (completed=False)
- SHOULD: Use type hints for all attributes
- SHOULD: Include docstring for Task class and __init__

**Success Criteria**:
- [ ] Task class defined with id, title, description, completed attributes
- [ ] Type hints present on all attributes (int, str, bool)
- [ ] Task instances can be created: Task(1, "Buy milk")
- [ ] Task instances can be created with description: Task(1, "Buy milk", "2% milk")
- [ ] Completed defaults to False
- [ ] Docstring present on Task class and __init__ method
- [ ] Global storage initialized: empty list or dict to store tasks
- [ ] ID counter initialized at 1

**Dependencies**: None (foundational)

**Notes**: Use simple list to store tasks (append for add, iterate for find). Store ID counter at module level.

---

### Task 2: Implement add_task() Business Logic Function

**Objective**: Create the function to add tasks with validation per spec.

**Scope**:
- `src/todo_console/logic.py` (create)

**Requirements** (from spec):
- MUST: Accept title (required), description (optional, default "")
- MUST: Validate title (non-empty, ≤200 chars)
- MUST: Validate description (if provided, ≤1000 chars)
- MUST: Strip whitespace from both
- MUST: Reject empty/whitespace-only titles
- MUST: Assign auto-incrementing ID
- MUST: Create Task instance and append to storage
- MUST: Return created Task
- MUST: Raise ValueError with spec error messages

**Success Criteria**:
- [ ] Function signature: `def add_task(title: str, description: str = "") -> Task:`
- [ ] Accepts title and optional description
- [ ] Validates title non-empty: raises ValueError("Error: Title cannot be empty")
- [ ] Validates title length: raises ValueError("Error: Title too long (max 200 characters)")
- [ ] Validates description length: raises ValueError("Error: Description too long (max 1000 characters)")
- [ ] Strips whitespace: title.strip(), description.strip()
- [ ] Assigns auto-incrementing ID
- [ ] Creates and stores Task in global list
- [ ] Returns created Task with correct ID, title, description
- [ ] Docstring present with Args and Returns
- [ ] Type hints on all parameters and return

**Dependencies**: Task 1 (requires models.py and global storage)

**Notes**: Use module-level counter to track next ID. Increment before each new task.

---

### Task 3: Implement CLI Prompts for Add Task

**Objective**: Create user-friendly prompts for adding tasks via console input.

**Scope**:
- `src/todo_console/cli.py` (create)

**Requirements** (from spec):
- MUST: Display "Enter task title: " prompt
- MUST: Display "Enter description (optional, press Enter to skip): " prompt
- MUST: Accept user input from console
- MUST: Call add_task() with user input
- MUST: Display success message: "✓ Task added (ID: [ID])"
- SHOULD: Handle Enter key gracefully (empty description)
- SHOULD: Return to caller (menu loop)

**Success Criteria**:
- [ ] Function signature: `def add_task_cli() -> Optional[Task]:`
- [ ] Displays "Enter task title: " prompt
- [ ] Accepts user input for title
- [ ] Displays "Enter description (optional, press Enter to skip): " prompt
- [ ] Accepts user input for description
- [ ] Pressing Enter on description (empty string) works
- [ ] Calls add_task(title, description)
- [ ] Returns Task on success
- [ ] Displays "✓ Task added (ID: 1)" with correct ID
- [ ] Function returns to caller (no infinite loop)
- [ ] Docstring and type hints present

**Dependencies**: Task 2 (requires add_task function)

**Notes**: Use input() for prompts. No try/catch here; error handling in next task.

---

### Task 4: Comprehensive Input Validation & Error Handling

**Objective**: Add robust validation and error recovery for all user inputs.

**Scope**:
- `src/todo_console/cli.py` (enhance)

**Requirements** (from spec):
- MUST: Catch ValueError from add_task()
- MUST: Display error message from exception
- MUST: Prompt user to retry on error
- MUST: Allow multiple retry attempts without exiting
- MUST: Display spec error messages exactly as defined
- SHOULD: Return Task on success or None on cancel

**Success Criteria**:
- [ ] Wrap add_task() call in try/except block
- [ ] Catch ValueError exceptions
- [ ] Display error message: print(f"Error: {e}")
- [ ] Prompt again: "Enter task title: " (retry)
- [ ] User can retry multiple times
- [ ] Empty title shows: "Error: Title cannot be empty"
- [ ] Long title shows: "Error: Title too long (max 200 characters)"
- [ ] Long description shows: "Error: Description too long (max 1000 characters)"
- [ ] On success: display "✓ Task added (ID: X)"
- [ ] Return Task object on success

**Dependencies**: Task 3 (builds on add_task_cli)

**Notes**: Loop until valid input or user cancels. Keep prompting after errors.

---

### Task 5: Integrate into Main Menu

**Objective**: Wire add_task_cli() into the main menu loop.

**Scope**:
- `src/todo_console/main.py` (create/enhance)

**Requirements** (from spec):
- MUST: Display menu with "Add Task" option
- MUST: Call add_task_cli() when selected
- MUST: Return to menu after adding task
- SHOULD: Menu loop continues until user selects Exit

**Success Criteria**:
- [ ] Main menu displays option: "1. Add Task"
- [ ] Selecting "1" calls add_task_cli()
- [ ] After add_task() completes, returns to menu
- [ ] Menu prompt appears again
- [ ] Can add multiple tasks sequentially
- [ ] Menu loop continues until exit

**Dependencies**: Task 4 (requires complete add_task_cli with error handling)

**Notes**: Simple while True loop with if/elif for menu options.

---

## Summary

**Total Tasks**: 5
**Recommended Sequence**: Sequential (each task builds on the previous)
**Estimated Complexity**: Low to Medium

### Task Dependencies

```
Task 1 (Models & Storage)
  ↓
Task 2 (add_task logic)
  ↓
Task 3 (CLI prompts)
  ↓
Task 4 (Validation & Error Handling)
  ↓
Task 5 (Menu Integration)
```

### Risks & Mitigations

- **Risk**: ID counter gets out of sync if tasks are deleted later
  - **Mitigation**: Design ID counter carefully; document that deleted tasks don't reuse IDs

- **Risk**: Input validation complexity
  - **Mitigation**: Define validation rules clearly in Task 2; test exhaustively in Task 4

- **Risk**: Menu loop infinite loops or crashes
  - **Mitigation**: Implement exception handling; ensure add_task_cli() returns to caller

### Final Deliverable

A fully functional Add Task feature where users can:
1. Select "Add Task" from main menu
2. Enter task title (validated as non-empty, ≤200 characters)
3. Optionally enter description (≤1000 characters)
4. Receive confirmation with assigned task ID (auto-incrementing: 1, 2, 3, ...)
5. Return to main menu to add more tasks or perform other actions

All data is stored in memory; no persistence between application runs. Code includes type hints, docstrings, comprehensive error handling, and user-friendly messages matching spec examples.
