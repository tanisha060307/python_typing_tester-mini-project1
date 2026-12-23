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
    print(f"{GREEN}{BOLD}Starting the typing test{RESET}")
    original = "Python is an interesting programming language."
    print(original)
    start_time = time.time()
    typed_text=input("Type the above sentence: ")
    
    end_time = time.time()
    print(f"{GREEN}{BOLD} TEST RESULTS: {RESET}")
    time_taken = end_time - start_time
    words_typed= len(typed_text.split())
    if time_taken>0:
        typing_speed = words_typed/time_taken * 60
    correct_chars =0
    for original_char, typed_char in zip(original, typed_text):
        if original_char == typed_char:
            correct_chars += 1
    accuracy = (correct_chars / len(original)) * 100
    error_count = len(original) - correct_chars
    print(f"{GREEN}{BOLD}Words typed: {words_typed}{RESET}")
    print(f"{GREEN}{BOLD}Time taken: {time_taken:.2f} seconds{RESET}")
    print(f"{GREEN}{BOLD}Typing speed: {typing_speed:.2f} WPM{RESET}")
    print(f"{GREEN}{BOLD}Accuracy: {accuracy:.2f}%{RESET}")
    print(f"{GREEN}{BOLD}Errors: {error_count}{RESET}")

elif choice == "2":
    print("Exiting the program")
    exit()
else:
    print(f"{RED}{BOLD}Invalid choice. Please enter 1 or 2.{RESET}")
