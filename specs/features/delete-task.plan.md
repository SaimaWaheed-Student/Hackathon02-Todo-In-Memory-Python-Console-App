# Implementation Plan: Delete Task

**Spec Reference**: `/specs/features/delete-task.md`
**Phase**: Phase I – In-Memory Python Console App
**Created**: 2025-12-28
**Status**: Ready for Implementation

## Overview

This plan breaks down the Delete Task feature into 3 sequential tasks covering delete logic, deletion confirmation, and CLI prompts with error handling. After completion, users will be able to remove tasks by ID with explicit confirmation to prevent accidental deletion.

## Task Sequence

### Task 1: Implement delete_task() Function

**Objective**: Create the function to delete a task from storage.

**Scope**:
- `src/todo_console/logic.py` (modify/enhance)

**Requirements** (from spec):
- MUST: Accept task_id
- MUST: Find task by ID (use find_task_by_id)
- MUST: Remove task from storage
- MUST: Return True if successful
- MUST: Raise ValueError if task not found
- SHOULD: Type hints

**Success Criteria**:
- [ ] Function signature: `def delete_task(task_id: int) -> bool:`
- [ ] Calls find_task_by_id(task_id)
- [ ] If not found, raises ValueError("Error: Task [ID] not found")
- [ ] If found, removes task from storage list
- [ ] Returns True on success
- [ ] Docstring and type hints present

**Dependencies**: find_task_by_id (from update-task plan)

**Notes**: Use list.remove() or filter to remove task. Simple operation.

---

### Task 2: Implement delete_task_cli() Function

**Objective**: Create CLI prompts for deleting tasks with confirmation.

**Scope**:
- `src/todo_console/cli.py` (create/enhance)

**Requirements** (from spec):
- MUST: Prompt for task ID
- MUST: Prompt for confirmation: "Are you sure you want to delete task [ID]? (yes/no)"
- MUST: Call delete_task() only if user confirms with "yes" or "y"
- MUST: Display success: "✓ Task [ID] deleted"
- MUST: Display cancellation: "Deletion cancelled"
- MUST: Return to caller

**Success Criteria**:
- [ ] Function signature: `def delete_task_cli() -> bool:`
- [ ] Displays "Enter task ID to delete: "
- [ ] Displays "Are you sure you want to delete task [ID]? (yes/no): "
- [ ] Accepts "yes", "y" (case-insensitive)
- [ ] Accepts "no", "n" (case-insensitive)
- [ ] Calls delete_task() only if user confirms
- [ ] Shows "✓ Task [ID] deleted" on success
- [ ] Shows "Deletion cancelled" if user declines
- [ ] Returns True if deleted, False if cancelled
- [ ] Docstring and type hints present

**Dependencies**: Task 1 (requires delete_task function)

**Notes**: Use input().lower() for case-insensitive confirmation. Simple yes/no logic.

---

### Task 3: Add Input Validation & Error Handling

**Objective**: Add validation for task ID input and error recovery.

**Scope**:
- `src/todo_console/cli.py` (enhance)

**Requirements** (from spec):
- MUST: Validate task_id is integer
- MUST: Handle ValueError from delete_task()
- MUST: Display error messages
- MUST: Show spec error messages exactly

**Success Criteria**:
- [ ] Wrap task_id input in try/except for int()
- [ ] Catch ValueError and display "Error: Invalid task ID"
- [ ] Wrap delete_task() call in try/except
- [ ] Catch ValueError and display error message
- [ ] Test: invalid input ("abc") shows "Error: Invalid task ID"
- [ ] Test: non-existent ID (99) shows "Error: Task 99 not found"
- [ ] Display error without crashing
- [ ] Return to menu on error or success

**Dependencies**: Task 2 (builds on delete_task_cli)

**Notes**: Convert input to int() carefully. Handle invalid IDs gracefully.

---

## Summary

**Total Tasks**: 3
**Recommended Sequence**: Sequential (depends on prior implementation)
**Estimated Complexity**: Low

### Task Dependencies

```
Task 1 (delete_task logic)
  ↓
Task 2 (delete confirmation CLI)
  ↓
Task 3 (Input Validation & Error Handling)
```

### Risks & Mitigations

- **Risk**: Accidental deletion without confirmation
  - **Mitigation**: Require explicit "yes" or "y" confirmation; "no" or "n" cancels

- **Risk**: User enters invalid task ID
  - **Mitigation**: Validate as integer; show "Error: Invalid task ID"

- **Risk**: Deleted task ID is lost forever
  - **Mitigation**: Document that deletion is permanent (no undo/recovery)

### Final Deliverable

A fully functional Delete Task feature where users can:
1. Select "Delete Task" from menu
2. Enter task ID (validated as integer)
3. See confirmation prompt: "Are you sure you want to delete task [ID]? (yes/no):"
4. If "yes"/"y": Task is deleted, show "✓ Task [ID] deleted"
5. If "no"/"n": Task is preserved, show "Deletion cancelled"
6. Return to menu

All validation matches spec exactly. Confirmation prevents accidental deletion. Deleted tasks are permanently removed (no recovery). Error messages are clear and guide user to valid input.
