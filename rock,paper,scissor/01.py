import random
user_choice=input("enter your choice \nrock\npaper\nscissor\n")
p=["rock","paper","scissor"]
computer=random.choice(p)
if computer==user_choice:
    print("your game became TIE ")
elif  user_choice=="rock":
    if computer=="paper":
        print("computer won ")
    else:
        print("you won")    
elif user_choice=="paper":
    if computer=="rock":
        print("you won ")  
    else:
        print("computer won")          
elif user_choice=="scissor":        
    if computer=="rock":
        print("computer won ")
    else:
        print("you won")    
elif user_choice=="rock":   
    if computer=="scissor":
        print("you won ")
    else:
        print("computer won")    
elif user_choice=="paper":
    if computer=="scissor":
        print("computer won ")
    else:
        print("you won")
elif user_choice=="scissor":
    if computer=="paper":
        print("you won ")
    else:
        print("computer won")    
print(f"your choice={user_choice} and computer choice={computer}")            