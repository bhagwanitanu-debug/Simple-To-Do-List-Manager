import os

FILE_NAME = "tasks.txt"


def load_tasks():
    """Load tasks from the text file into a list."""
    tasks = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                task = line.strip()
                if task:  # ignore empty lines
                    tasks.append(task)
    return tasks


def save_tasks(tasks):
    """Save the list of tasks to the text file."""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")


def show_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("\nNo tasks found. Your to-do list is empty.\n")
        return

    print("\nYour To-Do List:")
    print("----------------")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
    print()  # blank line


def add_task(tasks):
    """Add a new task."""
    task = input("Enter the new task: ").strip()
    if task == "":
        print("Task cannot be empty.")
        return
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def remove_task(tasks):
    """Remove a task by its number."""
    if not tasks:
        print("No tasks to remove.")
        return

    show_tasks(tasks)
    try:
        choice = int(input("Enter the task number to remove: "))
        if 1 <= choice <= len(tasks):
            removed = tasks.pop(choice - 1)
            save_tasks(tasks)
            print(f"Removed task: {removed}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = load_tasks()

    while True:
        print("==== TO-DO LIST MENU ====")
        print("1. View tasks")
        print("2. Add task")
        print("3. Remove task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
        print()  # blank line for readability


if __name__ == "__main__":
    main()
