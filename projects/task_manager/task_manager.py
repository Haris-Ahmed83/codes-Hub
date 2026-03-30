import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks, title):
    task = {"id": len(tasks) + 1, "title": title, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"  Added: [{task['id']}] {title}")


def list_tasks(tasks):
    if not tasks:
        print("  No tasks yet. Add one with 'add'.")
        return
    print()
    for t in tasks:
        status = "x" if t["done"] else " "
        print(f"  [{status}] {t['id']}. {t['title']}")
    print()


def complete_task(tasks, task_id):
    for t in tasks:
        if t["id"] == task_id:
            if t["done"]:
                print(f"  Task {task_id} is already completed.")
            else:
                t["done"] = True
                save_tasks(tasks)
                print(f"  Completed: {t['title']}")
            return
    print(f"  Task {task_id} not found.")


def delete_task(tasks, task_id):
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            removed = tasks.pop(i)
            save_tasks(tasks)
            print(f"  Deleted: {removed['title']}")
            return
    print(f"  Task {task_id} not found.")


def print_help():
    print()
    print("  Commands:")
    print("    list            - Show all tasks")
    print("    add <title>     - Add a new task")
    print("    done <id>       - Mark a task as completed")
    print("    delete <id>     - Delete a task")
    print("    help            - Show this help message")
    print("    quit            - Exit the program")
    print()


def main():
    print("=" * 40)
    print("       Task Manager CLI")
    print("=" * 40)
    print_help()

    tasks = load_tasks()

    while True:
        try:
            user_input = input(">> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n  Goodbye!")
            break

        if not user_input:
            continue

        parts = user_input.split(maxsplit=1)
        command = parts[0].lower()

        if command == "quit":
            print("  Goodbye!")
            break
        elif command == "list":
            list_tasks(tasks)
        elif command == "help":
            print_help()
        elif command == "add":
            if len(parts) < 2 or not parts[1].strip():
                print("  Usage: add <task title>")
            else:
                add_task(tasks, parts[1].strip())
        elif command == "done":
            if len(parts) < 2 or not parts[1].strip().isdigit():
                print("  Usage: done <task id>")
            else:
                complete_task(tasks, int(parts[1]))
        elif command == "delete":
            if len(parts) < 2 or not parts[1].strip().isdigit():
                print("  Usage: delete <task id>")
            else:
                delete_task(tasks, int(parts[1]))
        else:
            print(f"  Unknown command: '{command}'. Type 'help' for options.")


if __name__ == "__main__":
    main()
