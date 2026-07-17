print("===================================")
print("      RULE-BASED AI CHATBOT")
print("===================================")
print("Type 'exit' to end the chat.\n")

while True:
    user = input("You: ").lower().strip()

    if user == "hello" or user == "hi" or user == "hey":
        print("Bot: Hello! Welcome to DecodeLabs.")

    elif user == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user == "what is your name":
        print("Bot: My name is DecodeBot.")

    elif user == "who created you":
        print("Bot: I was created using Python and if-else statements.")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "what is machine learning":
        print("Bot: Machine Learning is a branch of AI where computers learn from data.")

    elif user == "python":
        print("Bot: Python is one of the most popular programming languages for AI.")

    elif user == "help":
        print("Bot: You can ask me:")
        print("- hello")
        print("- how are you")
        print("- what is your name")
        print("- who created you")
        print("- what is ai")
        print("- what is machine learning")
        print("- python")
        print("- bye")
        print("- exit")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")

    elif user == "exit":
        print("Bot: Chat ended. Thank you!")
        break

    else:
        print("Bot: Sorry, I don't understand that. Type 'help' for available commands.")