# Project 1: Rule-Based AI Chatbot
# DecodeLabs - Artificial Intelligence

print("=" * 45)
print("       WELCOME TO AI CHATBOT")
print("=" * 45)
print("Type 'bye' or 'exit' to end the conversation.")

# Knowledge Base: Predefined responses
responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi there! Nice to meet you.",
    "hey": "Hey! How are you doing?",
    "how are you": "I am doing great! Thanks for asking.",
    "what is your name": "I am a Rule-Based AI Chatbot.",
    "who created you": "I was created by an AI student.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "help": "Sure! You can ask me about AI or just say hello.",
    "thank you": "You're welcome!",
    "good morning": "Good morning! Have a great day.",
    "good night": "Good night! Take care."
}

# Continuous Input Loop
while True:

    # Take input from user
    user_input = input("\nYou: ")

    # Input Sanitization
    clean_input = user_input.lower().strip()

    # Exit Strategy
    if clean_input == "bye" or clean_input == "exit":
        print("Chatbot: Goodbye! Have a nice day!")
        break

    # Check predefined responses
    elif clean_input in responses:
        print("Chatbot:", responses.get(clean_input))

    # Default fallback response
    else:
        print("Chatbot: Sorry, I do not understand that.")

print("\nChatbot session ended.")