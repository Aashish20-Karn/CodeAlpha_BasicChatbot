
def chatbot():
    print("=" * 40)
    print("       WELCOME TO MY CHATBOT")
    print("=" * 40)

    name = input("Bot: May I know your name? ")
    print("Bot: Nice to meet you,", name + "!")

    print("\nBot: How can I help you today?")
    print("Bot: Type 'help' to see available commands.")
    print("Bot: Type 'bye' to exit.\n")

    responses = {
        "hello": "Hello! How can I help you?",
        "hi": "Hi! Welcome to my chatbot.",
        "good morning": "Good morning! Have a great day.",
        "good evening": "Good evening! How are you?",
        "how are you": "I am fine, thank you!",
        "your name": "I am CodeAlpha Chatbot.",
        "what can you do": "I can answer basic questions.",
        "thank you": "You are most welcome!",
        "thanks": "Happy to help you!",
        "who created you": "I was created using Python.",
        "what is python": "Python is a programming language.",
        "bye": "Goodbye! Have a wonderful day."
    }

    while True:
        user = input(name + ": ").strip().lower()

        if user == "bye":
            print("Bot:", responses["bye"])
            break

        elif user == "help":
            print("\nBot: Available commands:")
            for command in responses:
                print("-", command)
            print()

        elif user in responses:
            print("Bot:", responses[user])

        else:
            print("Bot: Sorry, I don't understand that.")
            print("Bot: Type 'help' to see available commands.")

    print("\nThank you for using CodeAlpha Chatbot!")


chatbot()
