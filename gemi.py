def greet():
    print("Hellooooooooo")

def name():
    print("i am an Ai assistant")

print("i'm ready to help you")

while True:
    message = input("you: ").lower()
    if message == "exit":
        print("have a nice day Good byeeeee !")
        break
    elif "who are you" in message:
        name()
    elif "hello" in message:
        greet()
    else:
        print("sorry didn't recognize")