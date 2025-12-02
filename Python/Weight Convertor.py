print("**************Weight calculator**************")
weight=float(input("Enter your weight: "))
unit=input("Enter the unit (K for kgs L for lbs): ")

if unit=="K":
    weight=round(weight*2.205,3)
    unit="lbs."
    print(f"Your weight in {unit} is {weight}")
elif unit=="L":
    weight=round(weight/2.205,3)
    unit="kgs."
    print(f"Your weight in {unit} is {weight}")
else:
    print("Enter valid weight or unit")
print("*********************************************")