"""
============================================================
CodeAlpha Python Programming Internship
Task 4: Basic Chatbot
============================================================

Project: Professional Rule-Based Chatbot
Language: Python 3

Description:
    A console-based rule-driven chatbot that demonstrates
    functions, loops, conditional statements, dictionaries,
    string processing, basic calculations, session memory,
    conversation history, and error handling.

Author: Hadia Rashid
============================================================
"""

import random
from datetime import datetime


# ============================================================
# APPLICATION SETTINGS
# ============================================================

BOT_NAME = "Nova"
VERSION = "1.0"

EXIT_COMMANDS = {
    "bye",
    "exit",
    "quit",
    "goodbye",
}

GREETINGS = {
    "hello",
    "hi",
    "hey",
    "hii",
    "good morning",
    "good afternoon",
    "good evening",
}

GREETING_RESPONSES = [
    "Hello! It's great to meet you.",
    "Hi there! How can I help you today?",
    "Hey! I'm Nova. What would you like to talk about?",
    "Hello! I'm ready to chat.",
]

JOKES = [
    "Why did the programmer quit his job? Because he didn't get arrays!",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "What do you call a computer that sings? A-Dell!",
    "Why was the computer cold? It left its Windows open!",
]

MOTIVATION = [
    "Believe in yourself. Every expert was once a beginner.",
    "Small progress is still progress. Keep going!",
    "Don't be afraid of mistakes. They are part of learning.",
    "Consistency is more powerful than perfection.",
    "Keep learning, keep building, and keep improving!",
]

SUPPORTED_COMMANDS = {
    "help": "Show the available commands",
    "hello": "Start a conversation",
    "name": "Tell me your name",
    "time": "Show the current time",
    "date": "Show today's date",
    "joke": "Tell you a programming joke",
    "motivate": "Give you a motivational message",
    "calculate": "Perform a basic calculation",
    "history": "Show your conversation history",
    "about": "Show information about the chatbot",
    "clear": "Clear the conversation history",
    "bye": "Exit the chatbot",
}


# ============================================================
# DISPLAY FUNCTIONS
# ============================================================

def print_header():
    """Display the main chatbot header."""

    print("\n" + "=" * 60)
    print(f"{BOT_NAME.upper():^60}")
    print("Professional Rule-Based Python Chatbot".center(60))
    print("=" * 60)


def print_separator():
    """Display a visual separator."""

    print("-" * 60)


def show_welcome():
    """Display the welcome message and basic instructions."""

    print_header()

    print("\nBot: Hello! I'm Nova, your Python chatbot.")
    print("Bot: I can answer questions, perform calculations,")
    print("Bot: tell jokes, show the date and time, and more.")

    print_separator()

    print("Bot: Type 'help' to see all available commands.")
    print("Bot: Type 'bye' whenever you want to exit.")

    print_separator()


# ============================================================
# USER NAME FUNCTIONS
# ============================================================

def ask_user_name():
    """Ask the user for their name."""

    name = input("Bot: What is your name? ").strip()

    if not name:
        return "Friend"

    return name.title()


def personalized_greeting(name):
    """Display a personalized greeting."""

    print(f"\nBot: Nice to meet you, {name}!")
    print("Bot: I'll remember your name during this session.")


# ============================================================
# HELP SYSTEM
# ============================================================

def show_help():
    """Display all supported chatbot commands."""

    print("\nBot: Here are the commands I understand:\n")

    for command, description in SUPPORTED_COMMANDS.items():
        print(f"  {command:<12} - {description}")

    print("\nBot: You can also type normal phrases such as:")
    print("  • hello")
    print("  • how are you")
    print("  • who are you")
    print("  • what can you do")


# ============================================================
# DATE AND TIME FUNCTIONS
# ============================================================

def get_current_time():
    """Return the current local time."""

    return datetime.now().strftime("%I:%M:%S %p")


def get_current_date():
    """Return the current date in a readable format."""

    return datetime.now().strftime("%A, %d %B %Y")


def show_time():
    """Display the current time."""

    print(f"Bot: The current time is {get_current_time()}.")


def show_date():
    """Display today's date."""

    print(f"Bot: Today is {get_current_date()}.")


# ============================================================
# CALCULATOR
# ============================================================

def calculate_expression():
    """
    Perform basic arithmetic using a controlled set of
    mathematical operations.
    """

    print("\nBot: Calculator")
    print("Bot: Enter an expression such as:")
    print("      10 + 5")
    print("      20 - 8")
    print("      6 * 7")
    print("      100 / 4")

    expression = input("You: ").strip()

    allowed_characters = "0123456789+-*/(). "

    if not expression:
        print("Bot: You didn't enter an expression.")
        return

    if any(character not in allowed_characters
           for character in expression):
        print("Bot: I can only calculate basic arithmetic.")
        return

    try:
        result = eval(expression, {"__builtins__": None}, {})

        if isinstance(result, (int, float)):
            print(f"Bot: Result = {result}")
        else:
            print("Bot: That is not a valid calculation.")

    except ZeroDivisionError:
        print("Bot: You cannot divide by zero.")

    except (SyntaxError, TypeError, ValueError):
        print("Bot: I couldn't understand that calculation.")

    except Exception:
        print("Bot: Something went wrong with the calculation.")


# ============================================================
# CONVERSATION RESPONSES
# ============================================================

def get_basic_response(user_input, user_name):
    """
    Generate a response for common conversational inputs.

    Returns:
        str or None: A response if the input is recognized.
    """

    if user_input in GREETINGS:
        return random.choice(GREETING_RESPONSES)

    if user_input in {"how are you", "how are you doing"}:
        return "I'm doing great! Thanks for asking."

    if user_input in {"what is your name", "what's your name"}:
        return f"My name is {BOT_NAME}."

    if user_input in {"who are you", "tell me about yourself"}:
        return (
            f"I'm {BOT_NAME}, a rule-based chatbot built "
            "using Python."
        )

    if user_input in {"what can you do", "what do you do"}:
        return (
            "I can chat with you, remember your name, show the "
            "date and time, tell jokes, motivate you, perform "
            "basic calculations, and keep a session history."
        )

    if user_input in {"thank you", "thanks", "thank you so much"}:
        return "You're welcome! I'm happy to help."

    if user_input in {"good morning", "good afternoon", "good evening"}:
        return f"Good to see you, {user_name}!"

    if user_input in {"i am sad", "i'm sad", "feeling sad"}:
        return (
            "I'm sorry you're feeling that way. Take things "
            "one step at a time. You've got this!"
        )

    if user_input in {"i am happy", "i'm happy", "feeling happy"}:
        return "That's wonderful! Keep that positive energy going!"

    if user_input in {"are you real", "are you a human"}:
        return (
            "I'm not a human. I'm a Python-based rule-driven "
            "chatbot created to demonstrate programming concepts."
        )

    return None


# ============================================================
# SPECIAL FEATURES
# ============================================================

def tell_joke():
    """Display a random programming joke."""

    print(f"Bot: {random.choice(JOKES)}")


def give_motivation():
    """Display a random motivational message."""

    print(f"Bot: {random.choice(MOTIVATION)}")


def show_about():
    """Display chatbot information."""

    print("\n" + "=" * 60)
    print("ABOUT NOVA")
    print("=" * 60)

    print(f"Name       : {BOT_NAME}")
    print(f"Version    : {VERSION}")
    print("Type       : Rule-Based Chatbot")
    print("Language   : Python")
    print("Interface  : Console")
    print("Project    : CodeAlpha Python Internship - Task 4")

    print_separator()

    print("Main concepts demonstrated:")
    print("• Functions")
    print("• Loops")
    print("• Conditional statements")
    print("• Dictionaries")
    print("• Lists and sets")
    print("• String processing")
    print("• Exception handling")
    print("• Date and time")
    print("• Session memory")

    print("=" * 60)


# ============================================================
# CONVERSATION HISTORY
# ============================================================

def add_to_history(history, user_input, bot_response):
    """Store a user message and bot response."""

    history.append({
        "user": user_input,
        "bot": bot_response,
    })


def show_history(history):
    """Display the conversation history."""

    print("\n" + "=" * 60)
    print("CONVERSATION HISTORY")
    print("=" * 60)

    if not history:
        print("Bot: There is no conversation history yet.")
        return

    for index, conversation in enumerate(history, start=1):
        print(f"\n{index}. You: {conversation['user']}")
        print(f"   Bot: {conversation['bot']}")

    print("=" * 60)


def clear_history(history):
    """Clear all stored conversation history."""

    history.clear()
    print("Bot: Conversation history has been cleared.")


# ============================================================
# COMMAND PROCESSING
# ============================================================

def process_command(user_input, user_name, history):
    """
    Process special commands.

    Returns:
        bool: True if the main chatbot loop should continue.
    """

    if user_input == "help":
        show_help()
        return True

    if user_input == "time":
        show_time()
        add_to_history(
            history,
            user_input,
            f"The current time is {get_current_time()}."
        )
        return True

    if user_input == "date":
        show_date()
        add_to_history(
            history,
            user_input,
            f"Today is {get_current_date()}."
        )
        return True

    if user_input == "joke":
        response = random.choice(JOKES)
        print(f"Bot: {response}")
        add_to_history(history, user_input, response)
        return True

    if user_input == "motivate":
        response = random.choice(MOTIVATION)
        print(f"Bot: {response}")
        add_to_history(history, user_input, response)
        return True

    if user_input == "calculate":
        calculate_expression()
        return True

    if user_input == "history":
        show_history(history)
        return True

    if user_input == "clear":
        clear_history(history)
        return True

    if user_input == "about":
        show_about()
        return True

    if user_input in EXIT_COMMANDS:
        response = f"Goodbye, {user_name}! Thanks for chatting with me."
        print(f"Bot: {response}")
        add_to_history(history, user_input, response)
        return False

    return None


# ============================================================
# MAIN CHATBOT
# ============================================================

def chatbot():
    """Run the complete chatbot application."""

    show_welcome()

    user_name = ask_user_name()
    personalized_greeting(user_name)

    history = []

    while True:
        try:
            user_input = input(f"\n{user_name}: ").strip().lower()

        except KeyboardInterrupt:
            print("\n\nBot: Goodbye! Thanks for chatting.")
            break

        except EOFError:
            print("\n\nBot: Goodbye!")
            break

        if not user_input:
            print("Bot: Please enter something so I can respond.")
            continue

        # Check exit commands first.
        if user_input in EXIT_COMMANDS:
            response = f"Goodbye, {user_name}! Have a wonderful day."
            print(f"Bot: {response}")
            add_to_history(history, user_input, response)
            break

        # Process special commands.
        command_result = process_command(
            user_input,
            user_name,
            history
        )

        if command_result is True:
            continue

        # Process normal conversation.
        response = get_basic_response(
            user_input,
            user_name
        )

        if response is not None:
            print(f"Bot: {response}")
            add_to_history(history, user_input, response)
            continue

        # Default response.
        response = (
            "I'm not sure how to respond to that. "
            "Type 'help' to see what I can do."
        )

        print(f"Bot: {response}")
        add_to_history(history, user_input, response)


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":
    chatbot()