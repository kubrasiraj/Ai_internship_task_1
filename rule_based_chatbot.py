print("=====================WELCOME TO MY RULE BASED AI CHATBOT==================")

print("🤖 NOVA: Hello! I am NOVA, your AI chatbot.")
print("🤖 NOVA: You can ask me basic questions.")
print("🤖 NOVA: Type 'bye', 'exit', or 'quit' to end the conversation. 👋")


nova_responses = {
    
    "hello": "🤖 NOVA: Hello! How can I help you? 😊",
    "hi": "🤖 NOVA: Hello! How can I help you? 😊",
    "hey": "🤖 NOVA: Hello! How can I help you? 😊",
    
   
    "how are you": "🤖 NOVA: I'm doing great! Thanks for asking. 😄",
    
    
    "what is your name": "🤖 NOVA: I am NOVA, a Rule-Based AI Chatbot. 🤖",
    "who are you": "🤖 NOVA: I am NOVA, a Rule-Based AI Chatbot. 🤖",
    
    
    "what can you do": "🤖 NOVA: I can answer basic questions and have a simple conversation. 💬",
    "help": "🤖 NOVA: I can answer basic questions and have a simple conversation. 💬",
    
    
    "what is ai": "🤖 NOVA: Artificial Intelligence is the ability of machines to perform tasks that normally require human intelligence. 🧠",
    "what is artificial intelligence": "🤖 NOVA: Artificial Intelligence is the ability of machines to perform tasks that normally require human intelligence. 🧠",
    
    
    "what is python": "🤖 NOVA: Python is a popular programming language used in web development, data science, AI, and automation. 🐍",
    "tell me about python": "🤖 NOVA: Python is a popular programming language used in web development, data science, AI, and automation. 🐍",
    
   
    "what is machine learning": "🤖 NOVA: Machine Learning is a branch of AI where computers learn patterns from data to make predictions or decisions. 📊",
    "define machine learning": "🤖 NOVA: Machine Learning is a branch of AI where computers learn patterns from data to make predictions or decisions. 📊",
    
    
    "what is fastapi": "🤖 NOVA: FastAPI is a modern Python framework used to build APIs quickly and efficiently. ⚡",
    "tell me about fastapi": "🤖 NOVA: FastAPI is a modern Python framework used to build APIs quickly and efficiently. ⚡",
    
   
    "thank you": "🤖 NOVA: You're welcome! 😊",
    "thanks": "🤖 NOVA: You're welcome! 😊",
    
   
    "good morning": "🤖 NOVA: Hello! Hope you're having a great day. 🌟",
    "good afternoon": "🤖 NOVA: Hello! Hope you're having a great day. 🌟",
    "good evening": "🤖 NOVA: Hello! Hope you're having a great day. 🌟"
}

# 2. Infinite Input Loop
while True:

    # usr input & Sanitization & Normalization (.lower() aur .strip())
    user_input = input("You: ").lower().strip()
    
    
    # 4. Exit command
    if user_input in ["bye", "exit", "quit"]:
        print("🤖 NOVA: Goodbye! Have a great day! 👋😊")
        break
        
    # 5. Atomic Lookup & Fallback Mechanism
    # .get() method ka use kiya hai jo O(1) efficiency deta hai
    reply = nova_responses.get(user_input, "🤖 NOVA: Hmm... I don't understand that yet. 🤔")
    
    print(reply)
