
print("Bot: Hello! I am a simple chatbot. Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    # Exit condition
    if user == "bye":
        print("Bot: Goodbye! Take care.")
        break

    # Greetings
    elif user in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you?")

    # Asking name
    elif "name" in user:
        print("Bot: I am a rule-based chatbot created in Python.")

    elif "who created" in user or "developer" in user:
        print("Bot: I was created by Arfat Sheikh.")

    elif "time" in user:
        print("Bot: I can't check time yet, but you can look at your clock :)")

    elif "how are you" in user:
        print("Bot: I am working fine. Thanks for asking!")

    elif "weather" in user:
        print("Bot: I can't check weather, but it looks fine to me!")

    else:
        print("Bot: Sorry, I don't understand that yet.")
