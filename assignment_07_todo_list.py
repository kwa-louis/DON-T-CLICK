tasks = []

while True:
    print("============================")
    print("     TO-DO LIST MENU")
    print("============================")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Quit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print(f'Task added: "{task}"')
    elif choice == "2":
        if len(tasks) == 0:
            print("Your task list is empty.")
        else:
            print("Your Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")
    elif choice == "3":
        if len(tasks) == 0:
            print("Your task list is empty. Nothing to delete.")
        else:
            print("Your Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

            task_num = int(input("Enter task number to delete: "))
            if task_num < 1 or task_num > len(tasks):
                print("Error: Invalid task number.")
            else:
                removed = tasks.pop(task_num - 1)
                print(f'Task "{removed}" has been removed.')
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Error: Invalid choice. Please select 1-4.")

    print()
