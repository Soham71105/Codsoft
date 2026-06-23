tasks = []

while True:
    print("\n--- MY TO-DO LIST ---")
    if len(tasks) == 0:
        print("Your list is empty.")
    else:
        for index in range(len(tasks)):
            task = tasks[index]
            if task["is_done"] == True:
                status = "[X]"
            else:
                status = "[ ]"

            print(f"{index + 1}. {status} {task['name']}")

    print("\nOptions:  1. Add  |  2. Edit  |  3. Mark Done/Not Done  |  4. Quit")
    choice = input("What do you want to do? (1-4): ")

    if choice == "1":
        task_name = input("Type the new task: ")
        new_task = {"name": task_name, "is_done": False} 
        tasks.append(new_task)
        print("Added!")

    elif choice == "2":
        number = int(input("Which task number do you want to edit? "))
        actual_index = number - 1 
        
        new_text = input("Type the new text: ")
        tasks[actual_index]["name"] = new_text
        print("Edited!")

    elif choice == "3":
        number = int(input("Which task number do you want to mark? "))
        actual_index = number - 1
        
        if tasks[actual_index]["is_done"] == True:
            tasks[actual_index]["is_done"] = False
        else:
            tasks[actual_index]["is_done"] = True
        print("Status changed!")

    elif choice == "4":
        print("Goodbye!")
        break 

    else:
        print("Oops! Please pick 1, 2, 3, or 4.")