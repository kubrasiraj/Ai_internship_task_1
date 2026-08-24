print("=====================WELCOM TP MY RULE BASED AI CHATBOT==================")

print("🤖 NOVA: Hello! I am NOVA, your AI chatbot.")
print("🤖 NOVA: You can ask me basic questions.")
print("🤖 NOVA: Type 'bye', 'exit', or 'quit' to end the conversation. 👋")

while True:
    user_input = input("You: ").lower().strip()

    # Greetings
    if user_input in ["hello", "hi", "hey"]:
        print("🤖 NOVA: Hello! How can I help you? 😊")

    # General conversation
    elif user_input == "how are you":
        print("🤖 NOVA: I'm doing great! Thanks for asking. 😄")

    # Identity
    elif user_input in ["what is your name", "who are you"]:
        print("🤖 NOVA: I am NOVA, a Rule-Based AI Chatbot. 🤖")

    # Capabilities
    elif user_input in ["what can you do", "help"]:
        print("🤖 NOVA: I can answer basic questions and have a simple conversation. 💬")

    # AI
    elif user_input in ["what is ai", "what is artificial intelligence"]:
        print("🤖 NOVA: Artificial Intelligence is the ability of machines "
              "to perform tasks that normally require human intelligence. 🧠")

    # Python
    elif user_input in ["what is python", "tell me about python"]:
        print("🤖 NOVA: Python is a popular programming language used in "
              "web development, data science, AI, and automation. 🐍")

    # Machine Learning
    elif user_input in ["what is machine learning", "define machine learning"]:
        print("🤖 NOVA: Machine Learning is a branch of AI where computers "
              "learn patterns from data to make predictions or decisions. 📊")

    # FastAPI
    elif user_input in ["what is fastapi", "tell me about fastapi"]:
        print("🤖 NOVA: FastAPI is a modern Python framework used to "
              "build APIs quickly and efficiently. ⚡")

    # Thanks
    elif user_input in ["thank you", "thanks"]:
        print("🤖 NOVA: You're welcome! 😊")

    # Greetings based on time
    elif user_input in ["good morning", "good afternoon", "good evening"]:
        print("🤖 NOVA: Hello! Hope you're having a great day. 🌟")

    # Exit
    elif user_input in ["bye", "exit", "quit"]:
        print("🤖 NOVA: Goodbye! Have a great day! 👋😊")
        break

    # Unknown input
    else:
        print("🤖 NOVA: Hmm... I don't understand that yet. 🤔")