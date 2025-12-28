"""Main menu and command dispatch for todo console application."""

from .cli import (
    add_task_cli,
    delete_task_cli,
    list_tasks_display,
    mark_complete_cli,
    update_task_cli,
)


def display_menu() -> None:
    """Display the main menu options."""
    print("\n--- Todo Console Menu ---")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete")
    print("6. Help")
    print("7. Exit")
    print()


def display_help() -> None:
    """Display help information for the application."""
    print("\n--- Help ---")
    print("Commands:")
    print("  1. Add Task       - Create a new task with title and optional description")
    print("  2. List Tasks     - Display all tasks with their status")
    print("  3. Update Task    - Modify a task's title or description")
    print("  4. Delete Task    - Remove a task (requires confirmation)")
    print("  5. Mark Complete  - Toggle a task's completion status")
    print("  6. Help           - Display this help message")
    print("  7. Exit           - Quit the application")
    print("\nStatus symbols:")
    print("  [ ] - Task is incomplete")
    print("  [✓] - Task is complete")
    print()


def main_menu() -> None:
    """Run the main console menu loop.

    Continuously displays the menu and processes user commands until
    the user selects Exit. Each command dispatches to the appropriate
    CLI function.
    """
    while True:
        display_menu()

        try:
            choice = input("Select an option (1-7): ").strip()

            if choice == "1":
                add_task_cli()
            elif choice == "2":
                list_tasks_display()
            elif choice == "3":
                update_task_cli()
            elif choice == "4":
                delete_task_cli()
            elif choice == "5":
                mark_complete_cli()
            elif choice == "6":
                display_help()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Error: Invalid option. Please enter 1-7.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")
