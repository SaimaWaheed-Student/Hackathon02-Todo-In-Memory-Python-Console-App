# Feature: Delete Task

**Phase**: Phase I – In-Memory Python Console App
**Status**: Approved
**Created**: 2025-12-28
**Last Updated**: 2025-12-28
**Feature Branch**: `4-delete-task`

## Objective

Allow users to permanently remove a task from the task list by specifying its ID with confirmation to prevent accidental deletion.

## User Stories

- As a user, I want to delete a task when I no longer need to track it so that my task list stays clean
- As a user, I want to confirm deletion so that I don't accidentally delete tasks
- As a user, I want a clear confirmation message so that I know the task was deleted

## Functional Requirements

### FR-001: Task ID Input
- MUST prompt the user to enter the task ID to delete (integer)
- MUST reject invalid task IDs (non-integer input) with error message: "Error: Invalid task ID"
- MUST reject task IDs that don't exist with error message: "Error: Task [ID] not found"
- MUST handle input validation gracefully

### FR-002: Deletion Confirmation
- MUST prompt user to confirm deletion before removing task
- MUST display confirmation prompt: "Are you sure you want to delete task [ID]? (yes/no)"
- MUST accept "yes", "y" (case-insensitive) as confirmation
- MUST require explicit confirmation (not just Enter key)
- MUST cancel deletion if user declines confirmation

### FR-003: Task Removal
- MUST remove the task from storage immediately upon confirmation
- MUST not remove task if user declines confirmation
- MUST prevent access to deleted task via list_tasks or other functions
- MUST handle removal from in-memory storage correctly

### FR-004: User Feedback
- MUST display success message on deletion: "✓ Task [ID] deleted"
- MUST display cancellation message if user declines: "Deletion cancelled"
- SHOULD return to menu after deletion or cancellation

## Acceptance Criteria

### Deleting a Task (Confirmed)

**Given** a task with ID=1 exists
**When** the user selects "Delete Task"
**And** enters task ID: 1
**And** confirms deletion with "yes"
**Then** the system:
- Removes the task from storage
- Displays "✓ Task 1 deleted"
- Returns to menu
- Task is no longer visible in list_tasks

### Canceling Deletion

**Given** a task with ID=2 exists
**When** the user selects "Delete Task"
**And** enters task ID: 2
**And** declines confirmation with "no"
**Then** the system:
- Does NOT remove the task
- Displays "Deletion cancelled"
- Returns to menu
- Task is still visible in list_tasks

### Task Not Found

**Given** a task ID=99 doesn't exist
**When** the user enters ID: 99
**Then** the system displays "Error: Task 99 not found"

### Invalid Task ID

**Given** the user enters non-integer input
**When** the user enters ID: "abc"
**Then** the system displays "Error: Invalid task ID"

## Examples

### Example 1: Successful Deletion

```
Enter task ID to delete: 1
Are you sure you want to delete task 1? (yes/no): yes
✓ Task 1 deleted
```

### Example 2: Cancelled Deletion

```
Enter task ID to delete: 2
Are you sure you want to delete task 2? (yes/no): no
Deletion cancelled
```

### Example 3: Task Not Found

```
Enter task ID to delete: 99
Error: Task 99 not found
```

### Example 4: Invalid Input

```
Enter task ID to delete: abc
Error: Invalid task ID
Enter task ID to delete: 1
Are you sure you want to delete task 1? (yes/no): y
✓ Task 1 deleted
```

## Edge Cases & Error Handling

- **Non-integer task ID**: Reject with "Error: Invalid task ID"
- **Task ID doesn't exist**: Reject with "Error: Task [ID] not found"
- **User enters "n" or "no"** (case-insensitive): Cancel deletion, don't delete task
- **User enters "y" or "yes"** (case-insensitive): Confirm deletion, remove task
- **User enters anything else**: Treat as invalid confirmation, prompt again or return to menu
- **Attempting to delete already-deleted task**: Show "Error: Task [ID] not found" (task is gone)
- **Deleting task doesn't affect other task IDs**: Remaining tasks keep their original IDs

## Success Criteria

- SC-001: Users can delete a task in under 30 seconds (including confirmation)
- SC-002: System prevents accidental deletion with explicit confirmation
- SC-003: Task is completely removed from storage and no longer accessible
- SC-004: Invalid task IDs are rejected with clear error messages
- SC-005: User can easily cancel deletion without losing the task
- SC-006: Deleted task cannot be recovered in the same session (no undo)
- SC-007: Deletion of one task doesn't affect other tasks or their IDs

## Assumptions

- Task IDs are integers
- Deleted tasks are permanently removed (no recovery)
- Confirmation prompt is case-insensitive
- Users accept "yes"/"y" or "no"/"n" responses
- No soft delete or archiving (hard delete from storage)
- Single user; no permission checks needed

## Scope

**In Scope**:
- Delete task by ID
- Require confirmation before deletion
- Remove from in-memory storage
- Display success or cancellation message
- Return to menu

**Out of Scope**:
- Recover deleted tasks (undo)
- Archive or soft delete
- Bulk delete multiple tasks
- Delete all tasks at once
- Schedule deletion
- Log deletion history
