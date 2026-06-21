# Project notes for Claude

This is **todo-cli**, a beginner learning project: a single-file Python command-line
to-do list app.

## Key facts
- Entry point: `todo.py` (run with `python todo.py` — no arguments needed).
- Interface: an interactive numbered menu; options that need input will prompt for it.
- Tasks are stored in `tasks.json` (git-ignored, auto-created).
- **No external dependencies** — standard library only (`json`, `pathlib`).
  Please keep it that way unless asked, so it stays easy to run.

## Conventions
- Keep everything in `todo.py` (one file) — readability over structure for now.
- Add brief comments aimed at a beginner.
- Task numbers shown to the user start at 1 (the underlying list is 0-indexed).

## How to verify a change
Run `python todo.py` and exercise each menu option interactively:
1. List tasks (should show empty list initially)
2. Add a task (e.g. "Test task")
3. List again to confirm it appears
4. Mark it as done
5. Remove it
6. Quit
