# todo.py

FILENAME = "tasks.txt"

# 1. Load tasks from file
def load_tasks():
    try:
        with open(FILENAME, "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []

# 2. Save tasks to file
def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")

# 3. Add a new task
def add_task(tasks):
    task = input("Enter a new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("✅ Task added.")
    else:
        print("❌ Cannot add empty task.")

# 4. View all tasks
def view_tasks(tasks):
    if not tasks:
        print("📭 No tasks found.")
    else:
        print("📋 To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

# 5. Remove a task
def remove_task(tasks):
    view_tasks(tasks)
    try:
        index = int(input("Enter task number to remove: "))
        if 1 <= index <= len(tasks):
            removed = tasks.pop(index - 1)
            save_tasks(tasks)
            print(f"🗑️ Removed: {removed}")
        else:
            print("❌ Invalid number.")
    except ValueError:
        print("❌ Please enter a valid number.")

# 6. Main menu loop
def main():
    tasks = load_tasks()
    while True:
        print("\n📝 Menu:")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")
        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("👋 Exiting. Bye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

# 7. Entry point
if __name__ == "__main__":
    main()
