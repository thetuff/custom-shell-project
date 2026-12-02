from commands import help, exit

commands = {
    "help": help,
    "exit": exit
}

def dispatch(command):
    if command in commands:
        commands[command].execute()
    else:
        parts = command.split()
        print(f"Command: {parts[0]}")
        print(f"Arguments: {parts[1:]}")
        