"""
RuleBot - Rule Based AI Chatbot
A command-line chatbot built with Python using only rule-based logic.
No AI APIs, ML libraries, NLP, or external frameworks allowed.

Author: DecodeLabs AI Intern
Project: Project 1 - RuleBot
Date: August 2026
"""

from datetime import datetime
import re


def normalize_user_input(user_input):
    """Normalize user input for simple rule-based matching."""
    normalized = user_input.lower().strip()
    normalized = normalized.replace("’", "'")
    normalized = normalized.replace("'", "")
    normalized = re.sub(r"[^a-z0-9\s]+", " ", normalized)
    normalized = re.sub(r"\s+", " ", normalized)
    return normalized.strip()


def matches_any_intent(user_input, candidates):
    """Return True when the normalized input exactly matches one of the candidates."""
    normalized_input = normalize_user_input(user_input)
    return normalized_input in candidates


GREETING_PHRASES = {
    "hi",
    "hi there",
    "hello",
    "hello there",
    "hey",
    "hey there",
    "good morning",
    "good afternoon",
    "good evening",
}

IDENTITY_PHRASES = {
    "who are you",
    "what are you",
    "your name",
    "what is your name",
    "whats your name",
}

CAPABILITY_PHRASES = {
    "what can you do",
    "your features",
    "how can you help me",
}

WELLBEING_PHRASES = {
    "how are you",
    "how are you doing",
    "are you okay",
}

TIME_PHRASES = {
    "time",
    "what time is it",
    "current time",
    "tell me the time",
}

DATE_PHRASES = {
    "date",
    "todays date",
    "what is the date",
    "what day is it",
}

JOKE_PHRASES = {
    "joke",
    "tell me a joke",
    "make me laugh",
    "funny joke",
}

MOTIVATION_PHRASES = {
    "motivate me",
    "motivation",
    "give me motivation",
    "inspire me",
    "motivational quote",
    "quote",
}

PYTHON_PHRASES = {
    "python",
    "what is python",
    "learn python",
    "python language",
}

AI_PHRASES = {
    "ai",
    "what is ai",
    "artificial intelligence",
    "what is artificial intelligence",
}

THANKS_PHRASES = {
    "thanks",
    "thank you",
    "thx",
    "appreciate it",
}

EXIT_PHRASES = {
    "bye",
    "goodbye",
    "exit",
    "quit",
    "stop",
    "see you",
}


# ============================================================================
# GREETING RESPONSES
# ============================================================================

def handle_greeting(user_input):
    """
    Check if user input is a greeting and return appropriate response.
    Handles: hi, hello, hey, good morning, good afternoon, good evening
    """
    if matches_any_intent(user_input, {"hi", "hi there"}):
        return "👋 Hi — great to meet you! How can I help you today? (Type 'help' for examples.)"
    elif matches_any_intent(user_input, {"hello", "hello there"}):
        return "👋 Hello! Welcome to RuleBot. How can I assist you today? If you're not sure, try 'help'."
    elif matches_any_intent(user_input, {"hey", "hey there"}):
        return "👋 Hey! Nice to meet you — what would you like help with today?"
    elif matches_any_intent(user_input, {"good morning"}):
        return "🌅 Good morning! I hope your day starts off well. How can I help?"
    elif matches_any_intent(user_input, {"good afternoon"}):
        return "☀️ Good afternoon! How's your day going so far? Need any assistance?"
    elif matches_any_intent(user_input, {"good evening"}):
        return "🌙 Good evening! Nice to see you — is there something I can help you with?"
    else:
        return None


# ============================================================================
# IDENTITY QUESTIONS
# ============================================================================

def handle_identity_question(user_input):
    """
    Handle questions like: who are you, what's your name, what can you do
    """
    if matches_any_intent(user_input, {"who are you", "what are you"}):
        return (
            "🤖 I'm RuleBot — a simple, rule-based chatbot written in Python. "
            "I follow fixed rules to respond and can help with basic info, date/time, jokes, and more."
        )
    elif matches_any_intent(user_input, {"your name", "what is your name", "whats your name"}):
        return "🤖 I'm called RuleBot. Nice to meet you!"
    elif matches_any_intent(user_input, CAPABILITY_PHRASES):
        return (
            "🎯 I can:\n"
            "  • Greet and chat with you\n"
            "  • Show the current date, time, and weekday\n"
            "  • Share simple programming jokes and motivational quotes\n"
            "  • Explain basic topics like AI and Python\n"
            "If you're unsure, type 'help' to see all commands and examples."
        )
    else:
        return None


def handle_wellbeing_question(user_input):
    """Handle wellbeing / courtesy questions."""
    if matches_any_intent(user_input, WELLBEING_PHRASES):
        return "😊 I'm doing well, thank you for asking! I'm ready to help with anything RuleBot can do."
    return None


# ============================================================================
# TIME AND DATE FUNCTIONS
# ============================================================================

def show_current_date():
    """Display the current date in a friendly format."""
    current_date = datetime.now().strftime("%A, %B %d, %Y")
    return f"📅 Today's date is {current_date}."


def show_current_time():
    """Display the current time in a friendly format."""
    current_time = datetime.now().strftime("%I:%M %p")
    return f"⏰ The current time is {current_time}."


def show_current_weekday():
    """Display the current day of the week."""
    weekday = datetime.now().strftime("%A")
    return f"📆 It's {weekday} today."


# ============================================================================
# JOKES
# ============================================================================

def tell_joke():
    """Tell a programming joke."""
    jokes = [
        "😄 Why do programmers prefer dark mode? Because light attracts bugs!",
        "😄 How many programmers does it take to change a light bulb? None, that's a hardware problem!",
        "😄 Why did the programmer quit his job? Because he didn't get arrays!",
        "😄 Why do Java developers wear glasses? Because they don't C#!",
        "😄 How many programmers does it take to change a light bulb? Two. One to change it and one to say 'I could do it in one line of code.'",
    ]
    
    # Use current time to select a joke (pseudo-random)
    joke_index = datetime.now().second % len(jokes)
    return "😄 Here's a programming joke:\n" + jokes[joke_index]


# ============================================================================
# MOTIVATIONAL QUOTES
# ============================================================================

def get_motivational_quote():
    """Provide a motivational quote."""
    quotes = [
        "💪 'The only way to do great work is to love what you do.' - Steve Jobs",
        "💪 'Success is not final, failure is not fatal.' - Winston Churchill",
        "💪 'Believe you can and you're halfway there.' - Theodore Roosevelt",
        "💪 'Don't watch the clock; do what it does. Keep going.' - Sam Levenson",
        "💪 'The future belongs to those who believe in the beauty of their dreams.' - Eleanor Roosevelt",
    ]
    
    # Use current time to select a quote
    quote_index = datetime.now().second % len(quotes)
    return "💬 Here's a motivational quote:\n" + quotes[quote_index]


# ============================================================================
# AI AND PYTHON DEFINITIONS
# ============================================================================

def answer_what_is_ai():
    """Answer the question: What is AI?"""
    return (
        "🤖 AI stands for Artificial Intelligence. In simple terms, it means computers "
        "or systems that can learn from data, recognize patterns, and make decisions. "
        "This bot is rule-based, so it does not use machine learning — it follows fixed rules."
    )


def answer_what_is_python():
    """Answer the question: What is Python?"""
    return (
        "🐍 Python is a popular, beginner-friendly programming language with clear syntax. "
        "People use it for web development, data analysis, automation, and learning to code. "
        "This RuleBot is implemented in Python, which makes it easy to read and extend."
    )


# ============================================================================
# THANK YOU HANDLING
# ============================================================================

def handle_thank_you(user_input):
    """Handle thank you messages."""
    if matches_any_intent(user_input, THANKS_PHRASES):
        return "😊 You're welcome — glad I could help. Is there anything else you'd like to try?"
    else:
        return None


# ============================================================================
# HELP COMMAND
# ============================================================================

def show_help():
    """Display all available commands."""
    help_text = (
        "📖 RuleBot command guide:\n"
        "==============================================================\n"
        "Intent        Example phrases\n"
        "--------------------------------------------------------------\n"
        "Greeting      hello, hi, good morning, good evening\n"
        "Identity      who are you, what are you, what is your name\n"
        "Capabilities  what can you do, your features, how can you help me\n"
        "Wellbeing     how are you, how are you doing, are you okay\n"
        "Time          time, what time is it, tell me the time\n"
        "Date          date, today's date, what day is it\n"
        "Day of week   weekday, what day is it\n"
        "Joke          joke, tell me a joke, make me laugh\n"
        "Motivation    motivate me, give me motivation, motivational quote\n"
        "Python        python, what is python, learn python\n"
        "AI            ai, what is ai, artificial intelligence\n"
        "Thanks        thanks, thank you, thx, appreciate it\n"
        "Exit          bye, goodbye, exit, quit, stop, see you\n"
        "Help          help\n"
        "==============================================================\n"
        "Tip: RuleBot uses simple keyword and phrase matching, so natural wording works best.\n"
    )
    return help_text


# ============================================================================
# MAIN CHATBOT LOGIC
# ============================================================================

def get_chatbot_response(user_input):
    """
    Main chatbot logic: process user input and return appropriate response.
    Uses only if-elif-else statements for rule-based decision making.
    """
    
    # Convert input to lowercase and remove extra spaces
    user_input = user_input.lower().strip()
    normalized_input = normalize_user_input(user_input)
    
    # Check for exit commands
    if normalized_input in EXIT_PHRASES:
        return "EXIT"
    
    # Check for empty input
    if normalized_input == "":
        return "😕 I didn't catch that — please type a command or 'help' to see options."
    
    # Check for greetings
    greeting_response = handle_greeting(user_input)
    if greeting_response is not None:
        return greeting_response
    
    # Check for identity questions
    identity_response = handle_identity_question(user_input)
    if identity_response is not None:
        return identity_response

    # Check for wellbeing questions
    wellbeing_response = handle_wellbeing_question(user_input)
    if wellbeing_response is not None:
        return wellbeing_response
    
    # Check for date command
    if normalized_input in DATE_PHRASES:
        return show_current_date()
    
    # Check for time command
    if normalized_input in TIME_PHRASES:
        return show_current_time()
    
    # Check for weekday command
    if normalized_input in {"weekday"}:
        return show_current_weekday()
    
    # Check for joke command
    if normalized_input in JOKE_PHRASES:
        return tell_joke()
    
    # Check for quote command
    if normalized_input in MOTIVATION_PHRASES:
        return get_motivational_quote()
    
    # Check for AI definition
    if normalized_input in AI_PHRASES:
        return answer_what_is_ai()
    
    # Check for Python definition
    if normalized_input in PYTHON_PHRASES:
        return answer_what_is_python()
    
    # Check for thank you
    thank_you_response = handle_thank_you(user_input)
    if thank_you_response is not None:
        return thank_you_response
    
    # Check for help command
    if normalized_input == "help":
        return show_help()
    
    # Handle unknown inputs
    return (
        "😕 I didn't understand that. Here are some things you can try:\n"
        "  • help                — Show the full command guide\n"
        "  • what time is it     — Ask for the current time\n"
        "  • what is the date    — Ask for today's date\n"
        "  • tell me a joke      — Hear a programming joke\n"
        "  • motivate me         — Get a motivational quote\n"
        "  • bye                 — Exit the chatbot\n"
        "Type 'help' to see all intents and examples."
    )


# ============================================================================
# MAIN CHATBOT LOOP
# ============================================================================

def welcome_screen():
    width = 58
    border = "+" + "-" * width + "+"
    empty = "|" + " " * width + "|"
    lines = [
        border,
        "|" + "PROJECT: RuleBot".center(width) + "|",
        "|" + "RuleBot".center(width) + "|",
        "|" + "Version 1.0".center(width) + "|",
        empty,
        "|" + "Instructions:".ljust(12) + "Type a command or 'help' for options.".center(width-12) + "|",
        "|" + "Available commands:".ljust(18) + "help, date, time, joke, quote, bye".center(width-18) + "|",
        border,
    ]
    return "\n" + "\n".join(lines) + "\n"

def main():
    """
    Main function: run the chatbot in a continuous loop until user exits.
    """
    # Display welcome message (ASCII box)
    print(welcome_screen())
    
    # Main loop: continue until user exits
    while True:
        # Get user input
        user_input = input("You: ").strip()
        
        # Get chatbot response
        response = get_chatbot_response(user_input)
        
        # Check if user wants to exit
        if response == "EXIT":
            print("\n" + "="*50)
            print("👋 Goodbye from RuleBot 👋".center(50))
            print("="*50)
            print("\n🤖 Thank you for chatting with RuleBot!")
            print("I hope I was helpful. Goodbye! 😊\n")
            break
        
        # Print chatbot response
        print(f"\nRuleBot: {response}\n")


# ============================================================================
# RUN THE CHATBOT
# ============================================================================

if __name__ == "__main__":
    main()
