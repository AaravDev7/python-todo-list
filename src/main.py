# main.py

def main():
    from todo import TodoList

    todo_list = TodoList()

    while True:
        print("\nTo-Do List Application")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. View Tasks")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            task = input("Enter the task: ")
            todo_list.add_task(task)
            print(f"Task '{task}' added.")
        elif choice == '2':
            task = input("Enter the task to remove: ")
            todo_list.remove_task(task)
            print(f"Task '{task}' removed.")
        elif choice == '3':
            tasks = todo_list.get_tasks()
            print("Current Tasks:")
            for task in tasks:
                print(f"- {task}")
        elif choice == '4':
            task = input("Enter the task to mark as completed: ")
            todo_list.mark_completed(task)
            print(f"Task '{task}' marked as completed.")
        elif choice == '5':
            print("Exiting the application.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()