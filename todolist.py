# Simple To-Do List Application in Python

def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. View To-Do List")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

def todo_app():
    todo_list = []
    
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            if not todo_list:
                print("\nYour To-Do List is empty!")
            else:
                print("\n--- YOUR TASKS ---")
                for index, task in enumerate(todo_list, start=1):
                    print(f"{index}. {task}")
                    
        elif choice == '2':
            task = input("\nEnter the task you want to add: ")
            if task.strip():
                todo_list.append(task)
                print(f"'{task}' has been added successfully!")
            else:
                print("Task cannot be empty!")
                
        elif choice == '3':
            if not todo_list:
                print("\nNo tasks to delete!")
            else:
                print("\n--- YOUR TASKS ---")
                for index, task in enumerate(todo_list, start=1):
                    print(f"{index}. {task}")
                try:
                    task_num = int(input("\nEnter the number of the task to delete: "))
                    if 1 <= task_num <= len(todo_list):
                        removed = todo_list.pop(task_num - 1)
                        print(f"'{removed}' has been deleted!")
                    else:
                        print("Invalid task number!")
                except ValueError:
                    print("Please enter a valid number!")
                    
        elif choice == '4':
            print("\nThank you for using the To-Do List app! Goodbye!")
            break
        else:
            print("Invalid choice! Please select between 1 and 4.")

if __name__ == "__main__":
    todo_app()
