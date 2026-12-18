print("Hi! I'm One. Type something to me.")

message = input("You: ").lower()

if "hello" in message:
    print("One: Hello!")
elif "how are you" in message:
    print("One: I'm doing well!")
else:
    print("One: I'm still learning what to say.")