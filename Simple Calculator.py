import time

def startup():
    num1 = float(input("Enter First Number: "))
    while True:
        choose = input("Choose (+, -, *, /, =) (Or type QUIT to stop): ").strip().upper()
        
        if choose == "QUIT":
            print("BuhBye!")
            break

        if choose == "=":
            print(f"Final result: {num1}")
            print("Starting new calculation")
            num1 = float(input("Enter First Number: "))
            continue
        
        num2 = float(input("Enter Second Number: "))
        
        if choose == "+":
            num1 = num1 + num2
            print(f"Current total {num1}")
        elif choose == "-":
            num1 = num1 - num2
            print(f"Current total {num1}")
        elif choose == "*":
            num1 = num1 * num2
            print(f"Current total {num1}")
        elif choose == "/":
            num1 = num1 / num2
            print(f"Current total {num1}")
        else:
            print("No operator selected, try again")

        time.sleep(0.5) 

startup()



