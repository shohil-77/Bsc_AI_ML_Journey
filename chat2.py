def greet():
    print("One: Hello!")

def introduce():
    print("One: My name is One.")

print("One: I'm ready.")

while True:
    message = input("You: ").lower()

    if message == "exit":
        print("One: Goodbye!")
        break

    elif "hello" in message:
        greet()

    elif "your name" in message:
        introduce()

    else:
        print("One: I don't understand yet.")