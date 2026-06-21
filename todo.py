#!/usr/bin/env python3
"""A simple interactive to-do list app.

Stores tasks in a local JSON file (tasks.json) next to this script.
Run `python todo.py` to start the menu.
"""

import json
import os
from pathlib import Path

# Where we store tasks: a file called tasks.json in the same folder as this script.
DATA_FILE = Path(__file__).with_name("tasks.json")


def clear_screen():
    """Clear the terminal — 'cls' on Windows, 'clear' on Mac/Linux."""
    os.system("cls" if os.name == "nt" else "clear")


def load_tasks():
    """Read the task list from disk. Returns an empty list if no file yet."""
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks):
    """Write the task list back to disk as nicely-formatted JSON."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def show_tasks(tasks):
    """Print all tasks numbered with a status icon."""
    if not tasks:
        print("  (no tasks yet)")
        return
    for i, task in enumerate(tasks, start=1):
        icon = "[x]" if task["done"] else "[ ]"
        print(f"  {i}. {icon} {task['text']}")


def cmd_list():
    clear_screen()
    print("=== Your Tasks ===\n")
    show_tasks(load_tasks())
    input("\nPress Enter to go back...")


def cmd_add():
    clear_screen()
    print("=== Add Task ===\n")
    text = input("Task description: ").strip()
    if not text:
        print("\nNothing entered, task not added.")
    else:
        tasks = load_tasks()
        tasks.append({"text": text, "done": False})
        save_tasks(tasks)
        print(f'\nAdded: "{text}"')
    input("\nPress Enter to go back...")


def cmd_done():
    clear_screen()
    print("=== Mark Task as Done ===\n")
    tasks = load_tasks()
    if not tasks:
        print("No tasks to mark as done.")
        input("\nPress Enter to go back...")
        return
    show_tasks(tasks)
    print()
    try:
        number = int(input("Task number to mark as done: "))
        index = number - 1  # users count from 1, lists count from 0
        if index < 0 or index >= len(tasks):
            print(f"\nNo task number {number}.")
        else:
            tasks[index]["done"] = True
            save_tasks(tasks)
            print(f'\nCompleted: "{tasks[index]["text"]}"')
    except ValueError:
        print("\nPlease enter a valid number.")
    input("\nPress Enter to go back...")


def cmd_remove():
    clear_screen()
    print("=== Remove Task ===\n")
    tasks = load_tasks()
    if not tasks:
        print("No tasks to remove.")
        input("\nPress Enter to go back...")
        return
    show_tasks(tasks)
    print()
    try:
        number = int(input("Task number to remove: "))
        index = number - 1
        if index < 0 or index >= len(tasks):
            print(f"\nNo task number {number}.")
        else:
            removed = tasks.pop(index)
            save_tasks(tasks)
            print(f'\nRemoved: "{removed["text"]}"')
    except ValueError:
        print("\nPlease enter a valid number.")
    input("\nPress Enter to go back...")


def main():
    """Run the interactive menu in a loop until the user quits."""
    while True:
        clear_screen()
        print("=== To-Do List ===\n")
        print("1. List tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Remove task")
        print("5. Quit")

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            cmd_list()
        elif choice == "2":
            cmd_add()
        elif choice == "3":
            cmd_done()
        elif choice == "4":
            cmd_remove()
        elif choice == "5":
            clear_screen()
            print("Bye!")
            break
        else:
            input("\nInvalid option. Press Enter to try again...")


if __name__ == "__main__":
    main()
