def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

def health_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obesity"

try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in meters: "))
    bmi = calculate_bmi(weight, height)
    status = health_status(bmi)

    print(f"\nYour BMI is: {bmi:.2f}")
    print(f"Health Status: {status}")
except:
    print("Please enter valid numbers for weight and height.")
