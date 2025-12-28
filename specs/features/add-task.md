# Feature: Add Task

**Phase**: Phase I – In-Memory Python Console App
**Status**: Approved
**Created**: 2025-12-28
**Last Updated**: 2025-12-28
**Feature Branch**: `1-add-task`

## Objective

Allow users to create new tasks with a required title and optional description, assigning each task a unique ID and marking it initially incomplete.

## User Stories

- As a user, I want to create a new task with a title so that I can track what I need to do
- As a user, I want to add an optional description so that I can provide more details about the task
- As a user, I want to receive confirmation with the task ID so that I can reference it later

## Functional Requirements

### FR-001: Task Title Input
- MUST accept a task title as a non-empty string (max 200 characters)
- MUST reject empty titles with error message: "Error: Title cannot be empty"
- MUST reject titles exceeding 200 characters with error message: "Error: Title too long (max 200 characters)"
- MUST strip leading/trailing whitespace from title

### FR-002: Task Description (Optional)
- SHOULD accept an optional description (max 1000 characters)
- SHOULD strip leading/trailing whitespace from description
- MUST allow user to skip description by pressing Enter
- SHOULD reject descriptions exceeding 1000 characters with error message: "Error: Description too long (max 1000 characters)"

### FR-003: Task ID Assignment
- MUST assign a unique, auto-incrementing integer ID to each task
- MUST start ID counter at 1
- MUST increment ID with each new task
- MUST preserve ID consistency during the application session

### FR-004: Task Storage
- MUST store the task in memory (in-memory list or dictionary)
- MUST initialize task status as incomplete ([  ])
- MUST be retrievable by ID via list_tasks or update functions

### FR-005: User Feedback
- MUST display confirmation message: "✓ Task added (ID: [ID])"
- MUST show the assigned task ID clearly
- SHOULD return to main menu after task creation

## Acceptance Criteria

### Adding a Task with Title Only

**Given** the user is at the main menu
**When** the user selects "Add Task"
**Then** the system prompts for a title

**Given** the user has entered a valid title (non-empty, ≤200 chars)
**When** the user confirms
**Then** the system:
- Creates a new task with the title
- Assigns a unique ID (starting at 1)
- Sets status to incomplete ([  ])
- Displays "✓ Task added (ID: 1)"
- Returns to main menu

### Adding a Task with Title and Description

**Given** the user is adding a task
**When** the user enters a title and a description (both ≤ limit)
**Then** the system:
- Stores both title and description
- Returns to menu with success message

**Given** the user is prompted for description
**When** the user presses Enter without typing
**Then** the system accepts empty description and continues

### Rejecting Invalid Input

**Given** the user enters an empty title
**When** the user confirms
**Then** the system displays "Error: Title cannot be empty" and prompts again

**Given** the user enters a title exceeding 200 characters
**When** the user confirms
**Then** the system displays "Error: Title too long (max 200 characters)" and prompts again

**Given** the user enters a description exceeding 1000 characters
**When** the user confirms
**Then** the system displays "Error: Description too long (max 1000 characters)" and prompts again

## Examples

### Example 1: Simple Task (Title Only)

```
Enter task title: Buy groceries
Enter description (optional, press Enter to skip):
✓ Task added (ID: 1)
```

**Expected**: Task stored with ID=1, title="Buy groceries", description="", status=[  ]

### Example 2: Task with Description

```
Enter task title: Complete project report
Enter description (optional, press Enter to skip): Add budget and timeline sections
✓ Task added (ID: 2)
```

**Expected**: Task stored with ID=2, title="Complete project report", description="Add budget and timeline sections", status=[  ]

### Example 3: Empty Title (Error)

```
Enter task title:
Error: Title cannot be empty
Enter task title: Study Python
✓ Task added (ID: 3)
```

**Expected**: First attempt rejected, second attempt succeeds with ID=3

### Example 4: Very Long Title (Error)

```
Enter task title: [201 character string...]
Error: Title too long (max 200 characters)
Enter task title: Shorter title
✓ Task added (ID: 4)
```

**Expected**: Long title rejected, shorter title accepted

## Edge Cases & Error Handling

- **Empty title**: Reject with "Error: Title cannot be empty"
- **Whitespace-only title** (e.g., "   "): Treat as empty, reject with same error
- **Title exceeding 200 characters**: Reject with length error message
- **Description exceeding 1000 characters**: Reject with length error message
- **Special characters in title/description**: Accept and preserve exactly as entered (e.g., @, #, !, 中文, emojis)
- **Duplicate titles**: Allow (multiple tasks can have the same title)
- **User cancellation**: If applicable, allow user to cancel without creating task (exit to menu)

## Success Criteria

- SC-001: User can add a task with title only in under 30 seconds
- SC-002: User can add a task with title and description in under 60 seconds
- SC-003: System rejects invalid input with clear error messages
- SC-004: Task IDs are unique and auto-incrementing (1, 2, 3, ...)
- SC-005: All tasks are retrievable and displayable via list_tasks
- SC-006: Error messages guide user to correct input without frustration
- SC-007: Task data persists in memory for the application session

## Assumptions

- Single user (no multi-user access control needed)
- In-memory storage only; data cleared when app exits
- Tasks don't require timestamps or due dates
- No duplicate task detection needed
- User input is from console (no file import)
- Application is synchronous (no background tasks)

## Scope

**In Scope**:
- Create task with title (required) and description (optional)
- Validate title and description per requirements
- Assign unique auto-incrementing ID
- Store in memory
- Display confirmation with ID
- Return to menu

**Out of Scope**:
- Persist tasks to disk or database
- Edit existing tasks (covered by Update Task feature)
- Assign due dates, priority, or categories
- Bulk import tasks
- Task templates or quick-add shortcuts
- Undo/redo for task creation
