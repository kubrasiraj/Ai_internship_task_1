# Rule-Based AI Chatbot

A simple rule-based AI chatbot built with Python as part of my Artificial Intelligence internship.

The chatbot is called **NOVA** and uses predefined responses stored in a Python dictionary. It takes user input, normalizes it, checks the input against the available responses, and returns the appropriate reply.

## About the Project

This project focuses on the fundamentals of rule-based artificial intelligence, including:

* User input handling
* Input normalization
* Dictionary-based response mapping
* Conditional logic
* Continuous interaction using a while loop
* Exit command handling
* Fallback responses for unknown inputs

The chatbot does not use Machine Learning or Deep Learning. Its responses are based on predefined rules.

## Features

* Handles common greetings such as `hello`, `hi`, and `hey`
* Responds to basic conversational questions
* Provides basic information about Artificial Intelligence
* Provides basic information about Python
* Provides basic information about Machine Learning
* Provides basic information about FastAPI
* Handles `thank you` and `thanks`
* Handles `good morning`, `good afternoon`, and `good evening`
* Supports `bye`, `exit`, and `quit` commands
* Provides a fallback response when the input is not recognized
* Uses `.lower()` and `.strip()` to normalize user input
* Uses a dictionary and `.get()` for response lookup

## Technologies Used

* Python
* Dictionaries
* If-Else Logic
* While Loop
* User Input Handling
* String Methods

## How It Works

The chatbot follows a simple flow:

```text
User Input
    ↓
Convert input to lowercase
    ↓
Remove extra spaces
    ↓
Check for exit command
    ↓
Search input in NOVA's response dictionary
    ↓
Return matching response
    ↓
If no match is found, return fallback response
    ↓
Continue conversation
```

## Example Conversation

```text
=====================WELCOME TO MY RULE BASED AI CHATBOT==================

NOVA: Hello! I am NOVA, your AI chatbot.
NOVA: You can ask me basic questions.
NOVA: Type 'bye', 'exit', or 'quit' to end the conversation.

You: hello
NOVA: Hello! How can I help you?

You: what is artificial intelligence
NOVA: Artificial Intelligence is the ability of machines to perform tasks that normally require human intelligence.


You: bye
NOVA: Goodbye! Have a great day!
```

## How to Run

Make sure Python is installed on your system.

Run the chatbot using:

```bash
python chatbot_basic.py
```

Then enter your questions in the terminal.

To end the conversation, type:

```text
bye
```

or

```text
exit
```

or

```text
quit
```

## Project Structure

```text
Ai_internship_task_1/
│
├── chatbot_basic.py
└── README.md
```

## What I Learned

Through this project, I practiced:

* Building a simple rule-based chatbot
* Working with Python dictionaries
* Handling and normalizing user input
* Using loops for continuous interaction
* Using conditional logic for decision making
* Handling unknown inputs with a fallback response
* Organizing predefined chatbot responses



## Internship Project

**Project 1: Rule-Based AI Chatbot**

This project was completed as part of an Artificial Intelligence internship to practice basic AI concepts, control flow, and rule-based decision making.
