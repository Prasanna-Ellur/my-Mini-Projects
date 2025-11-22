# Expenser Tracker
expenses = []
print("Welcome to Expense Tracker : Think about money it not come easily ")
while True:
    print("\nOptions:")
    print("Menu:")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Edit Expense")
    print("4. Exit")
    choice = int(input("Choose an option (1-4): "))
    if choice==1:
        date=input("ENTER THE DATE ") 
        category=input("what type of expense ")
        description=input("Details ")
        amount=float(input("Enter the amount "))

        expense={
            "Date":date,
            "Category":category,
            "description":description,
            "amount":amount
        }
        expenses.append(expense)
        print("Expense added Successfully ")
    elif choice==2:
        if len(expenses)==0:
            print("No expenses added")
        else:
            print(expenses)
            count=1
            for each in expenses:
                count=count+1
                print(count)
    elif choice==3:
        if len(expenses)==0:
            print("There are no expenses recorded.\n")

        else:
            print("\nExisting Expenses:")
            for i, exp in enumerate(expenses):
                print(f"{i}. {exp}")

            index = int(input("Enter the number to edit: "))

            if index < 0 or index >= len(expenses):
                print("INVALID INDEX SELECTED")
            else:
                print("\nWhat do u want to edit ")
                print("1: Date")
                print("2: Category")
                print("3: Description")
                print("4: Amount")

                edit = int(input("Enter number to edit (1-4): "))

                if edit == 1:
                    expenses[index]["Date"] = input("Enter new Date: ")
                elif edit == 2:
                    expenses[index]["Category"] = input("Enter new Category: ")
                elif edit == 3:
                    expenses[index]["description"] = input("Enter new Description: ")
                elif edit == 4:
                    expenses[index]["amount"] = float(input("Enter new Amount: "))
                else:
                    print("Invalid option selected.")

                print("Expense updated successfully.")



                                    

    elif choice ==4:
        print("Thanks for using Expense tracker")
        break 
    else:
        print("Invalid number enter number in 1 to 4 ")