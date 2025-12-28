# Implementation Plan: List Tasks

**Spec Reference**: `/specs/features/list-tasks.md`
**Phase**: Phase I – In-Memory Python Console App
**Created**: 2025-12-28
**Status**: Ready for Implementation

## Overview

This plan breaks down the List Tasks feature into 3 sequential tasks covering display logic, CLI formatting, and menu integration. After completion, users will be able to view all tasks in a formatted, readable list with clear status indicators, task IDs, titles, and descriptions.

## Task Sequence

### Task 1: Implement list_tasks() Function

**Objective**: Create the function to retrieve all tasks from storage.

**Scope**:
- `src/todo_console/logic.py` (modify/enhance)

**Requirements** (from spec):
- MUST: Return all tasks from global storage
- MUST: Return in creation order (by ID ascending)
- MUST: Handle empty task list gracefully
- SHOULD: Return as list of Task objects
- SHOULD: Type hints with List[Task] return type

**Success Criteria**:
- [ ] Function signature: `def list_tasks() -> List[Task]:`
- [ ] Returns list of all Task objects in storage
- [ ] Returns empty list [] if no tasks exist
- [ ] Tasks returned in ID order (1, 2, 3, ...)
- [ ] Docstring present
- [ ] Type hints: List[Task] return type

**Dependencies**: Task 1 from add-task plan (requires models.py and storage)

**Notes**: Simple iteration over storage list. Order matters for display.

---

### Task 2: Implement Status Formatter

**Objective**: Create helper function to format task status for display.

**Scope**:
- `src/todo_console/cli.py` (create/enhance)

**Requirements** (from spec):
- MUST: Format completed=False as "[  ]" (two spaces)
- MUST: Format completed=True as "[✓]" (checkmark)
- MUST: Return exact string per spec
- SHOULD: Use simple boolean parameter

**Success Criteria**:
- [ ] Function signature: `def format_status(completed: bool) -> str:`
- [ ] Returns "[  ]" when completed=False
- [ ] Returns "[✓]" when completed=True
- [ ] Docstring present
- [ ] Type hints: bool parameter, str return

**Dependencies**: Task 1 (requires list_tasks)

**Notes**: Small utility function; reusable by other features.

---

### Task 3: Implement list_tasks_display() CLI Function

**Objective**: Create CLI function to display all tasks in formatted list.

**Scope**:
- `src/todo_console/cli.py` (create/enhance)

**Requirements** (from spec):
- MUST: Call list_tasks() to get tasks
- MUST: Check if list is empty; if so, display: "No tasks. Add one to get started!"
- MUST: If not empty, display separator: "--- Tasks ---"
- MUST: Display each task: "[status] ID: [id] | [title]"
- MUST: Display description on next line indented (if present)
- MUST: Display blank line after task list
- SHOULD: Format readable and well-spaced
- SHOULD: Return to caller (no input/loop)

**Success Criteria**:
- [ ] Function signature: `def list_tasks_display() -> None:`
- [ ] Calls list_tasks() to get tasks
- [ ] Checks if empty: if not tasks:
- [ ] Empty case: displays "No tasks. Add one to get started!"
- [ ] Non-empty case: displays "--- Tasks ---"
- [ ] Each task displays: "[status] ID: [id] | [title]"
- [ ] Description indented on next line: "    [description]"
- [ ] Blank line printed after list
- [ ] Status formatted using format_status() helper
- [ ] Docstring present
- [ ] Return type: None (no return value)

**Dependencies**: Task 1 (list_tasks) and Task 2 (format_status)

**Notes**: Use print() for output. Format matches spec examples exactly.

---

## Summary

**Total Tasks**: 3
**Recommended Sequence**: Sequential (builds on add-task feature)
**Estimated Complexity**: Low

### Task Dependencies

```
Task 1 (list_tasks logic)
  ↓
Task 2 (format_status helper)
  ↓
Task 3 (CLI display)
```

### Risks & Mitigations

- **Risk**: Long task titles or descriptions wrap incorrectly
  - **Mitigation**: Accept word wrapping; rely on terminal width

- **Risk**: Empty task list display confusion
  - **Mitigation**: Show clear message "No tasks. Add one to get started!"

- **Risk**: Status indicator formatting
  - **Mitigation**: Test exact string match: "[  ]" and "[✓]"

### Final Deliverable

A fully functional List Tasks feature where users can:
1. Select "List Tasks" from menu
2. If no tasks: see "No tasks. Add one to get started!"
3. If tasks exist: see formatted list with:
   - Separator line ("--- Tasks ---")
   - Each task with: status, ID, title, description (if present)
   - Blank line before returning to menu
4. Return to menu automatically

All tasks displayed in creation order (ID ascending). Output is clean and readable. Status indicators correctly show [  ] for incomplete and [✓] for complete.
