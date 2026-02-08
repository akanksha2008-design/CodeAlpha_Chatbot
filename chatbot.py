import datetime

print("🤖 Chatbot: Hello! I am your chatbot.")
print("Type 'bye' to exit.\n")

user_name = ""

while True:
    user_input = input("You: ").lower()

    # Greeting
    if user_input == "hello" or user_input == "hi":
        print("Chatbot: Hi there!")

    # Asking name
    elif "my name is" in user_input:
        user_name = user_input.replace("my name is", "").strip()
        print(f"Chatbot: Nice to meet you, {user_name}!")

    # Remember name
    elif user_input == "who am i":
        if user_name:
            print(f"Chatbot: You are {user_name}")
        else:
            print("Chatbot: I don't know your name yet.")

    # How are you
    elif user_input == "how are you":
        print("Chatbot: I am fine, thanks!")

    # Bot name
    elif user_input == "your name":
        print("Chatbot: I am Python Chatbot.")

    # Time feature
    elif user_input == "time":
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Chatbot: Current time is", current_time)

    # Thanks reply
    elif user_input == "thanks" or user_input == "thank you":
        print("Chatbot: You're welcome 😊")

    # Help option
    elif user_input == "help":
        print("Chatbot: You can try saying:")
        print("hello, how are you, time, my name is ___, who am i, thanks, bye")

    # Exit
    elif user_input == "bye":
        print("Chatbot: Goodbye! Have a nice day 😊")
        break

    # Unknown input
    else:
        print("Chatbot: Sorry, I don't understand.")
