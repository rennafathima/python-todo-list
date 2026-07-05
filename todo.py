tasks = []

def show_menu():
    print("\n📜 TO-DO LIST MENU")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

def add_task():
    task = input("Enter the task: ")
    tasks.append({"task": task, "done": False})
    print("✅ Task added!")

def view_task():
    if not tasks:
        print("😴 No tasks yet!")
        return
    print("\n📌 Your tasks:")
    for i, t in enumerate(tasks, start=1):
        status = "✅" if t["done"] else "❎"
        print(f"{i}. {t['task']} [{status}]")

def mark_done():
    view_task()
    if not tasks:
        return
    try:
        num = int(input("Enter task number to mark as done: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print("🎉 Marked as done!")
        else:
            print("🚫 Invalid task number.")
    except ValueError:
        print("⚠ Please enter a number.")

def delete_task():
    view_task()
    if not tasks:
        return
    try:
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"🗑 Deleted: {removed['task']}")
        else:
            print("🚫 Invalid task number.")
    except ValueError:
        print("⚠ Please enter a number.")

while True:
    show_menu()
    choice = input("Choose an option (1-5): ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_task()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("👋 Bye! Stay productive!")
        break
    else:
        print("❗ Invalid choice, please try again.")