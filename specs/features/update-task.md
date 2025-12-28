# Feature: Update Task

**Phase**: Phase I – In-Memory Python Console App
**Status**: Approved
**Created**: 2025-12-28
**Last Updated**: 2025-12-28
**Feature Branch**: `3-update-task`

## Objective

Allow users to modify an existing task's title and/or description by specifying the task ID and entering new values.

## User Stories

- As a user, I want to update a task's title so that I can correct mistakes or clarify the task
- As a user, I want to update a task's description so that I can add or change details
- As a user, I want to update either the title or description independently so that I don't have to re-enter both fields
- As a user, I want to see confirmation of the update so that I know it was successful

## Functional Requirements

### FR-001: Task ID Input
- MUST prompt the user to enter a task ID (integer)
- MUST reject invalid task IDs (non-integer input) with error message: "Error: Invalid task ID"
- MUST reject task IDs that don't exist with error message: "Error: Task [ID] not found"
- MUST handle user input validation gracefully

### FR-002: Update Title (Optional)
- SHOULD allow user to update the task title
- SHOULD accept new title input (non-empty, max 200 characters)
- SHOULD allow user to skip title update (e.g., press Enter with no input)
- MUST reject empty titles with error message: "Error: Title cannot be empty"
- MUST reject titles exceeding 200 characters with error message: "Error: Title too long (max 200 characters)"
- MUST preserve original title if user skips update

### FR-003: Update Description (Optional)
- SHOULD allow user to update the task description
- SHOULD accept new description input (max 1000 characters)
- SHOULD allow user to skip description update
- SHOULD allow user to clear description (optional: by entering special command or just accepting empty)
- MUST reject descriptions exceeding 1000 characters with error message: "Error: Description too long (max 1000 characters)"
- MUST preserve original description if user skips update

### FR-004: Update Application
- MUST apply all changes to the task in memory
- MUST NOT update task ID, completion status, or other fields
- MUST update the task immediately in storage
- MUST make updates persistent during the application session

### FR-005: User Feedback
- MUST display confirmation message: "✓ Task [ID] updated"
- MUST show what was changed (e.g., "Title changed" or "Description updated")
- SHOULD return to menu after update

## Acceptance Criteria

### Updating Task Title Only

**Given** a task with ID=1, title="Buy groceries", description="Milk and eggs"
**When** the user selects "Update Task"
**And** enters task ID: 1
**And** enters new title: "Buy groceries and bread"
**And** presses Enter for description (skip)
**Then** the system:
- Updates task title to "Buy groceries and bread"
- Preserves description as "Milk and eggs"
- Displays "✓ Task 1 updated"
- Returns to menu

### Updating Task Description Only

**Given** the same task
**When** the user selects "Update Task"
**And** enters task ID: 1
**And** presses Enter for title (skip)
**And** enters new description: "Milk, eggs, and bread"
**Then** the system:
- Preserves title
- Updates description to "Milk, eggs, and bread"
- Displays "✓ Task 1 updated"
- Returns to menu

### Updating Both Title and Description

**Given** the same task
**When** the user updates both fields
**Then** both are updated correctly and stored

### Task Not Found

**Given** a task ID=99 doesn't exist
**When** the user enters ID: 99
**Then** the system displays "Error: Task 99 not found"
**And** prompts for a valid ID or returns to menu

### Invalid Title on Update

**Given** the user tries to update with empty title
**When** the user confirms
**Then** the system displays "Error: Title cannot be empty"
**And** prompts again without updating

## Examples

### Example 1: Update Title Only

```
Enter task ID: 1
Enter new title (press Enter to skip): Buy groceries and bread
Enter new description (press Enter to skip):
✓ Task 1 updated
```

### Example 2: Update Description Only

```
Enter task ID: 2
Enter new title (press Enter to skip):
Enter new description (press Enter to skip): Chapters 1-5 of official tutorial
✓ Task 2 updated
```

### Example 3: Update Both Fields

```
Enter task ID: 3
Enter new title (press Enter to skip): Learn Python basics
Enter new description (press Enter to skip): Cover data types, loops, functions
✓ Task 3 updated
```

### Example 4: Task Not Found

```
Enter task ID: 99
Error: Task 99 not found
```

### Example 5: Invalid Input

```
Enter task ID: abc
Error: Invalid task ID
Enter task ID: 2
[continues with update prompts]
```

## Edge Cases & Error Handling

- **Non-integer task ID**: Reject with "Error: Invalid task ID"
- **Task ID doesn't exist**: Reject with "Error: Task [ID] not found"
- **Empty new title**: Reject with "Error: Title cannot be empty"
- **Whitespace-only title**: Treat as empty, reject
- **Title exceeds 200 characters**: Reject with length error
- **Description exceeds 1000 characters**: Reject with length error
- **Both fields skipped**: Allow without update (return to menu without changes)
- **Special characters in new values**: Accept and preserve exactly
- **Updating to same values**: Allow (redundant but harmless)

## Success Criteria

- SC-001: Users can update a task's title in under 30 seconds
- SC-002: Users can update a task's description in under 45 seconds
- SC-003: System prevents invalid task IDs with clear error messages
- SC-004: System prevents invalid input (empty title, long values) with clear guidance
- SC-005: Updates are applied immediately and are retrievable via list_tasks
- SC-006: Task ID, completion status, and other fields are never modified
- SC-007: Confirmation messages clearly indicate what was updated

## Assumptions

- Task IDs are integers
- Task lookup is by exact ID match
- Users will input valid integer IDs (with error handling for invalid input)
- Updates don't affect other tasks
- No concurrent updates (single user, synchronous app)
- Skipping both fields is allowed (no changes made, but operation succeeds)

## Scope

**In Scope**:
- Update task title and/or description by ID
- Validate title (non-empty, ≤200 chars) and description (≤1000 chars)
- Reject invalid task IDs
- Confirm successful update
- Return to menu

**Out of Scope**:
- Modify task ID or creation order
- Change task completion status (covered by Mark Complete feature)
- Bulk update multiple tasks
- Undo/redo for updates
- Version history of changes
- Update timestamps or metadata
