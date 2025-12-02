import tkinter as tk
from tkinter import messagebox, simpledialog
import requests

# ------------ CONFIG ------------
API_KEY = "lLQv64ch8gBOeu3Kx97yKA==1kr9b7dfedaU6paw"
API_URL = "https://api.calorieninjas.com/v1/nutrition"

# ------------ STATE ------------
meals = []        # {"item": str, "calories": float}
workouts = []     # {"activity": str, "duration": int, "calories": float}
water_intake = 0  # in ml
weight = height = age = None
gender = None

# ------------ FUNCTIONS ------------

def log_meal():
    global meals
    query = simpledialog.askstring(
        "Log Meal",
        "Enter food item & quantity (e.g., 2 bananas):"
    )
    if not query:
        return

    try:
        res = requests.get(
            API_URL,
            headers={"X-Api-Key": API_KEY},
            params={"query": query},
            timeout=8
        )
    except requests.exceptions.RequestException as e:
        messagebox.showerror("API Error", f"Network error: {e}")
        return

    if res.status_code != 200:
        messagebox.showerror("API Error", f"Status: {res.status_code}")
        return

    items = res.json().get("items", [])
    if not items:
        messagebox.showwarning("Not Found", "No nutrition data found.")
        return

    total_cal = sum(float(i.get("calories", 0)) for i in items)
    meals.append({"item": query, "calories": total_cal})
    messagebox.showinfo("Meal Logged", f"{query}\nCalories: {total_cal:.2f} kcal")


def log_workout():
    global workouts

    win = tk.Toplevel(root)
    win.title("Log Workout")
    win.geometry("320x180")
    win.resizable(False, False)
    win.transient(root)
    win.grab_set()

    tk.Label(win, text="Workout name:").grid(row=0, column=0, padx=10, pady=8, sticky="e")
    tk.Label(win, text="Duration (minutes):").grid(row=1, column=0, padx=10, pady=8, sticky="e")

    e_name = tk.Entry(win)
    e_time = tk.Entry(win)
    e_name.grid(row=0, column=1, padx=10, pady=8)
    e_time.grid(row=1, column=1, padx=10, pady=8)

    def save():
        name = e_name.get().strip()
        time = e_time.get().strip()

        if not name or not time:
            messagebox.showerror("Error", "Please enter both fields.")
            return
        try:
            duration = int(time)
        except ValueError:
            messagebox.showerror("Error", "Duration must be a number.")
            return
        if duration <= 0:
            messagebox.showerror("Error", "Duration must be positive.")
            return

        calories = duration * 5  # simple estimate
        workouts.append({"activity": name, "duration": duration, "calories": calories})
        messagebox.showinfo(
            "Workout Logged",
            f"{name} for {duration} min\n≈ {calories} kcal burned"
        )
        win.destroy()

    tk.Button(win, text="Save", width=10, command=save).grid(row=2, column=0, pady=12)
    tk.Button(win, text="Cancel", width=10, command=win.destroy).grid(row=2, column=1, pady=12)

    win.wait_window()


def log_water():
    global water_intake
    ml = simpledialog.askinteger("Water", "Enter water amount in ml (e.g., 250):")
    if not ml or ml <= 0:
        return
    water_intake += ml
    messagebox.showinfo("Water Logged", f"Added {ml} ml.\nTotal today: {water_intake} ml")


def set_user_info_modal():
    global weight, height, age, gender

    win = tk.Toplevel(root)
    win.title("Set User Info")
    win.geometry("320x210")
    win.resizable(False, False)
    win.transient(root)
    win.grab_set()

    tk.Label(win, text="Weight (kg):").grid(row=0, column=0, padx=10, pady=8, sticky="e")
    tk.Label(win, text="Height (cm):").grid(row=1, column=0, padx=10, pady=8, sticky="e")
    tk.Label(win, text="Age:").grid(row=2, column=0, padx=10, pady=8, sticky="e")
    tk.Label(win, text="Gender (male/female):").grid(row=3, column=0, padx=10, pady=8, sticky="e")

    e_w = tk.Entry(win); e_w.grid(row=0, column=1, padx=10, pady=8)
    e_h = tk.Entry(win); e_h.grid(row=1, column=1, padx=10, pady=8)
    e_a = tk.Entry(win); e_a.grid(row=2, column=1, padx=10, pady=8)
    e_g = tk.Entry(win); e_g.grid(row=3, column=1, padx=10, pady=8)

    # pre-fill existing values
    if weight is not None: e_w.insert(0, str(weight))
    if height is not None: e_h.insert(0, str(height))
    if age is not None: e_a.insert(0, str(age))
    if gender is not None: e_g.insert(0, gender)

    def save():
        global weight, height, age, gender
        try:
            w = float(e_w.get())
            h = float(e_h.get())
            a = int(e_a.get())
            g = e_g.get().strip().lower()
            if w <= 0 or h <= 0 or a <= 0:
                raise ValueError
            if g not in ("male", "female", "m", "f"):
                messagebox.showerror("Error", "Gender must be male or female.")
                return
            weight, height, age = w, h, a
            gender = "male" if g.startswith("m") else "female"
            messagebox.showinfo("Saved", "User info saved.")
            win.destroy()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers.")

    tk.Button(win, text="Save", width=10, command=save).grid(row=4, column=0, pady=10)
    tk.Button(win, text="Cancel", width=10, command=win.destroy).grid(row=4, column=1, pady=10)

    win.wait_window()


def calculate_bmr():
    if not all([weight, height, age, gender]):
        messagebox.showerror("Error", "Please set user info first.")
        return

    if gender.lower().startswith("m"):
        bmr = 88.36 + 13.4*weight + 4.8*height - 5.7*age
    else:
        bmr = 447.6 + 9.2*weight + 3.1*height - 4.3*age

    level = simpledialog.askinteger(
        "Activity Level",
        "Choose level:\n1 Sedentary\n2 Lightly active\n3 Moderately active\n4 Very active",
        minvalue=1, maxvalue=4
    )
    if not level:
        return

    factors = {1: 1.2, 2: 1.375, 3: 1.55, 4: 1.725}
    tdee = bmr * factors.get(level, 1.2)

    messagebox.showinfo(
        "BMR / TDEE",
        f"BMR: {bmr:.2f} kcal/day\nTDEE: {tdee:.2f} kcal/day"
    )


def show_summary():
    total_meal_cal = sum(m["calories"] for m in meals)
    total_work_cal = sum(w["calories"] for w in workouts)
    net = total_meal_cal - total_work_cal
    glasses = water_intake / 250
    msg = (
        f"Meals logged: {len(meals)}\n"
        f"Total eaten: {total_meal_cal:.2f} kcal\n\n"
        f"Workouts: {len(workouts)}\n"
        f"Calories burned: {total_work_cal:.2f} kcal\n\n"
        f"Net calories: {net:.2f} kcal\n\n"
        f"Water: {water_intake} ml (~{glasses:.1f} glasses)"
    )
    messagebox.showinfo("Daily Summary", msg)

# ------------ GUI SETUP ------------

root = tk.Tk()
root.title("FitMate - Health & Fitness Tracker")
root.geometry("420x460")
root.config(bg="#FAFAFA")

header = tk.Frame(root, bg="#FAFAFA")
header.pack(pady=14)
tk.Label(header, text="🏋️‍♂️ FitMate", font=("Segoe UI", 18, "bold"), bg="#FAFAFA").pack()
tk.Label(header, text="Personal Health & Fitness Tracker",
         font=("Segoe UI", 10), bg="#FAFAFA").pack()

btn_frame = tk.Frame(root, bg="#FAFAFA")
btn_frame.pack(pady=14)

btn_opts = {
    "width": 28,
    "height": 1,
    "bd": 2,
    "relief": "raised",
    "font": ("Segoe UI", 10, "bold")
}

tk.Button(btn_frame, text="👤 Set User Info", bg="#4CAF50", fg="white",
          command=set_user_info_modal, **btn_opts).pack(pady=6)
tk.Button(btn_frame, text="🍎 Log Meal", bg="#FF9800", fg="white",
          command=log_meal, **btn_opts).pack(pady=6)
tk.Button(btn_frame, text="💪 Log Workout", bg="#2196F3", fg="white",
          command=log_workout, **btn_opts).pack(pady=6)
tk.Button(btn_frame, text="💧 Log Water", bg="#03A9F4", fg="white",
          command=log_water, **btn_opts).pack(pady=6)
tk.Button(btn_frame, text="🔥 Calculate BMR/TDEE", bg="#9C27B0", fg="white",
          command=calculate_bmr, **btn_opts).pack(pady=6)
tk.Button(btn_frame, text="📊 View Summary", bg="#607D8B", fg="white",
          command=show_summary, **btn_opts).pack(pady=6)

tk.Label(root, text="Made with ❤️ by Team FitMate",
         font=("Segoe UI", 9), bg="#FAFAFA", fg="#444").pack(side="bottom", pady=12)

root.mainloop()