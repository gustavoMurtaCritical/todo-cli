# todo-cli

A tiny command-line to-do list, built as a first project for learning **Claude Code**.

No external dependencies — it uses only Python's standard library, and stores tasks
in a local `tasks.json` file.

## Requirements
- Python 3.8+ (check with `python --version`)

## Usage

```bash
python todo.py add "Buy milk"     # add a task
python todo.py list               # show all tasks
python todo.py done 1             # mark task #1 complete
python todo.py remove 1           # delete task #1
python todo.py --help             # see all commands
```

### Example

```
$ python todo.py add "Learn Claude Code"
Added: "Learn Claude Code"

$ python todo.py add "Build a CLI app"
Added: "Build a CLI app"

$ python todo.py list
1. [ ] Learn Claude Code
2. [ ] Build a CLI app

$ python todo.py done 1
Completed: "Learn Claude Code"

$ python todo.py list
1. [x] Learn Claude Code
2. [ ] Build a CLI app
```

## How it works
- `todo.py` — the whole app (one file).
- `tasks.json` — created automatically the first time you add a task. It's git-ignored,
  so your personal task list stays out of version control.

## Ideas to extend (great Claude Code practice)
- Add task **priorities** (high / medium / low).
- Add a `clear` command that removes all completed tasks.
- Add due dates.
- Write a few tests in `test_todo.py`.

Ask Claude Code to help with any of these — that's the whole point of this project!
