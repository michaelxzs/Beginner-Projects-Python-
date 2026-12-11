def startup():
    while True:
        weight = input("Enter your weight (type quit to stop): ").strip().lower()

        if weight == "quit":
            print("Goodbye!")
            break

        unit = input("kg or lb: ").strip().lower()
        weight = float(weight)

        if unit == "kg":
            weight = round(weight * 2.205, 2)
            print(f"Your weight is {weight} lbs")
            
        elif unit == "lb":
            weight = round(weight / 2.205, 2)
            print(f"Your weight is {weight} kg")
            
        else:
            print(f"unit {unit} was invalid")
            
startup()
