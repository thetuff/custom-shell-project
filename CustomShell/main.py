#run with: .\.venv\Scripts\python.exe main.py


commands = {
    "help": help,
    "exit": exit
}

from Core import dispatcher
from commands import help, exit
''
def mainloop():
    while True:
        user_input = input("Luuxt> ")

        if user_input:
            dispatcher.dispatch(user_input)



mainloop()