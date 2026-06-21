#!/usr/bin/env python3
"""A simple command-line to-do list app.

Stores tasks in a local JSON file (tasks.json) next to this script.
Run `python todo.py --help` to see all commands.
"""

import argparse
import json
from pathlib import Path

# Where we store tasks: a file called tasks.json in the same folder as this script.
DATA_FILE = Path(__file__).with_name("tasks.json")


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


def cmd_add(args):
    """Add a new task."""
    tasks = load_tasks()
    tasks.append({"text": args.text, "done": False})
    save_tasks(tasks)
    print(f'Added: "{args.text}"')


def cmd_list(args):
    """Show all tasks, numbered, with a status icon."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with:  python todo.py add \"your task\"")
        return
    for i, task in enumerate(tasks, start=1):
        icon = "[x]" if task["done"] else "[ ]"
        print(f"{i}. {icon} {task['text']}")


def cmd_done(args):
    """Mark a task as complete by its number."""
    tasks = load_tasks()
    index = args.number - 1  # users count from 1, lists count from 0
    if index < 0 or index >= len(tasks):
        print(f"No task number {args.number}. Use 'list' to see valid numbers.")
        return
    tasks[index]["done"] = True
    save_tasks(tasks)
    print(f'Completed: "{tasks[index]["text"]}"')


def cmd_remove(args):
    """Delete a task by its number."""
    tasks = load_tasks()
    index = args.number - 1
    if index < 0 or index >= len(tasks):
        print(f"No task number {args.number}. Use 'list' to see valid numbers.")
        return
    removed = tasks.pop(index)
    save_tasks(tasks)
    print(f'Removed: "{removed["text"]}"')


def build_parser():
    """Set up the command-line interface (the sub-commands you can type)."""
    parser = argparse.ArgumentParser(description="A simple to-do list.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_add = subparsers.add_parser("add", help="Add a new task")
    p_add.add_argument("text", help="The task description, e.g. \"Buy milk\"")
    p_add.set_defaults(func=cmd_add)

    p_list = subparsers.add_parser("list", help="List all tasks")
    p_list.set_defaults(func=cmd_list)

    p_done = subparsers.add_parser("done", help="Mark a task as complete")
    p_done.add_argument("number", type=int, help="The task number (from 'list')")
    p_done.set_defaults(func=cmd_done)

    p_remove = subparsers.add_parser("remove", help="Remove a task")
    p_remove.add_argument("number", type=int, help="The task number (from 'list')")
    p_remove.set_defaults(func=cmd_remove)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
