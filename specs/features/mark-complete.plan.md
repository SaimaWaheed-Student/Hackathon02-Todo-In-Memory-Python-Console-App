# Implementation Plan: Mark Complete

**Spec Reference**: `/specs/features/mark-complete.md`
**Phase**: Phase I – In-Memory Python Console App
**Created**: 2025-12-28
**Status**: Ready for Implementation

## Overview

This plan breaks down the Mark Complete feature into 3 sequential tasks covering toggle logic, CLI prompts, and input validation. After completion, users will be able to quickly toggle a task's completion status between incomplete ([  ]) and complete ([✓]).

## Task Sequence

### Task 1: Implement toggle_task_complete() Function

**Objective**: Create the function to toggle a task's completion status.

**Scope**:
- `src/todo_console/logic.py` (modify/enhance)

**Requirements** (from spec):
- MUST: Accept task_id
- MUST: Find task by ID (use find_task_by_id)
- MUST: Toggle completed status (False → True, True → False)
- MUST: Update task in storage immediately
- MUST: Raise ValueError if task not found
- MUST: Return updated Task
- SHOULD: Type hints

**Success Criteria**:
- [ ] Function signature: `def toggle_task_complete(task_id: int) -> Task:`
- [ ] Calls find_task_by_id(task_id)
- [ ] If not found, raises ValueError("Error: Task [ID] not found")
- [ ] If found, toggles: task.completed = not task.completed
- [ ] Updates task in place in storage
- [ ] Returns updated Task
- [ ] Docstring and type hints present

**Dependencies**: find_task_by_id (from update-task plan)

**Notes**: Simple boolean toggle. Immediate in-place update.

---

### Task 2: Implement mark_complete_cli() Function

**Objective**: Create CLI prompts for toggling task completion status.

**Scope**:
- `src/todo_console/cli.py` (create/enhance)

**Requirements** (from spec):
- MUST: Prompt for task ID
- MUST: Call toggle_task_complete() with user input
- MUST: Display new status message: "✓ Task [ID] marked as [complete/incomplete]"
- MUST: Return to caller
- SHOULD: No confirmation needed (direct toggle)

**Success Criteria**:
- [ ] Function signature: `def mark_complete_cli() -> Optional[Task]:`
- [ ] Displays "Enter task ID: "
- [ ] Calls toggle_task_complete(task_id)
- [ ] If toggled to complete: displays "✓ Task [ID] marked as complete"
- [ ] If toggled to incomplete: displays "✓ Task [ID] marked as incomplete"
- [ ] Returns updated Task
- [ ] Docstring and type hints present

**Dependencies**: Task 1 (requires toggle_task_complete function)

**Notes**: No confirmation needed per spec. Immediate toggle on input.

---

### Task 3: Add Input Validation & Error Handling

**Objective**: Add validation for task ID input and error recovery.

**Scope**:
- `src/todo_console/cli.py` (enhance)

**Requirements** (from spec):
- MUST: Validate task_id is integer
- MUST: Handle ValueError from toggle_task_complete()
- MUST: Display error messages
- MUST: Allow retry on error

**Success Criteria**:
- [ ] Wrap task_id input in try/except for int()
- [ ] Catch ValueError and display "Error: Invalid task ID"
- [ ] Wrap toggle_task_complete() call in try/except
- [ ] Catch ValueError and display error message
- [ ] Test: invalid input ("abc") shows "Error: Invalid task ID"
- [ ] Test: non-existent ID (99) shows "Error: Task 99 not found"
- [ ] Return updated Task on success
- [ ] Return to caller

**Dependencies**: Task 2 (builds on mark_complete_cli)

**Notes**: Convert input to int() carefully. Display error and continue.

---

## Summary

**Total Tasks**: 3
**Recommended Sequence**: Sequential (depends on prior implementation)
**Estimated Complexity**: Low

### Task Dependencies

```
Task 1 (toggle logic)
  ↓
Task 2 (CLI prompts)
  ↓
Task 3 (Input Validation & Error Handling)
```

### Risks & Mitigations

- **Risk**: User misunderstands toggle behavior
  - **Mitigation**: Display new status clearly in confirmation message

- **Risk**: Invalid task ID entry
  - **Mitigation**: Validate as integer; show "Error: Invalid task ID"

- **Risk**: No confirmation needed (immediate toggle)
  - **Mitigation**: Per spec; toggle is intentionally fast and immediate

### Final Deliverable

A fully functional Mark Complete feature where users can:
1. Select "Mark Complete" from menu
2. Enter task ID (validated as integer)
3. Task status immediately toggles:
   - Incomplete ([  ]) → Complete ([✓])
   - Complete ([✓]) → Incomplete ([  ])
4. See confirmation showing new status: "✓ Task [ID] marked as [complete/incomplete]"
5. Return to menu

All validation matches spec exactly. Toggle is immediate (no confirmation needed). Status changes are immediately visible in list_tasks. Error messages guide user to valid task IDs. Multiple toggles work correctly (each toggle reverses the status).
