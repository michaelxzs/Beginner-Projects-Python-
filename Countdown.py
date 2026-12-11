import time
import threading

stop_event = threading.Event()

def stopped():
    while not stop_event.is_set():
        if input().strip().lower() == "end":
            stop_event.set()
            break


while True:
    unit = input("Enter a unit of time (s, m, h) or 'exit' to quit: ").strip().lower()
    if unit == "exit":
        print("Exiting the program.")
        break
    if unit not in ["s", "m", "h"]:
        print("Invalid unit. Please enter 's' for seconds, 'm' for minutes, or 'h' for hours.")
        continue
    amount = int(input("Enter amount "))
    if unit == "s":
        amount = amount
    elif unit == "m":
        amount = amount * 60
    elif unit == "h":
        amount = amount * 3600

    stop_event.clear()
    threading.Thread(target=stopped, daemon=True).start()

    for i in range(amount, 0, -1):
        if stop_event.is_set():
            print("Timer Stopped")
            break
        seconds = i % 60
        minutes = (i // 60) % 60
        hours = (i // 3600) % 24
        print(f"\r{hours:02}:{minutes:02}:{seconds:02} | Type 'end' to stop ", end="", flush=True)
        time.sleep(1)
    else:
        stop_event.set()
        print("\nTime's up! Press Enter to continue")
        