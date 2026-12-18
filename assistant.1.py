print("hi i am your ai assistant ! try saying something")
message = input("you: ").lower()

if "hello" in message:
    print("ai assistant: hello ! how are you ?")
elif"how are you" in message:
    print("ai assistant: i am fine ! what about you ?")
else:
    print("ai assistant: sorry i didn't understand that !")