#formula for celsius to fahrenheit F=(C9/5) + 32
#formula for fahrenheit to celsius C = F - 32 / (9/5)

def startup():
    while True:
        unit = input("Enter unit (C or F) (Type QUIT to stop) ").strip().upper()

        if unit == "QUIT":
            print("Goodbye!")
            break
        amount = float(input("Enter number "))

        if unit == "C":
            Fahrenheit = (amount * 9/5) + 32
            print(f"{amount}C converts to {Fahrenheit}F")
        if unit == "F":
            Celsius = (amount - 32) / (9/5)
            print(f"{amount}F converts to {Celsius}C")
startup()
