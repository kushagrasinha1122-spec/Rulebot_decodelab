# RuleBot - Rule Based AI Chatbot

A command-line chatbot built using **only rule-based logic** in Python. No AI APIs, machine learning libraries, NLP, or external chatbot frameworks—just pure Python `if`, `elif`, and `else` statements.

## Project Details

- **Project Name:** RuleBot
- **Author:** DecodeLabs AI Intern
- **Date:** July 2026
- **Language:** Python 3.x
- **Dependencies:** Only Python built-in `datetime` module

## Objective

Develop a beginner-friendly, interactive chatbot using:
- Rule-based decision logic (if/elif/else only)
- A continuous while loop for session management
- Modular functions for clarity and maintainability
- PEP-8 compliant code with detailed comments

## Features

✅ **Greeting Handling**
- Recognizes: `hi`, `hello`, `hey`, `good morning`, `good afternoon`, `good evening`

✅ **Identity Queries**
- Handles: `who are you`, `your name`, `what can you do`

✅ **Time & Date Functions**
- Display current date
- Display current time
- Display current weekday

✅ **Entertainment**
- Programming jokes
- Motivational quotes

✅ **Educational**
- Answers "What is AI?"
- Answers "What is Python?"

✅ **Utilities**
- Help command with all available commands
- Thank you message handling
- Unknown input handling with polite responses

✅ **User-Friendly**
- Emoji support for visual appeal
- Case-insensitive input processing
- Extra whitespace handling

## How to Run

### Prerequisites
- Python 3.6 or higher
- A terminal or command prompt

### Installation & Execution

1. **Navigate to the project directory:**
   ```bash
   cd C:\Users\shiva\RuleBot
   ```

2. **Run the chatbot:**
   ```bash
   python chatbot.py
   ```

3. **Start chatting!**
   ```
   You: hi
   RuleBot: 👋 Hi there! How can I help you today?
   
   You: what can you do
   RuleBot: 🎯 I can:
     • Chat and greet you
     • Show date, time, and weekday
     • Tell jokes and quotes
     • Answer questions about AI and Python
     • Help you with various commands
   Type 'help' to see all available commands!
   ```

4. **Exit the chatbot:**
   Type any of these commands:
   - `bye`
   - `exit`
   - `quit`
   - `stop`

## Available Commands

| Command | Example | Description |
|---------|---------|-------------|
| Greetings | `hi`, `hello`, `hey` | Friendly greeting responses |
| Identity | `who are you`, `your name` | Bot introduction |
| Capabilities | `what can you do` | List bot features |
| Date | `date` | Show current date |
| Time | `time` | Show current time |
| Weekday | `weekday` | Show current day |
| Joke | `joke` | Hear a programming joke |
| Quote | `quote` | Get motivational quote |
| AI Info | `what is ai` | Learn about Artificial Intelligence |
| Python Info | `what is python` | Learn about Python |
| Help | `help` | Display all commands |
| Exit | `bye`, `exit`, `quit`, `stop` | Leave the chatbot |

## Code Architecture

### File Structure
```
RuleBot/
│
├── chatbot.py          # Main chatbot script
├── README.md           # This file
└── screenshots/        # Screenshots folder (empty)
```

### Function Organization

**Greeting Functions:**
- `handle_greeting(user_input)` - Process greeting commands

**Identity Functions:**
- `handle_identity_question(user_input)` - Answer who/what questions

**Time & Date Functions:**
- `show_current_date()` - Display current date
- `show_current_time()` - Display current time
- `show_current_weekday()` - Display current weekday

**Entertainment Functions:**
- `tell_joke()` - Return a random programming joke
- `get_motivational_quote()` - Return a random motivational quote

**Educational Functions:**
- `answer_what_is_ai()` - Explain AI
- `answer_what_is_python()` - Explain Python

**Utility Functions:**
- `handle_thank_you(user_input)` - Process thank you messages
- `show_help()` - Display help menu
- `get_chatbot_response(user_input)` - Main logic router
- `main()` - Main loop and entry point

## Coding Principles Followed

✅ **No Prohibited Features:**
- ❌ No dictionaries for responses
- ❌ No switch/case statements
- ❌ No match/case statements
- ❌ No classes
- ❌ No external packages (except `datetime`)
- ❌ No AI APIs or LLMs
- ❌ No ML or NLP libraries

✅ **Best Practices:**
- ✅ Only if/elif/else for logic
- ✅ Modular functions with single responsibility
- ✅ Comprehensive comments explaining every section
- ✅ PEP-8 compliant formatting
- ✅ Beginner-friendly code
- ✅ Continuous while loop for session management
- ✅ Input normalization (lowercase, strip spaces)
- ✅ Docstrings for all functions

## Sample Conversation

```
==================================================
🤖 WELCOME TO RULEBOT 🤖
==================================================

💡 Hello! I'm RuleBot, a rule-based chatbot.
Type 'help' to see available commands.
Type 'bye', 'exit', 'quit', or 'stop' to leave.

You: hi
RuleBot: 👋 Hi there! How can I help you today?

You: what can you do
RuleBot: 🎯 I can:
  • Chat and greet you
  • Show date, time, and weekday
  • Tell jokes and quotes
  • Answer questions about AI and Python
  • Help you with various commands
Type 'help' to see all available commands!

You: joke
RuleBot: 😄 Why do programmers prefer dark mode? Because light attracts bugs!

You: what is python
RuleBot: 🐍 Python is a popular, beginner-friendly programming language known for its simple and readable syntax. It's widely used for web development, data science, automation, and AI/ML projects. Your RuleBot is built with Python!

You: bye
RuleBot: 
==================================================
👋 GOODBYE! 👋
==================================================

🤖 Thanks for chatting with RuleBot!
Hope I was helpful. See you soon! 😊
```

## Features Implemented

- [x] Python command-line chatbot
- [x] While True loop with exit conditions
- [x] Input normalization (lowercase, strip)
- [x] Greeting handling (6 variations)
- [x] Help command with all available commands
- [x] Identity questions (who are you, name, capabilities)
- [x] Current date display
- [x] Current time display
- [x] Current weekday display
- [x] Programming jokes (5 jokes)
- [x] Motivational quotes (5 quotes)
- [x] AI definition
- [x] Python definition
- [x] Thank you handling
- [x] Unknown input handling
- [x] Goodbye message on exit
- [x] PEP-8 formatting
- [x] Comprehensive comments
- [x] Modular functions
- [x] Beginner-friendly code
- [x] Emoji support

## Future Enhancements

- Add conversation logging to a file
- Implement user profiles with preferences
- Expand joke and quote libraries
- Add more educational content
- Implement a configuration file for customization
- Add conversation context tracking across sessions
- Create a web-based interface using Flask or FastAPI

## Requirements Met

✅ All 16 requirements implemented
✅ Coding rules strictly followed
✅ Production-quality code
✅ Clean, commented, and modular
✅ Beginner-friendly
✅ No external dependencies

## License

This project is part of DecodeLabs AI Internship Program.

---

**Built with ❤️ using pure Python logic**
