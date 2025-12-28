# Implementation Plan: Main Menu & Console Loop

**Phase**: Phase I – In-Memory Python Console App
**Created**: 2025-12-28
**Status**: Ready for Implementation

## Overview

This plan breaks down the Main Menu and Console Loop integration into 2 tasks covering menu display, command dispatch, and application flow control. After completion, users will have a fully functional console interface to access all 5 Phase I features (Add, List, Update, Delete, Mark Complete).

## Task Sequence

### Task 1: Implement Main Menu Display & Command Dispatch

**Objective**: Create the main menu loop with command options and dispatch logic.

**Scope**:
- `src/todo_console/main.py` (create/enhance)

**Requirements**:
- MUST: Display menu with all 5 options plus Help and Exit
- MUST: Accept user input (1-7 or command name)
- MUST: Dispatch to correct CLI function based on selection
- MUST: Loop continuously until user selects Exit
- MUST: Handle invalid menu selections gracefully

**Menu Options**:
```
--- Todo Console Menu ---
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Help
7. Exit
```

**Success Criteria**:
- [ ] Menu displays all 7 options clearly
- [ ] Accepts numeric input (1-7)
- [ ] Option 1 calls add_task_cli()
- [ ] Option 2 calls list_tasks_display()
- [ ] Option 3 calls update_task_cli()
- [ ] Option 4 calls delete_task_cli()
- [ ] Option 5 calls mark_complete_cli()
- [ ] Option 6 displays help message
- [ ] Option 7 exits application
- [ ] Invalid selection shows error, returns to menu
- [ ] Menu loop continues until exit selected
- [ ] Docstring present

**Dependencies**: All feature CLI functions must be complete

**Notes**: Use while True loop. Simple if/elif for dispatch. Exit on option 7.

---

### Task 2: Add Application Entry Point

**Objective**: Create the entry point script that starts the application.

**Scope**:
- `src/main.py` (create - symlink or wrapper to main.py in todo_console)
- `src/todo_console/__main__.py` (optional, for python -m execution)

**Requirements**:
- MUST: Import main menu function
- MUST: Call menu function when script runs
- MUST: Handle graceful exit
- SHOULD: Include module docstring

**Success Criteria**:
- [ ] `src/main.py` is executable entry point
- [ ] Contains main() function or equivalent
- [ ] Imports and calls menu loop
- [ ] Handles KeyboardInterrupt (Ctrl+C) gracefully
- [ ] Displays farewell message on exit: "Goodbye!"
- [ ] Script can be run: `python src/main.py`
- [ ] Docstring present

**Dependencies**: All features must be implemented

**Notes**: Simple wrapper. Should catch KeyboardInterrupt and exit cleanly.

---

## Summary

**Total Tasks**: 2
**Recommended Sequence**: After all feature CLI functions are complete
**Estimated Complexity**: Low

### Task Dependencies

```
All Feature CLI Functions (Tasks 1-5 from each feature)
  ↓
Task 1 (Main Menu & Dispatch)
  ↓
Task 2 (Entry Point)
```

### Risks & Mitigations

- **Risk**: Menu loop infinite loops
  - **Mitigation**: Ensure option 7 exits cleanly; break from while True

- **Risk**: User presses Ctrl+C
  - **Mitigation**: Catch KeyboardInterrupt, show "Goodbye!" and exit

- **Risk**: Invalid menu selection crashes app
  - **Mitigation**: Validate input; catch exceptions; show error and retry

### Final Deliverable

A fully functional console application where users can:
1. Run `python src/main.py` to start the application
2. See main menu with 7 options
3. Select option 1-5 to use feature (Add, List, Update, Delete, Mark Complete)
4. Select option 6 for help
5. Select option 7 to exit gracefully
6. Menu returns after each action
7. Application exits with "Goodbye!" message

All features are accessible through intuitive menu. Menu loop continues until user explicitly exits. Error handling prevents crashes. User experience is smooth and straightforward.
