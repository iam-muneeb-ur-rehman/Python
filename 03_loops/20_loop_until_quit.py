"""Keep handling commands until "quit" arrives."""

commands = iter(["start", "status", "quit", "never reached"])

while True:
    command = next(commands)
    if command == "quit":
        print("Bye!")
        break
    print("Running:", command)
