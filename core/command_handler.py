def handle_command(command):

    command = command.lower().strip()
    command = " ".join(command.split())

    if not command:
        return "Please enter a command."

    # Greeting commands
    greetings = ["hello", "hi", "hey", "hey optimus",
                 "hello optimus", "hi optimus"]

    if command in greetings:
        return "Hello! I am OPTIMUS. How can I help you?"

    # Identity
    elif command in ["who are you", "introduce yourself", "who are you optimus"]:
        return "I am OPTIMUS, your personal AI assistant."

    # Capabilities
    elif command in ["what can you do", "help", "commands"]:
        return """
Currently, I can:
1. Respond to greetings.
2. Introduce myself.
3. Explain my capabilities.
4. Shut down safely.

More capabilities are coming soon!
"""

    # Shutdown
    elif command in ["exit", "quit", "shutdown", "goodbye", "bye","stop"]:
        return "shutdown"

    # Unknown commands
    else:
        return f"I don't understand the command '{command}' yet."