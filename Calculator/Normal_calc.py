history="history.txt"
def show_history():
    with open(history,"r") as file:
        lines=file.readlines()
        if len(lines)==0:
            print("No history saved ")

        else:
            print(lines)

def clear_history():
    with open(history,"w" ) as file:
        print("History Cleared ")

def save_history(equation,result):
    with open(history,"a") as file:
        file.write(equation +"=" + result +"\n")

        
def calculate(user_input):
    sp = user_input.split()
    if len(sp) != 3:
        print("Invalid Input Format. Use: number operator number (e.g., 12 + 5)")
        return
    if len(sp)!=3:
        print("Invalid Input")
    num1=float(sp[0])
    op=sp[1]   
    num2=float(sp[2])

    if op=="+":
        result=num1+num2

    elif op=="-":
        result=num1-num2
    elif op=="*":
        result=num1*num2
    elif op=="/":
        result=num1/num2 
    else:
        print("Invalid Input")
        return
    save_history(user_input, str(result))
    if int(result)==result:
        result=int(result)
    print("Result = ",result)


def main():
    print("MAST CALCULATOR ")
    print("Type history , clear ,exit")
    while True:
        user=input("Enter the your input what to perform \n").lower()
        if user =="exit":
            print("Good Bye ")
            break
        elif user=="history":
            show_history()
        elif user =="clear":
            clear_history()
        else:
            calculate(user) 

main()



