# Project notes for Claude

This is **todo-cli**, a beginner learning project: a single-file Python command-line
to-do list app.

## Key facts
- Entry point: `todo.py` (run with `python todo.py <command>`).
- Commands: `add`, `list`, `done`, `remove`.
- Tasks are stored in `tasks.json` (git-ignored, auto-created).
- **No external dependencies** — standard library only (`argparse`, `json`, `pathlib`).
  Please keep it that way unless asked, so it stays easy to run.

## Conventions
- Keep everything in `todo.py` (one file) — readability over structure for now.
- Add brief comments aimed at a beginner.
- Task numbers shown to the user start at 1 (the underlying list is 0-indexed).

## How to verify a change
Run an end-to-end check:
```
python todo.py add "Test task"
python todo.py list
python todo.py done 1
python todo.py remove 1
```
