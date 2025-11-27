tasks = []

def display_menu():
    """Displays the main menu options to the user."""
    print("\n--- To-Do List Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Complete")
    print("4. Delete Task")
    print("5. Exit")

def add_task():
    """Prompts the user for a task and adds it to the list."""
    task = input("Enter the task: ")
    tasks.append({"name": task, "completed": False})
    print(f"Task '{task}' added.")

def view_tasks():
    """Displays all tasks with their completion status."""
    if not tasks:
        print("No tasks in the list.")
        return

    print("\n--- Your Tasks ---")
    for i, task in enumerate(tasks):
        status = "✓" if task["completed"] else " "
        print(f"{i + 1}. [{status}] {task['name']}")

def mark_task_complete():
    """Allows the user to mark a task as complete."""
    view_tasks()
    if not tasks:
        return

    try:
        task_index = int(input("Enter the number of the task to mark as complete: ")) - 1
        if 0 <= task_index < len(tasks):
            tasks[task_index]["completed"] = True
            print("Task marked as complete.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def delete_task():
    """Allows the user to delete a task from the list."""
    view_tasks()
    if not tasks:
        return

    try:
        task_index = int(input("Enter the number of the task to delete: ")) - 1
        if 0 <= task_index < len(tasks):
            removed_task = tasks.pop(task_index)
            print(f"Task '{removed_task['name']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    """Main function to run the to-do list application."""
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            mark_task_complete()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("Exiting the to-do list. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()