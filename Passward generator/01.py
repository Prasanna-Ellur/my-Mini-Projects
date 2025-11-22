import random
import string
pass_len=15
CharValues= string.ascii_letters + string.digits + string.punctuation

password=""
for i in range(pass_len):
    password+=random.choice(CharValues)

print("your random pasword is ",password )    

    
