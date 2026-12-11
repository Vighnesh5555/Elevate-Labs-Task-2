
def load_tasks():
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            return [task.strip() for task in file if task.strip()]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")

def view_tasks(tasks):
    print("\n===== YOUR TO-DO LIST =====")

    if not tasks:
        print("No tasks found. Your list is empty.")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def add_task(tasks):
    task = input("Enter a new task: ").strip()

    if not task:
        print("Task cannot be empty!")
        return

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")

def remove_task(tasks):
    if not tasks:
        print("No tasks available to remove.")
        return

    view_tasks(tasks)

    try:
        task_number = int(input("Enter task number to remove: "))

        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            save_tasks(tasks)
            print(f"Task '{removed_task}' removed successfully!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")

def main():
    tasks = load_tasks()

    while True:
        print("\n===== PYTHON TO-DO LIST APPLICATION =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            remove_task(tasks)

        elif choice == "4":
            print("Thank you for using the To-Do List Application!")
            break

        else:
            print("Invalid choice! Please select between 1 and 4.")

if __name__ == "__main__":
    main()