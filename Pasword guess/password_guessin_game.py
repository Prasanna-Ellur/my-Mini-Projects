import random
easy=fruits = [
    "Apple",
    "Banana",
    "Orange",
    "Mango",
    "Grapes",
    "Pineapple",
    "Strawberry",
    "Papaya",
    "Watermelon",
    "Kiwi"
]
medium=["python,bottle","monkey","planet","laptop"]
hard=["umbrella","computer","solar system","phone"]

print("Welcome to the Game ")
print("Choose a difficulty level")
level=input("Easy\nMedium\nHard\n").lower()


if level=="easy":
    secret=random.choice(easy)
elif level=="medium":
    secret=random.choice(medium)
elif level =="hard":
    secret=random.choice(hard)
else:
    print("Typo Error, Defaulting you to easy level")
    secret=random.choice(easy)    
    
attempts=0
while True:
    guess=input("Enter the guess\n")
    attempts+=1
    if guess==secret:
        print(f"You have Won in {attempts} attempts ")    
        break
    hint=""
    for i in range(len(secret)):
        if i<len(guess) and guess[i]==secret[i]:
            hint+=guess[i]
        else:
            hint+="_"    
    print("Hint",hint)

print("Game Over ")



