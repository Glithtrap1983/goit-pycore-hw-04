# def total_salary(path):
#     try:
#         total = 0
#         count = 0
#         with open(path, "r", encoding="utf-8") as file:
#             for line in file:
#                 parts = line.strip().split(",")
#                 if len(parts) != 2:
#                     continue
#                 _, salary = parts
#                 total += float(salary)
#                 count += 1
#         average = total / count if count else 0
#         return total, average
#     except FileNotFoundError:
#         print("File not found.")
#         return 0, 0
#     except ValueError:
#         print("Invalid data in file.")
#         return 0, 0


# def get_cats_info(path):
#     cats = []
#     try:
#         with open(path, "r", encoding="utf-8") as file:
#             for line in file:
#                 parts = line.strip().split(",")
#                 if len(parts) != 3:
#                     continue
#                 cat_id, name, age = parts
#                 cats.append({"id": cat_id, "name": name, "age": age})
#         return cats
#     except FileNotFoundError:
#         print("File not found.")
#         return []
#     except Exception as e:
#         print(f"Error reading file: {e}")
#         return []


# import sys
# from pathlib import Path
# from colorama import init, Fore, Style

# init(autoreset=True)

# def show_dir_structure(path, indent=0):
#     path = Path(path)
#     if not path.exists():
#         print("Path does not exist.")
#         return
#     for item in path.iterdir():
#         if item.is_dir():
#             print(" " * indent + Fore.BLUE + f"{item.name}/")
#             show_dir_structure(item, indent + 4)
#         else:
#             print(" " * indent + Fore.GREEN + item.name)

# if __name__ == "__main__":
#     if len(sys.argv) < 2:
#         print("Please provide a directory path.")
#     else:
#         show_dir_structure(sys.argv[1])


# def parse_input(user_input):
#     cmd, *args = user_input.split()
#     cmd = cmd.strip().lower()
#     return cmd, *args

# def add_contact(args, contacts):
#     if len(args) != 2:
#         return "Invalid arguments. Use: add name phone"
#     name, phone = args
#     contacts[name] = phone
#     return "Contact added."

# def change_contact(args, contacts):
#     if len(args) != 2:
#         return "Invalid arguments. Use: change name phone"
#     name, phone = args
#     if name in contacts:
#         contacts[name] = phone
#         return "Contact updated."
#     return "Contact not found."

# def show_phone(args, contacts):
#     if len(args) != 1:
#         return "Invalid arguments. Use: phone name"
#     name = args[0]
#     return contacts.get(name, "Contact not found.")

# def show_all(contacts):
#     if not contacts:
#         return "No contacts saved."
#     return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())

# def main():
#     contacts = {}
#     print("Welcome to the assistant bot!")
#     while True:
#         user_input = input("Enter a command: ")
#         if not user_input.strip():
#             continue
#         command, *args = parse_input(user_input)

#         if command in ["close", "exit"]:
#             print("Good bye!")
#             break
#         elif command == "hello":
#             print("How can I help you?")
#         elif command == "add":
#             print(add_contact(args, contacts))
#         elif command == "change":
#             print(change_contact(args, contacts))
#         elif command == "phone":
#             print(show_phone(args, contacts))
#         elif command == "all":
#             print(show_all(contacts))
#         else:
#             print("Invalid command.")

# if __name__ == "__main__":
#     main()
