try:
    weight = float(input("Enter your weight in kilograms: "))
    height = float(input("Enter your height in meters: "))
    if weight <= 0 or height <= 0:
        print("Weight and height must be positive numbers.")
    else:
        bmi = weight / (height * height)
        print("Your BMI is:", round(bmi, 2))
        if bmi < 18.5:
            print("Category: Underweight")
        elif bmi < 25:
            print("Category: Normal Weight")
        elif bmi < 30:
            print("Category: Overweight")
        else:
            print("Category: Obese")
except ValueError:
    print("Please enter numbers only.")