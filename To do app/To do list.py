def tasks():
    
    task=[]
    while True:
        try:
            add = int(input("Enter the number of items to add: "))
            break
        except ValueError:
            print("❌ Invalid input! Please enter a number.")
    if add <= 0:
        print("❌ Please enter a positive number greater than 0.")
        return
    for i in range(1,add+1):
        items=input(f"Enter the task {i}- ").lower()
        task.append(items)
    print(f"Your items are  {task}")

    while True:
        try:
            change=int(input("1 for add\n2 for delete\n3 for update\n4 for view \n5 for exit "))
        except ValueError:
            print("❌ Invalid input! Please enter a number.")
            continue
        if change==1:
            add1=input("Enter the task to add ").lower()
            if add1 in task:
                print("Item already exists in the task list.")
            else:
                
                task.append(add1)
                print("----Task Added----- ")

        elif change==2:
            del_task=input("Enter the item to remove from the task ")    
            if del_task in task:
                ind=task.index(del_task)
                del task[ind]
            print(f"Items after delteing are {task}")
        elif change==3:
            update=input("enter the task to update ").lower()
            if update in task:
                ind=task.index(update)
                add2=input("entr the item add the task in updated place ").lower()
                task[ind]=add2
                print(f"The updated tasks are {task} ")
        elif change==4:
            print("-----YOUR TASKS ARE----- ")
            print(task)

        elif change == 5:
            print("👋 Exiting the task manager.")
            break

        else:
            print("❌ Invalid Input. Please choose from 1 to 5.")


tasks()