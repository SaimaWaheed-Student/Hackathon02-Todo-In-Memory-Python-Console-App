# Implementation Plan: Update Task

**Spec Reference**: `/specs/features/update-task.md`
**Phase**: Phase I – In-Memory Python Console App
**Created**: 2025-12-28
**Status**: Ready for Implementation

## Overview

This plan breaks down the Update Task feature into 4 sequential tasks covering task lookup, update logic, CLI prompts, and validation/error handling. After completion, users will be able to modify task titles and descriptions by ID with proper validation and error recovery.

## Task Sequence

### Task 1: Implement find_task_by_id() Function

**Objective**: Create helper function to find and retrieve a task by its ID.

**Scope**:
- `src/todo_console/logic.py` (modify/enhance)

**Requirements** (from spec):
- MUST: Search storage for task with matching ID
- MUST: Return Task if found
- MUST: Return None if not found
- SHOULD: Type hints with Optional[Task]

**Success Criteria**:
- [ ] Function signature: `def find_task_by_id(task_id: int) -> Optional[Task]:`
- [ ] Iterates through tasks in storage
- [ ] Compares task.id == task_id
- [ ] Returns Task object if found
- [ ] Returns None if not found
- [ ] Docstring present
- [ ] Type hints: int parameter, Optional[Task] return

**Dependencies**: Task 1 from add-task plan (requires models.py)

**Notes**: Simple linear search. No exception throwing here; error handling in CLI.

---

### Task 2: Implement update_task() Function

**Objective**: Create the function to update task title and/or description.

**Scope**:
- `src/todo_console/logic.py` (modify/enhance)

**Requirements** (from spec):
- MUST: Accept task_id, optional new title, optional new description
- MUST: Validate new title if provided (non-empty, ≤200 chars)
- MUST: Validate new description if provided (≤1000 chars)
- MUST: Update task in storage if validation passes
- MUST: Preserve unchanged fields
- MUST: Raise ValueError with spec error messages
- MUST: Return updated Task

**Success Criteria**:
- [ ] Function signature: `def update_task(task_id: int, title: str = None, description: str = None) -> Task:`
- [ ] Accepts task_id, title, description (all optional params except ID)
- [ ] Validates new title if provided: non-empty, ≤200 chars
- [ ] Validates new description if provided: ≤1000 chars
- [ ] Raises ValueError("Error: Title cannot be empty") if empty title
- [ ] Raises ValueError("Error: Title too long...") if title exceeds 200
- [ ] Raises ValueError("Error: Description too long...") if description exceeds 1000
- [ ] Updates task in-place in storage
- [ ] Preserves fields not being updated
- [ ] Returns updated Task
- [ ] Docstring and type hints present

**Dependencies**: Task 1 (find_task_by_id) and add-task Task 1 (models)

**Notes**: Use find_task_by_id to locate task. Modify Task attributes in place.

---

### Task 3: Implement update_task_cli() Function

**Objective**: Create CLI prompts for updating task title and/or description.

**Scope**:
- `src/todo_console/cli.py` (create/enhance)

**Requirements** (from spec):
- MUST: Prompt for task ID
- MUST: Prompt for new title (allow skip)
- MUST: Prompt for new description (allow skip)
- MUST: Call update_task() with user input
- MUST: Display success message: "✓ Task [ID] updated"
- MUST: Return to caller on success or error

**Success Criteria**:
- [ ] Function signature: `def update_task_cli() -> Optional[Task]:`
- [ ] Displays "Enter task ID: " and accepts input
- [ ] Displays "Enter new title (press Enter to skip): "
- [ ] Displays "Enter new description (press Enter to skip): "
- [ ] Pressing Enter for either field skips that field
- [ ] Calls update_task() with user input
- [ ] Returns Task on success
- [ ] Displays "✓ Task [ID] updated"
- [ ] Docstring and type hints present

**Dependencies**: Task 2 (requires update_task function)

**Notes**: Use input() for prompts. Error handling in next task.

---

### Task 4: Add Input Validation & Error Handling

**Objective**: Add robust validation for task ID input and error recovery.

**Scope**:
- `src/todo_console/cli.py` (enhance)

**Requirements** (from spec):
- MUST: Validate task_id is integer
- MUST: Handle ValueError from update_task()
- MUST: Display error messages
- MUST: Prompt for retry on error
- MUST: Show spec error messages exactly

**Success Criteria**:
- [ ] Wrap task_id input in try/except for int()
- [ ] Catch ValueError and display: "Error: Invalid task ID"
- [ ] Wrap update_task() call in try/except
- [ ] Catch ValueError and display error message
- [ ] Test: invalid ID (99) shows "Error: Task 99 not found"
- [ ] Test: invalid input ("abc") shows "Error: Invalid task ID"
- [ ] Test: empty title shows "Error: Title cannot be empty"
- [ ] Test: long title shows "Error: Title too long..."
- [ ] Allow multiple retry attempts
- [ ] Return Task on success

**Dependencies**: Task 3 (builds on update_task_cli)

**Notes**: Convert input to int() carefully. Validate before passing to update_task().

---

## Summary

**Total Tasks**: 4
**Recommended Sequence**: Sequential (depends on prior add-task implementation)
**Estimated Complexity**: Low to Medium

### Task Dependencies

```
Task 1 (find_task_by_id)
  ↓
Task 2 (update_task logic)
  ↓
Task 3 (CLI prompts)
  ↓
Task 4 (Validation & Error Handling)
```

### Risks & Mitigations

- **Risk**: ID validation complexity
  - **Mitigation**: Use int() conversion with try/except; test with invalid IDs

- **Risk**: Field-level validation (title vs description)
  - **Mitigation**: Validate each field independently before updating

- **Risk**: Partial updates (skip both fields)
  - **Mitigation**: Allow; operation succeeds but no changes made

### Final Deliverable

A fully functional Update Task feature where users can:
1. Select "Update Task" from menu
2. Enter task ID (validated as integer, must exist)
3. Enter new title (optional, validated if provided)
4. Enter new description (optional, validated if provided)
5. Receive confirmation: "✓ Task [ID] updated"
6. Return to menu

All validation matches spec exactly. Error messages guide user to correct input. Fields can be updated independently or both together. Unchanged fields are preserved. Task ID, completion status, and other properties never modified.
