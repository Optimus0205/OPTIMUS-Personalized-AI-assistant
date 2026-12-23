from core.command_handler import handle_command
from core.config import APP_NAME, WELCOME_MESSAGE


class Optimus:

    def __init__(self):
        self.name = APP_NAME

    def start(self):

        print(WELCOME_MESSAGE)

        print(f"{self.name}: System initialized.")
        print("Type 'exit' to shut down OPTIMUS.\n")

        while True:

            user_input = input("You: ")

            response = handle_command(user_input)

            if response == "shutdown":
                print("OPTIMUS: Shutting down. Goodbye!")
                break

            print(f"OPTIMUS: {response}")