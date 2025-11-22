total_rent=float(input("Enter the PG total rent "))
food=float(input("enter the amount spent on food "))
electricity=float(input("enter the total units consumed "))
charge_per_unit=float(input("enter the charge per unit "))
persons=int(input("enter the number of persons livong in PG "))
total_bill=electricity*charge_per_unit


each_pay=(total_rent+food+total_bill)/persons
print("single person should pay:",each_pay)