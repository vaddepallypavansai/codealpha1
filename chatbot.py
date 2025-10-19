# Task 4: Basic Chatbot

def chatbot():
    print("🤖 Chatbot: Hi! I'm your friendly chatbot. Type 'bye' to end the chat.")
    
    while True:
        user_input = input("You: ").lower()  # take input from user and make it lowercase

        if user_input in ["hi", "hello"]:
            print("🤖 Chatbot: Hello! How are you?")
        
        elif user_input in ["how are you", "how are you doing"]:
            print("🤖 Chatbot: I'm just a program, but I'm doing great! 😄")
        
        elif user_input in ["what is your name", "who are you"]:
            print("🤖 Chatbot: I'm CodeAlpha Chatbot created in Python.")
        
        elif user_input in ["bye", "exit", "quit"]:
            print("🤖 Chatbot: Goodbye! Have a nice day 👋")
            break  # stop the loop
        
        else:
            print("🤖 Chatbot: Sorry, I didn't understand that.")

# Run the chatbot
chatbot()
