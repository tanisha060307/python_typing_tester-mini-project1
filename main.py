import os
import time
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
    print("Python is an interesting programming language.")
    typed_text=input("Type the above sentence")
    start_time = time.time()
    end_time = time.time()
    time_taken = end_time - start_time
    print(f"{GREEN}{BOLD}Time taken: {time_taken:.2f} seconds{RESET}")
elif choice == "2":
    print("Exiting the program")
    exit()
else:
    print(f"{RED}{BOLD}Invalid choice. Please enter 1 or 2.{RESET}")
