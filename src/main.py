#!/usr/bin/env python3
"""Evolution of Todo - In-Memory Console Application.

This is the entry point for the todo console application.
Run this script to start the application:

    python src/main.py

Or using the module:

    python -m src
"""

from todo_console.main import main_menu


def main() -> None:
    """Entry point for the todo application.

    Initializes and starts the main menu loop.
    """
    print("Welcome to Todo Console - Phase I")
    print("Type 'help' or select option 6 for help")
    main_menu()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye!")
