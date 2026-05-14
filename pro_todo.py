import json

def load_task():
  try:

    with open("tasks.json","r") as file:
        loaded_tasks=json.load(file)
    return loaded_tasks
  except:
    return []
def save_task(tasks):
    with open("tasks.json","w") as file:
        json.dump(tasks,file)
          


def add_task(tasks):
        choice = input("Enter what you want to add: ")
        new_task = {
            "name": choice,
            "status": "pending"
        }
        tasks.append(new_task)
        save_task(tasks)
        print(f" '{choice}' added!")

def view_tasks(tasks):
    
        if not tasks:
            print("Your list is currently empty.")
        else:
            print("\n--- Current Tasks ---")
            
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task['name']} [{task['status']}]")

def remove_task(tasks):
        if not tasks:
            print(" Nothing to remove. The list is empty!")
        else:
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task['name']}")
            
            remove_input = input("Enter the task number to remove: ")
            
            
            if remove_input.isdigit():
                remove_idx = int(remove_input) - 1
                if 0 <= remove_idx < len(tasks):
                    removed = tasks.pop(remove_idx)
                    save_task(tasks)
                    print(f" Removed: {removed['name']}")
                else:
                    print(" Invalid number. That task doesn't exist.")
            else:
                print(" Please enter a valid digit.")

def mark_completed(tasks):
        if not tasks:
            print(" No tasks to mark as completed!")
        else:
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task['name']} ({task['status']})")
            
            mark_input = input("Enter the task number you completed: ")
            
        
            if mark_input.isdigit():
                mark_idx = int(mark_input) - 1
                if 0 <= mark_idx < len(tasks):
                    tasks[mark_idx]["status"] = "completed"
                    save_task(tasks)
                    print(f" '{tasks[mark_idx]['name']}' marked as done!")
                else:
                    print("Invalid number.")
            else:
                print("Please enter a valid digit.")
tasks=load_task()
while True:
    print("=======to do tool===========")
    print("1.add")
    print("2.view")
    print("3.remove")
    print("4.mark_completed")
    print("5.exit")
    option=input("enter your choice:")
    if option=="1":
         add_task(tasks)
    elif option=="2":
         view_tasks(tasks)
    elif option=="3":
         remove_task(tasks)
    elif option=="4":
        mark_completed(tasks)
    elif option=="5":
        print("goodbye")
        break
    
    else:
        print("Invalid choice, try again.")