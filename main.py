import os
os.system("")
RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"
BOLD = "\033[1m"

print(f"{CYAN}{BOLD} Welcome to the {YELLOW} TYPING TESTER... {RESET}")
print(f"{GREEN}{BOLD} This is simply a typing testing project. This can calculate your typing speed.{RESET}")
print(f"{YELLOW}{BOLD}1. Start Typing Test{RESET}")
print(f"{YELLOW}{BOLD}2. Exit{RESET}")
choice = input("Enter your choice (1 or 2): ")
if choice == "1":
    print("Starting the typing test")
elif choice == "2":
    print("Exiting the program")
    exit()
else:
    print(f"{RED}{BOLD}Invalid choice. Please enter 1 or 2.{RESET}")
