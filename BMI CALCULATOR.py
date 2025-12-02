def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100  # Convert height from centimeters to meters
    bmi = weight / (height_m ** 2)
    return bmi

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def weight_change_for_normal(weight, height_cm, bmi):
    height_m = height_cm / 100
    if bmi < 18.5:
        target_bmi = 18.5  # lower limit of normal BMI
        target_weight = target_bmi * (height_m ** 2)
        return target_weight - weight  # weight to gain
    elif bmi >= 25:
        target_bmi = 24.9  # upper limit of normal BMI
        target_weight = target_bmi * (height_m ** 2)
        return weight - target_weight  # weight to lose
    else:
        return 0  # no change needed if already normal weight

def main():
    try:
        height_cm = float(input("Enter your height in centimeters: "))
        weight = float(input("Enter your weight in kilograms: "))
        bmi = calculate_bmi(weight, height_cm)
        category = get_bmi_category(bmi)
        print(f"\nYour BMI is: {bmi:.2f}")
        print(f"Category: {category}")
        
        change = weight_change_for_normal(weight, height_cm, bmi)
        
        if category == "Underweight" and change > 0:
            print(f"To reach a normal weight, you need to gain approximately {change:.2f} kg.")
        elif category in ("Overweight", "Obese") and change > 0:
            print(f"To reach a normal weight, you need to lose approximately {change:.2f} kg.")
        else:
            print("You are in the normal weight range, so no weight change is needed.")
    except ValueError:
        print("Invalid input. Please enter numbers only.")

if __name__ == "__main__":
    main()