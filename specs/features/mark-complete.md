# Feature: Mark Complete

**Phase**: Phase I – In-Memory Python Console App
**Status**: Approved
**Created**: 2025-12-28
**Last Updated**: 2025-12-28
**Feature Branch**: `5-mark-complete`

## Objective

Allow users to toggle a task's completion status, marking incomplete tasks as complete ([✓]) or reverting completed tasks back to incomplete ([ ]).

## User Stories

- As a user, I want to mark a task as complete so that I can track what I've finished
- As a user, I want to unmark a completed task so that I can track work that still needs to be done
- As a user, I want to toggle completion status quickly so that I don't have to use separate complete/incomplete commands
- As a user, I want to see confirmation of the status change so that I know it was successful

## Functional Requirements

### FR-001: Task ID Input
- MUST prompt the user to enter the task ID (integer)
- MUST reject invalid task IDs (non-integer input) with error message: "Error: Invalid task ID"
- MUST reject task IDs that don't exist with error message: "Error: Task [ID] not found"
- MUST handle input validation gracefully

### FR-002: Toggle Completion Status
- MUST toggle the task's completion status
  - If incomplete ([  ]): change to complete ([✓])
  - If complete ([✓]): change to incomplete ([  ])
- MUST NOT require user confirmation (immediate toggle)
- MUST apply change to task in memory immediately
- MUST NOT modify any other task properties (title, description, ID)

### FR-003: Status Representation
- MUST represent incomplete status as: completed = false or equivalent
- MUST represent complete status as: completed = true or equivalent
- MUST display [  ] (two spaces in brackets) for incomplete
- MUST display [✓] (checkmark in brackets) for complete

### FR-004: User Feedback
- MUST display confirmation message showing new status
- Message format: "✓ Task [ID] marked as [complete/incomplete]"
- Example: "✓ Task 1 marked as complete" or "✓ Task 1 marked as incomplete"
- SHOULD return to menu after toggling status

## Acceptance Criteria

### Marking Incomplete Task as Complete

**Given** a task with ID=1 is incomplete ([  ])
**When** the user selects "Mark Complete"
**And** enters task ID: 1
**Then** the system:
- Toggles status from incomplete to complete
- Displays "✓ Task 1 marked as complete"
- Task now shows as [✓] in list_tasks
- Returns to menu

### Marking Complete Task as Incomplete

**Given** a task with ID=2 is already complete ([✓])
**When** the user selects "Mark Complete"
**And** enters task ID: 2
**Then** the system:
- Toggles status from complete to incomplete
- Displays "✓ Task 2 marked as incomplete"
- Task now shows as [  ] in list_tasks
- Returns to menu

### Task Not Found

**Given** a task ID=99 doesn't exist
**When** the user enters ID: 99
**Then** the system displays "Error: Task 99 not found"

### Invalid Task ID

**Given** the user enters non-integer input
**When** the user enters ID: "abc"
**Then** the system displays "Error: Invalid task ID"

## Examples

### Example 1: Mark Incomplete Task as Complete

```
Enter task ID: 1
✓ Task 1 marked as complete
```

**Before**: Task 1 shows as [ ] Buy groceries
**After**: Task 1 shows as [✓] Buy groceries

### Example 2: Mark Complete Task as Incomplete

```
Enter task ID: 2
✓ Task 2 marked as incomplete
```

**Before**: Task 2 shows as [✓] Complete project report
**After**: Task 2 shows as [ ] Complete project report

### Example 3: Task Not Found

```
Enter task ID: 99
Error: Task 99 not found
```

### Example 4: Invalid Input

```
Enter task ID: abc
Error: Invalid task ID
Enter task ID: 1
✓ Task 1 marked as complete
```

## Edge Cases & Error Handling

- **Non-integer task ID**: Reject with "Error: Invalid task ID"
- **Task ID doesn't exist**: Reject with "Error: Task [ID] not found"
- **Toggle already complete task**: Change to incomplete (don't prevent)
- **Toggle already incomplete task**: Change to complete (don't prevent)
- **Multiple toggles**: Each toggle reverses the status correctly
- **Other tasks unaffected**: Toggling one task doesn't affect others

## Success Criteria

- SC-001: Users can toggle a task's status in under 15 seconds
- SC-002: Status toggle is immediate with no confirmation required
- SC-003: Completion status is correctly reflected in list_tasks display
- SC-004: Invalid task IDs are rejected with clear error messages
- SC-005: Multiple toggles work correctly (status flips each time)
- SC-006: Other task properties (title, description, ID) are never modified
- SC-007: Status change is visible immediately in subsequent list_tasks calls

## Assumptions

- Task IDs are integers
- Completion status is a boolean attribute
- Toggle is bidirectional (complete ↔ incomplete)
- No confirmation needed (direct toggle)
- Display uses [  ] for incomplete and [✓] for complete
- Single user; no concurrent status changes

## Scope

**In Scope**:
- Toggle task completion status (incomplete ↔ complete)
- Prompt for task ID
- Validate task ID
- Display new status
- Return to menu
- Immediate status change (no confirmation)

**Out of Scope**:
- Modify any other task properties
- Set specific completion status (only toggle)
- Bulk mark multiple tasks complete
- Mark all tasks complete at once
- Track completion history or timestamps
- Display completion percentage or statistics
