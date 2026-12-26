from core.command_handler import handle_command
from core.config import APP_NAME, WELCOME_MESSAGE, VERSION
from core.logger import get_logger


class Optimus:

    def __init__(self):
        self.name = APP_NAME
        self.logger = get_logger()

    def start(self):

        print(WELCOME_MESSAGE)

        self.logger.info("OPTIMUS started. Version: %s", VERSION)
        print(f"Version: {VERSION}")
        print(f"{self.name}: System initialized.")
        print("Type 'exit' to shut down OPTIMUS.\n")

        while True:

            try:
                user_input = input("You: ")

            except KeyboardInterrupt:
                print("\nOPTIMUS: Interrupted. Shutting down safely.")
                self.logger.info("OPTIMUS interrupted by user.")
                break

            response = handle_command(user_input)

            if response == "shutdown":
                print("OPTIMUS: Shutting down. Goodbye!")
                self.logger.info("OPTIMUS shut down.")
                break

            print(f"OPTIMUS: {response}")