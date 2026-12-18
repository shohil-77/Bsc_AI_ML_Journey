def greet():
    print("Hellooooooooo")

def name():
    print("i am an Ai assistant")

def check_time():
    print("Time is 9:48 PM :")

print("i'm ready to help you")

while True:
    message = input("you: ").lower()
    if message == "exit":
        print("have a nice day Good byeeeee !")
        break
    elif "hello" in message:
        greet()
    elif "who are you" in message:
        name()
    elif "time" in message:
        check_time()
    else:
        print("sorry can't recognize")
    

