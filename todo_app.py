import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2)
    except OSError as e:
        print(f"Error saving tasks: {e}")


def generate_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def add_task(tasks):
    text = input("Enter task description: ").strip()
    if not text:
        print("Task description cannot be empty.")
        return
    task = {
        "id": generate_id(tasks),
        "text": text,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{task['id']}: {task['text']}")


def list_tasks(tasks, show_all=True):
    if not tasks:
        print("No tasks yet. Add one!")
        return

    print("\nYour tasks:")
    print("-" * 40)
    for task in tasks:
        if not show_all and task["done"]:
            continue
        status = "✅" if task["done"] else "⬜"
        print(
            f"[{status}] #{task['id']} - {task['text']} "
            f"(added {task['created_at']})"
        )
    print("-" * 40)


def mark_done(tasks):
    if not tasks:
        print("No tasks to mark as done.")
        return

    try:
        task_id = int(input("Enter task ID to mark as done: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print("Task is already marked as done.")
            else:
                task["done"] = True
                save_tasks(tasks)
                print(f"Marked task #{task_id} as done.")
            return

    print(f"No task found with ID {task_id}.")


def delete_task(tasks):
    if not tasks:
        print("No tasks to delete.")
        return

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            confirm = input(
                f"Are you sure you want to delete #{task_id} '{task['text']}'? (y/n): "
            ).strip().lower()
            if confirm == "y":
                tasks.pop(i)
                save_tasks(tasks)
                print(f"Deleted task #{task_id}.")
            else:
                print("Cancelled.")
            return

    print(f"No task found with ID {task_id}.")


def show_menu():
    print("\n==== TO-DO LIST ====")
    print("1) Add task")
    print("2) List all tasks")
    print("3) List only pending tasks")
    print("4) Mark task as done")
    print("5) Delete task")
    print("6) Quit")


def main():
    tasks = load_tasks()
    print("Welcome to the To-Do List App!")
    print(f"Data file: {os.path.abspath(DATA_FILE)}")

    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks, show_all=True)
        elif choice == "3":
            list_tasks(tasks, show_all=False)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please pick 1-6.")


if __name__ == "__main__":
    main()
