def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter user name."

    return inner


def parse_input(s:str):
    elements = s.split()
    first, *args = elements  # розпаковка списку, в змінній команд буде 1 елемент
    command = first.lower()
    return command, *args

@input_error
def add_contact(args, contacts:dict):
    name, number = args
    contacts[name] = number
    # print(contacts)
    return "Contact added."

@input_error
def change_contact(args, contacts):
    name, number = args
    if name in contacts.keys():
        contacts[name] = number
        message = "Contact updated."
    else:
        message = "Contact not found."
    # print(contacts)
    return message

@input_error
def show_phone(args, contacts):
    name = args[0]
    if name in contacts.keys():
         someones_phone = contacts.get(name)
    else:
         someones_phone = f"No {name} contact."
    return someones_phone

@input_error
def show_all(contacts):
    contacts_names = ""
    for name, number in contacts.items():
        contacts_names += f"{name}: {number}\n"
    if not contacts:
        contacts_names = "No contacts."
    return contacts_names

def main():
    print("Welcome to the assistant bot!")
    contacts = {}
    while True:
        s = input().strip()
        command, *args= parse_input(s)
        if command == "exit" or command == "close":
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")

main()