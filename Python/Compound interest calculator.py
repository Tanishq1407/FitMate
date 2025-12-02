principle = 0
rate = 0
time = 0


while principle <= 0:
    principle=float(input("Enter a principle amount: "))
    if principle<=0:
        print("Please enter a valid principle amount")
while rate <= 0:
    rate=float(input("Enter rate of interest: "))
    if rate<=0:
        print("Please enter a valid rate of interest")
while time <= 0:
    time=int(input("Enter time period in years: "))
    if time<=0:
        print("Please enter a valid time period in years")

compound_interest = principle * pow((1+rate/100),time)
print(f"Total Balance after {time} years will be ${compound_interest:.3f}")