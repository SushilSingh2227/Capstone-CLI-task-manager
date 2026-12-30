# CLI Task Manager

A lightweight command-line task manager. Tasks are saved in a JSON file, so they remain available between runs.

## Requirements

- Python 3.8+
- pytest (for running tests)

## Run

No installation is required. Clone or download this repository, then run commands from the project folder:

```bash
python task_manager.py add "Finish Python project" --due 2026-12-31
python task_manager.py add "Read documentation"
python task_manager.py list
python task_manager.py list --status pending
python task_manager.py list --due 2026-12-31
python task_manager.py done 1
python task_manager.py delete 2
```

By default, tasks are stored in `~/.task_manager.json`. To use another file, add `--file PATH` **before** the subcommand:

```bash
python task_manager.py --file tasks.json add "Plan weekend"
python task_manager.py --file tasks.json list
```

## Tests

Install pytest and run the test suite:

```bash
python -m pip install pytest
python -m pytest
```

## Features

- `add`, `list`, `done`, and `delete` argparse subcommands
- Filter tasks by status or exact due date (`YYYY-MM-DD`)
- JSON persistence between runs
- Four pytest tests covering task creation, filtering, completion, and deletion

## Design note

The first version uses a single JSON file and integer task IDs. Due-date filtering matches an exact date; it does not interpret date ranges. Missing or invalid JSON data starts as an empty task list.
