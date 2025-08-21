#Program to simulate Simple Reflex Agent for detecting source of water leakage in a house.

def detect_leak(hall, kitchen, bathroom, window, raining):
    print("\n--- Water Leakage Detection Report ---")
    
    if hall == "wet":
        if kitchen == "dry":
            print("Leak detected in: Bathroom")
        elif bathroom == "dry":
            print("Leak detected in: Kitchen")
        else:
            print("Leak detected in: Hall or other area")
    else:
        print("No internal leak detected based on hall condition.")
    
    if window == "closed" or raining == "no":
        print("Confirmed: Water is NOT from outside.")
    else:
        print("Possibility: Water might be from outside.")

    if (window == "closed" or raining == "no") and kitchen == "wet" and bathroom == "dry":
        print("Final Decision: Leak is in Kitchen")

hall = input("Is the hall wet or dry? ").strip().lower()
kitchen = input("Is the kitchen wet or dry? ").strip().lower()
bathroom = input("Is the bathroom wet or dry? ").strip().lower()
window = input("Is the window open or closed? ").strip().lower()
raining = input("Is it raining? (yes/no) ").strip().lower()

detect_leak(hall, kitchen, bathroom, window, raining)

