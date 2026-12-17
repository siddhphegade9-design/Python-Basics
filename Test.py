# Assignment 8: Daily Activity Tracker (calories, expenses, screen time)

print("===== DAILY ACTIVITY TRACKER =====")
name = input("Enter your name: ")

# ---------- Calorie intake ----------
n_meals = int(input("How many meals/snacks did you have today? "))
total_calories = 0.0
for i in range(1, n_meals + 1):
    cal = float(input("  Calories in item " + str(i) + ": "))
    total_calories = total_calories + cal
avg_calories = total_calories / n_meals

# ---------- Expenses ----------
n_exp = int(input("How many expenses did you have today? "))
total_expense = 0.0
for i in range(1, n_exp + 1):
    amt = float(input("  Amount spent on expense " + str(i) + " (Rs.): "))
    total_expense = total_expense + amt
avg_expense = total_expense / n_exp

# ---------- Screen time ----------
n_sessions = int(input("How many screen-time sessions today? "))
total_minutes = 0
for i in range(1, n_sessions + 1):
    h = int(input("  Session " + str(i) + " - hours: "))
    m = int(input("  Session " + str(i) + " - minutes: "))
    total_minutes = total_minutes + (h * 60 + m)   # convert to minutes
hours = total_minutes // 60      # whole hours
minutes = total_minutes % 60     # remaining minutes

# ---------- Summary ----------
print("\n========== DAILY SUMMARY for", name, "==========")
print("Total calorie intake   :", total_calories, "kcal")
print("Average per item       :", round(avg_calories, 2), "kcal")
print("Total expenses         : Rs.", total_expense)
print("Average per expense    : Rs.", round(avg_expense, 2))
print("Total screen time      :", total_minutes, "minutes (", hours, "hr", minutes, "min )")

if total_calories > 2500:
    print("Remark (calories)      : High calorie intake today!")
else:
    print("Remark (calories)      : Calorie intake is within limit.")
if total_minutes > 300:
    print("Remark (screen time)   : Screen time is more than 5 hours. Try to reduce it.")
else:
    print("Remark (screen time)   : Screen time is under control.")