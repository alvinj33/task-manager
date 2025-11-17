#task manager
tasks = []
#function for displaying task if made or not made.
def show_task(): 
    if len(tasks)== 0: #makes sure if list has nothing in it
        print("no task yet!")
    else:
        print("\nyour task:")
        for i in range(len(tasks)): #searches if task is in the list already
            if tasks[i]["completed"]:
                status = "v"
            else:
                status = " "
                print (f"{i+1}. [{status}] {tasks[i]['name']} ")
#function for adding a new task
def add_task():
    task_name = input("what task would you like to add?")
    new_task = {"name": task_name, "completed": False}
    tasks.append(new_task)
    print("Created task!")
#function for marking task as done
def mark_done():
    show_task()
    if len(tasks) == 0:
        return
    try: 
        task_num = int(input("\nEnter task number :"))
        if 1 <= task_num <= len(tasks): 
            tasks[task_num - 1]["completed"] = True
            print("task marked done")
        else:
            print(f"please enter number 1-{len(tasks)}")
    except ValueError:
        print("Enter valid number!")
    

        
#function for deleting tasks
def delete_task():
    show_task()
    if len(tasks) == 0 :
        return
    try:
        task_num = int(input("\nEnter task number to delete:"))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            print(f"deleted: {removed_task['name']}")
        else:
            print(f"please enter 1-{len(tasks)}")
    except ValueError:
        print("enter valid number!")
        
  

#main loop

while True:
    print("\n=== TASK MANAGER ===")
    print("1. Show task")
    print("2. Add task")
    print("3. Mark task done")
    print("4. delete task")
    print("5. Quit ")

    choice = input("choose 1-5: ")

    if choice == "1":
         show_task()
    elif choice == "2":
         add_task()
    if choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Goodbye!")
        break 