from os import system
system('cls')

# ANSI krāsu kodi
RESET = '\033[0m'
RED = '\033[91m'
CYAN = '\033[96m'

# while True:
#     try:
#         num = int(input("Please enter an integer: "))
#         break  # Exit the loop if conversion succeeds
#     except ValueError:
#         print("That's not a valid integer. Please try again.")

# print(f"You entered: {num}")

while True:
    try:
        num_keywords = int(input("Cik atslēgvārdus izvadīt par tekstu? "))
        if num_keywords <= 0:
            print(f"{RED}Lūdzu ievadi pozitīvu veselu skaitli.{RESET}\n")
            continue
        else:
            break        
    except ValueError:
        print(f"{RED}Lūdzu ievadi derīgu pozitīvu veselu skaitli: {RESET}\n")