# Feature: List Tasks

**Phase**: Phase I – In-Memory Python Console App
**Status**: Approved
**Created**: 2025-12-28
**Last Updated**: 2025-12-28
**Feature Branch**: `2-list-tasks`

## Objective

Display all tasks in a formatted, user-friendly list showing task ID, completion status, title, and optional description.

## User Stories

- As a user, I want to see all my tasks in one place so that I can review what I need to do
- As a user, I want to see the completion status ([  ] or [✓]) so that I know which tasks are done
- As a user, I want to see task IDs so that I can reference them in other commands
- As a user, I want descriptions to be visible so that I can understand task details

## Functional Requirements

### FR-001: Task Display Format
- MUST display each task with: ID, status, title, and description (if present)
- MUST use [  ] (empty brackets) for incomplete tasks
- MUST use [✓] (bracket with checkmark) for completed tasks
- MUST display task ID as a number (not padded)
- MUST display title and description on the same line or separate lines (see examples)

### FR-002: Status Indicator
- MUST show [  ] for tasks with completed=false
- MUST show [✓] for tasks with completed=true
- MUST display status at the beginning of each task line
- Status indicator MUST be exactly "[  ]" or "[✓]" (2 brackets + 1 or 0 characters)

### FR-003: Empty State
- MUST check if task list is empty
- IF empty, MUST display message: "No tasks. Add one to get started!"
- IF empty, MUST NOT display a header or table
- MUST return to menu after displaying empty message

### FR-004: Task Listing Order
- MUST display tasks in the order they were created (by ID ascending)
- MUST display all tasks currently in storage
- SHOULD display one task per primary line (with optional description below)

### FR-005: User Feedback
- SHOULD display a separator (e.g., "--- Tasks ---") before the task list
- SHOULD display a blank line after the task list before returning to menu
- MUST ensure output is readable and well-formatted

## Acceptance Criteria

### Listing Tasks (Multiple Tasks)

**Given** the user has created multiple tasks
**When** the user selects "List Tasks" from menu
**Then** the system displays:
- Separator line ("--- Tasks ---")
- Each task with ID, status, title, and description
- Blank line before returning to menu
- Menu prompt appears again

### Listing Tasks (Empty List)

**Given** no tasks have been created yet
**When** the user selects "List Tasks"
**Then** the system displays: "No tasks. Add one to get started!"
**And** returns to menu without showing any task list

### Status Display (Incomplete Task)

**Given** a task is incomplete (status = false)
**When** the task is displayed
**Then** it shows [  ] (two spaces between brackets)

### Status Display (Completed Task)

**Given** a task is completed (status = true)
**When** the task is displayed
**Then** it shows [✓] (checkmark in brackets)

## Examples

### Example 1: List with Multiple Tasks (Some Complete, Some Incomplete)

```
--- Tasks ---
[ ] ID: 1 | Buy groceries
[✓] ID: 2 | Complete project report
    Add budget and timeline sections
[ ] ID: 3 | Study Python
    Chapter 1-5 of official tutorial

```

**Expected**:
- Task 1: incomplete, no description
- Task 2: complete, with description indented
- Task 3: incomplete, with description indented

### Example 2: List with Single Task

```
--- Tasks ---
[ ] ID: 1 | Buy milk

```

### Example 3: Empty List

```
No tasks. Add one to get started!
```

### Example 4: List After Marking Task Complete

```
--- Tasks ---
[✓] ID: 1 | Buy groceries
[ ] ID: 2 | Clean house

```

## Edge Cases & Error Handling

- **Empty task list**: Display "No tasks. Add one to get started!" (no headers, no table)
- **Very long title (200 chars)**: Display in full without truncation
- **Very long description (1000 chars)**: Display in full, may wrap to multiple lines
- **Special characters in title/description**: Display exactly as stored (preserve all special characters)
- **Single task**: Format same as multiple tasks (include separator)
- **No active menu prompt after list**: Ensure menu is displayed before user can select next action
- **Task deleted between actions**: Show current state (task will be gone from list)

## Success Criteria

- SC-001: Users can see all tasks within 2 seconds of selecting "List"
- SC-002: Format is clear and easy to read (status, ID, title on same line; description indented)
- SC-003: Empty list message is helpful and guides user to create first task
- SC-004: Status indicators are consistent and correct for all tasks
- SC-005: All task data is visible (ID, status, title, description)
- SC-006: Output includes clear separation (header, footer blank lines)
- SC-007: Tasks are displayed in creation order (by ID ascending)

## Assumptions

- All tasks are stored in a list or dict accessible by list_tasks() function
- Task IDs are integers stored in Task.id
- Completion status is a boolean (True = complete, False = incomplete)
- Descriptions may be empty strings (display nothing if empty)
- No pagination needed for Phase I (assume <100 tasks)
- Terminal width supports 100+ character lines

## Scope

**In Scope**:
- Display all tasks with ID, status, title, description
- Show [  ] for incomplete, [✓] for complete
- Handle empty task list gracefully
- Format output readably
- Return to menu

**Out of Scope**:
- Pagination or scrolling (assume small task lists)
- Search or filtering by status/title
- Sorting by different criteria
- Export to file or print formatting
- Task count or statistics
- Column alignment or justified text
