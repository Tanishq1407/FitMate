import requests
import json

# ------------------ CONFIG ------------------
API_KEY = "lLQv64ch8gBOeu3Kx97yKA==1kr9b7dfedaU6paw"
API_URL = "https://api.calorieninjas.com/v1/nutrition"

# ------------------ FUNCTIONS ------------------

def log_meal():
    print("\n🍽️ Log a Meal")
    food_query = input("Enter food item and quantity (e.g., 2 bananas or 1 plate rice): ")

    headers = {"X-Api-Key": API_KEY}
    response = requests.get(f"{API_URL}?query={food_query}", headers=headers)

    if response.status_code == 200:
        data = response.json()
        if data["items"]:
            total_calories = sum(item["calories"] for item in data["items"])
            food_name = data["items"][0]["name"]
            print(f"{food_name.title()} has approximately {total_calories:.2f} calories.")
            with open("meals.txt", "a") as file:
                file.write(f"{food_name},{total_calories:.2f}\n")
            print("✅ Meal logged successfully!\n")
        else:
            print("⚠️ No nutritional data found. Try another food.\n")
    else:
        print("❌ API error. Please try again later.\n")


def log_workout():
    print("\n💪 Log a Workout")
    workout = input("Enter workout type: ")
    duration = int(input("Enter duration (in minutes): "))
    with open("workouts.txt", "a") as file:
        file.write(f"{workout},{duration}\n")
    print("✅ Workout logged successfully!\n")


def log_water():
    print("\n💧 Log Water Intake")
    ml = int(input("Enter water intake in ml: "))
    with open("water.txt", "a") as file:
        file.write(f"{ml}\n")
    print("✅ Water intake logged!\n")


def calculate_bmr():
    print("\n🔥 Calculate Daily Calorie Needs (BMR/TDEE)")
    gender = input("Gender (M/F): ").lower()
    age = int(input("Age: "))
    height = float(input("Height (in cm): "))
    weight = float(input("Weight (in kg): "))

    if gender == 'm':
        bmr = 88.36 + (13.4 * weight) + (4.8 * height) - (5.7 * age)
    else:
        bmr = 447.6 + (9.2 * weight) + (3.1 * height) - (4.3 * age)

    print(f"Your BMR (calories needed at rest): {bmr:.2f}")

    print("\nActivity Levels:")
    print("1. Sedentary (little exercise)")
    print("2. Lightly active (1–3 days/week)")
    print("3. Moderately active (3–5 days/week)")
    print("4. Very active (6–7 days/week)")

    level = int(input("Choose your activity level (1–4): "))
    factors = {1: 1.2, 2: 1.375, 3: 1.55, 4: 1.725}
    tdee = bmr * factors.get(level, 1.2)

    print(f"Your Total Daily Energy Expenditure (TDEE): {tdee:.2f} calories/day\n")


def view_summary():
    print("\n📊 Daily Summary:")
    try:
        total_meal_calories = sum(float(line.split(",")[1]) for line in open("meals.txt"))
    except FileNotFoundError:
        total_meal_calories = 0

    try:
        total_workout_calories = sum(float(line.split(",")[2]) for line in open("workouts.txt"))
    except FileNotFoundError:
        total_workout_calories = 0

    try:
        total_water = sum(int(line.strip()) for line in open("water.txt"))
    except FileNotFoundError:
        total_water = 0

    print(f"Total Calories Consumed: {total_meal_calories:.2f}")
    print(f"Total Calories Burned: {total_workout_calories:.2f}")
    print(f"Net Calories: {total_meal_calories - total_workout_calories:.2f}")
    print(f"Total Water Intake: {total_water} glasses\n")


# ------------------ MAIN MENU ------------------

def main():
    print("===================================")
    print("     🩺 Welcome to FitMate 🩺     ")
    print("===================================")

    while True:
        print("\n1. Log Meal")
        print("2. Log Workout")
        print("3. Log Water Intake")
        print("4. Calculate Calorie Needs")
        print("5. View Summary")
        print("6. Exit")

        choice = input("Choose an option (1–6): ")

        if choice == '1':
            log_meal()
        elif choice == '2':
            log_workout()
        elif choice == '3':
            log_water()
        elif choice == '4':
            calculate_bmr()
        elif choice == '5':
            view_summary()
        elif choice == '6':
            print("\nThanks for using FitMate! Stay healthy ❤️")
            break
        else:
            print("❌ Invalid choice! Try again.\n")


# ------------------ RUN PROGRAM ------------------
if __name__ == "__main__":
    main()