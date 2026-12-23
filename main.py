
import os
import time
import random

os.system("")

RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"
BOLD = "\033[1m"

paragraphs = [
    "Modern computers have transformed human civilization from massive room-sized machines into sleek portable devices. At the core of every system lies a seamless partnership between physical hardware and sophisticated software that translates human instructions into binary code. Consequently, computing technology has become an indispensable pillar of contemporary education, commerce, and daily communication.",
    "Computer architecture relies heavily on the Von Neumann model to store both data and instructions in fast memory. Inside the central processing unit, the control unit fetches and decodes each instruction while the arithmetic logic unit executes calculations. This rapid fetch-decode-execute cycle repeats millions of times per millisecond to deliver smooth system responsiveness.",
    "Operating systems like Windows, macOS, and Linux act as the essential bridge between physical hardware and user-facing applications. They manage vital system resources by allocating processor time, organizing file systems, and enforcing strict security permissions. Through specialized device drivers, the operating system ensures that keyboards, monitors, and network adapters work together harmoniously.",
    "Computer networking and the global internet have dramatically expanded the capabilities of standalone machines by connecting billions of devices. Standardized protocols like TCP/IP break digital data into tiny packets, route them across cables and wireless signals, and reassemble them at their destination. This interconnected infrastructure powers everything from video conferencing and cloud storage to global financial markets.",
    "Cybersecurity has become a critical priority as individuals and organizations store sensitive personal and financial records online. Security specialists use encryption algorithms, firewalls, and multi-factor authentication to block phishing attempts and ransomware attacks. Ethical hackers also test software vulnerabilities continuously to patch weaknesses before malicious actors can exploit them.",
    "Artificial intelligence and machine learning represent the cutting edge of modern computer science by learning patterns directly from massive datasets. Powered by specialized parallel processors, neural networks can recognize human speech, translate languages in real time, and generate software code. As these models continue to evolve, they automate repetitive workflows across nearly every major industry.",
    "Software engineering encompasses the structured methods and collaborative workflows used to design, build, and maintain reliable applications. Developers write readable source code in languages like Python and Java, which compilers or interpreters translate into machine-executable instructions. To manage large projects safely, teams rely on version control systems like Git and automated testing pipelines.",
    "Data storage technologies have shifted dramatically from spinning magnetic hard drives to ultra-fast solid-state drives based on NAND flash memory. Because solid-state drives have no moving mechanical parts, they offer superior durability, higher speeds, and lower power consumption. At the enterprise level, cloud data centers replicate petabytes of information globally to guarantee instant availability.",
    "Graphics processing units were originally created to render three-dimensional visuals in video games but have evolved into versatile parallel computing engines. Unlike a standard processor with a few powerful cores, a graphics card contains thousands of smaller cores capable of simultaneous calculations. As a result, GPUs are vital for virtual reality, climate modeling, and training deep learning models.",
    "The future of computing is rapidly advancing toward revolutionary technologies like quantum computing and edge computing beyond traditional silicon chips. Quantum computers use qubits to solve complex cryptography problems exponentially faster, while edge computing processes data directly on smart sensors to reduce latency. Together, these innovations are paving the way for autonomous vehicles, smart cities, and responsive industrial automation."
]

while True:

    print(f"{CYAN}{BOLD} Welcome to the {YELLOW} TYPING TESTER... {RESET}")
    print(f"{GREEN}{BOLD} This is simply a typing testing project. This can calculate your typing speed.{RESET}")
    print(f"{YELLOW}{BOLD}1. Start Typing Test{RESET}")
    print(f"{YELLOW}{BOLD}2. Exit{RESET}")

    choice = input("Enter your choice (1 or 2): ")

    while choice not in ["1", "2"]:
        print(f"{RED}{BOLD}Invalid choice. Please enter 1 or 2.{RESET}")
        choice = input("Enter your choice (1 or 2): ")

    if choice == "2":
        print("Exiting the program.")
        break

    elif choice == "1":

        play_again = "y"

        while play_again == "y":

            print(f"{GREEN}{BOLD}Starting the typing test{RESET}")

            original = random.choice(paragraphs)
            print(original)

            start_time = time.time()
            typed_text = input("Type the above sentence: ")
            end_time = time.time()

            time_taken = end_time - start_time
            words_typed = len(typed_text.split())

            if time_taken > 0:
                typing_speed = words_typed / time_taken * 60
            else:
                typing_speed = 0

            correct_chars = 0

            for original_char, typed_char in zip(original, typed_text):
                if original_char == typed_char:
                    correct_chars += 1

            accuracy = (correct_chars / len(original)) * 100
            error_count = len(original) - correct_chars

            print(f"\n{GREEN}{BOLD}========== TEST RESULTS =========={RESET}")
            print(f"{GREEN}{BOLD}Words typed: {words_typed}{RESET}")
            print(f"{GREEN}{BOLD}Time taken: {time_taken:.2f} seconds{RESET}")
            print(f"{GREEN}{BOLD}Typing speed: {typing_speed:.2f} WPM{RESET}")
            print(f"{GREEN}{BOLD}Accuracy: {accuracy:.2f}%{RESET}")
            print(f"{GREEN}{BOLD}Errors: {error_count}{RESET}")

            play_again = input(
                f"{YELLOW}{BOLD}Do you want to play again? (y/n): {RESET}"
            ).lower()

            while play_again not in ["y", "n"]:
                print(f"{RED}{BOLD}Invalid input. Please enter 'y' or 'n'.{RESET}")
                play_again = input("Try again (y/n): ").lower()

        print(f"{CYAN}Returning to main menu...{RESET}")
