print("hello i am your ai asistant ! try saying something")


while True:
    message = input("you: ").lower()
    if "exit" in message:
        print("have a nice day goodbye")
        break
    elif "hello" in message:
        print("hiiiii how are you,,?")
    elif "how are you" in message:
        print("i am fine ! what about you ?")
    else:
        print("sorry can't recognize ")