def calculate_bmr(gender, weight, height, age):
    if gender == "male":
        bmr = 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
    elif gender == "female":
        bmr = 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)
    else:
        print("Invalid gender input. Please enter 'male' or 'female'.")
        bmr = None
    return bmr

def calculate_tdee(bmr, activity_level):
    if activity_level == "sedentary":
        tdee = bmr * 1.2
    elif activity_level == "lightly active":
        tdee = bmr * 1.375
    elif activity_level == "moderately active":
        tdee = bmr * 1.55
    elif activity_level == "very active":
        tdee = bmr * 1.725
    else:
        print("Invalid activity level input. Please enter 'sedentary', 'lightly active', 'moderately active', or 'very active'.")
        tdee = None
    return tdee

gender = input("Enter your gender (male/female): ").strip().lower()
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in centimeters: "))
age = int(input("Enter your age in years: "))
activity_level = input("Enter your activity level (sedentary, lightly active, moderately active, very active): ").strip().lower()
goal = input("Enter your goal (lose weight, maintain weight, gain weight): ").strip().lower()
bmr = calculate_bmr(gender, weight, height, age)

if bmr is not None:
    tdee = calculate_tdee(bmr, activity_level)
    if tdee is not None:
        if goal == "lose weight":
            calorie_goal = tdee - 500
        elif goal == "maintain weight":
            calorie_goal = tdee
        elif goal == "gain weight":
            calorie_goal = tdee + 500
        else:
            print("Invalid goal input. Please enter 'lose weight', 'maintain weight', or 'gain weight'.")
            calorie_goal = None
        if calorie_goal is not None:
            print(f"Your BMR is: {bmr:.0f} calories/day")   
            print(f"Your TDEE is: {tdee:.0f} calories/day")
            print(f"your daily calorie goal to {goal} is: {calorie_goal:.0f} calories/day")
