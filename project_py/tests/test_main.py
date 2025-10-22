from src.main import get_formated

print("enter 'q' to quit")
while True:
    first_name = input("first name: ")
    if first_name == "q":
        break
    last_name = input("last name: ")
    if last_name == "q":
        break
    formated = get_formated(first_name, last_name)
    print(f"\t{formated}")



