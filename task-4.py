from functools import wraps

def input_error(func):
    """
    Декоратор обробки помилок вводу користувача."""
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError as e:
            # Витягаємо ім'я контакту якщо є
            key = str(e).strip("'")
            if key and key != 'None':
                return f"Contact '{key}' not found."
            return "Contact not found."
        except ValueError:
            # Повідомлення залежно від команди
            msg_map = {
                'add_contact': "Give me name and phone please.",
                'change_contact': "Give me name and new phone please to apply changes.",
            }
            return msg_map.get(func.__name__, "Give me correct values, please.")
        except IndexError:
            # Якщо бракує хоча б одного аргументу (наприклад, імені)
            return "Enter user name."
    return inner


def parse_input(user_input: str):
    """
    Розбиває введений рядок користувача на команду і аргументи.
    Повертає кортеж (command: str, args: list[str]).
    """
    user_input = user_input.strip()
    if not user_input:
        return "", []
    cmd, *args = user_input.split()
    return cmd.lower(), args


@input_error
def add_contact(args, contacts: dict) -> str:
    """add <username> <phone> — Add a new contact"""
    # Викликає ValueError, якщо аргументів ≠ 2
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts: dict) -> str:
    """change <username> <new_phone> — Update an existing contact's phone"""
    name, new_phone = args  # ValueError, якщо не 2
    # KeyError, якщо контакту немає
    contacts[name]  # перевірка існування
    contacts[name] = new_phone
    return "Contact updated."


@input_error
def show_phone(args, contacts: dict) -> str:
    """phone <username> — Show contact's phone number"""
    name = args[0]  # IndexError, якщо немає імені
    # KeyError, якщо контакту немає
    return contacts[name]


@input_error
def show_all(contacts: dict) -> str:
    """all — Show all saved contacts"""
    if not contacts:
        return "No contacts found."
    lines = [f"{name}: {phone}" for name, phone in contacts.items()]
    return "\n".join(lines)


def show_help(commands: dict) -> str:
    """help — Show available commands"""
    lines = ["Available commands:"]
    for cmd, func in commands.items():
        if func is None:
            # help обробляється окремо
            continue
        doc = func.__doc__.strip() if func.__doc__ else cmd
        lines.append(f"  {doc}")
    lines.append("  hello — Greet the bot")
    lines.append("  close / exit — Exit the bot")
    return "\n".join(lines)


def main():
    contacts: dict = {}

    # словник відповідності команд до функцій
    commands: dict = {
        "add": add_contact,
        "change": change_contact,
        "phone": show_phone,
        "all": show_all,
        "help": None,  # буде оброблено окремо
    }

    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "help":
            print(show_help(commands))
        elif command in commands:
            func = commands[command]
            if command in ("add", "change", "phone"):
                print(func(args, contacts))
            else:
                print(func(contacts))
        elif command == "":
            continue
        else:
            print("Invalid command. Type 'help' to see available commands.")


if __name__ == "__main__":
    main()
