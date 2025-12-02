print("***********Temperature Conversion***********")

unit = input("Enter the unit of temperature (C/F): ")
temp = float(input("Enter the temperature: "))

if unit == "C":
    temp=round((9*temp)/5+32,2)
    print(f"The temperature in fahrenheit is {temp}")
elif unit == "F":
    temp=round((temp-32)*5/9,2)
    print(f"The temperature in fahrenheit is {temp}")
else:
    print(f"{unit} is a invalid unit")

print("********************************************")