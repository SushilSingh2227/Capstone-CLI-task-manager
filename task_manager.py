#!/usr/bin/env python3
"""A small command-line task manager with JSON storage."""

import argparse
import json
from datetime import date
from pathlib import Path

DEFAULT_FILE = Path.home() / ".task_manager.json"


def load_tasks(file_path=DEFAULT_FILE):
    """Load tasks, returning an empty list if the file is missing or invalid."""
    try:
        data = json.loads(Path(file_path).read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks, file_path=DEFAULT_FILE):
    """Save tasks as JSON."""
    Path(file_path).write_text(
        json.dumps(tasks, indent=2), encoding="utf-8"
    )


def add_task(tasks, title, due_date=None):
    """Add a task and return it."""
    task = {
        "id": max((item.get("id", 0) for item in tasks), default=0) + 1,
        "title": title,
        "status": "pending",
        "due_date": due_date,
    }
    tasks.append(task)
    return task


def filter_tasks(tasks, status=None, due_date=None):
    """Filter tasks by status and/or due date."""
    result = tasks
    if status:
        result = [task for task in result if task["status"] == status]
    if due_date:
        result = [task for task in result if task.get("due_date") == due_date]
    return result


def mark_done(tasks, task_id):
    """Mark a task complete. Return False if it does not exist."""
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "done"
            return True
    return False


def delete_task(tasks, task_id):
    """Delete a task. Return False if it does not exist."""
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            del tasks[index]
            return True
    return False


def valid_date(value):
    """Argparse validator for YYYY-MM-DD dates."""
    try:
        date.fromisoformat(value)
        return value
    except ValueError as exc:
        raise argparse.ArgumentTypeError("date must use YYYY-MM-DD") from exc


def build_parser():
    parser = argparse.ArgumentParser(
        description="Manage tasks from your command line."
    )
    parser.add_argument(
        "--file", type=Path, default=DEFAULT_FILE,
        help=f"task data file (default: {DEFAULT_FILE})"
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="add a task")
    add.add_argument("title")
    add.add_argument("--due", type=valid_date, help="due date (YYYY-MM-DD)")

    listing = commands.add_parser("list", help="list tasks")
    listing.add_argument(
        "--status", choices=("pending", "done"),
        help="show only tasks with this status"
    )
    listing.add_argument("--due", type=valid_date, help="filter by due date")

    done = commands.add_parser("done", help="mark a task as complete")
    done.add_argument("id", type=int)

    delete = commands.add_parser("delete", help="delete a task")
    delete.add_argument("id", type=int)

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    tasks = load_tasks(args.file)

    if args.command == "add":
        task = add_task(tasks, args.title, args.due)
        save_tasks(tasks, args.file)
        print(f'Added task #{task["id"]}: {task["title"]}')
    elif args.command == "list":
        matches = filter_tasks(tasks, args.status, args.due)
        if not matches:
            print("No tasks found.")
        for task in matches:
            due = task.get("due_date") or "no due date"
            print(f'#{task["id"]} [{task["status"]}] {task["title"]} (due: {due})')
    elif args.command == "done":
        if mark_done(tasks, args.id):
            save_tasks(tasks, args.file)
            print(f"Task #{args.id} marked as done.")
        else:
            print(f"Task #{args.id} not found.")
    elif args.command == "delete":
        if delete_task(tasks, args.id):
            save_tasks(tasks, args.file)
            print(f"Task #{args.id} deleted.")
        else:
            print(f"Task #{args.id} not found.")


if __name__ == "__main__":
    main()
