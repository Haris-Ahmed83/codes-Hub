# Task Manager CLI

A simple command-line task manager written in Python. No external libraries required.

## Features

- Add tasks with a title
- List all tasks with their status
- Mark tasks as done
- Delete tasks
- Tasks persist between sessions via a local `tasks.json` file

## Usage

```bash
python task_manager.py
```

### Commands

| Command          | Description              |
|------------------|--------------------------|
| `list`           | Show all tasks           |
| `add <title>`    | Add a new task           |
| `done <id>`      | Mark task as completed   |
| `delete <id>`    | Delete a task            |
| `help`           | Show available commands  |
| `quit`           | Exit the program         |

## Example

```
>> add Buy groceries
  Added: [1] Buy groceries

>> add Write project report
  Added: [2] Write project report

>> list

  [ ] 1. Buy groceries
  [ ] 2. Write project report

>> done 1
  Completed: Buy groceries

>> list

  [x] 1. Buy groceries
  [ ] 2. Write project report
```
