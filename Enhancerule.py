import re
import random
from datetime import datetime

class ChatBot:
    def __init__(self):
        self.memory = {}
        self.rules = [
            (r".*\bhello\b.*|.*\bhi\b.*|.*\bhey\b.*",
             ["Hello!", "Hi there!", "Hey!"]),
            
            (r".*\bhow are you\b.*",
             ["I'm doing great!", "All systems operational.", "Feeling smart today."]),

            (r".*\btime\b.*",
             [lambda: f"The current time is {datetime.now().strftime('%H:%M:%S')}"]),

            (r".*\bdate\b.*",
             [lambda: f"Today's date is {datetime.now().strftime('%Y-%m-%d')}"]),

            (r"my name is (.+)",
             [self.save_name]),

            (r".*\bwhat is my name\b.*|.*\bwho am i\b.*",
             [self.get_name]),

            (r".*\bweather\b.*",
             ["I can't access live weather yet, but it's always a good idea to check a weather app."]),

            (r".*\bbye\b.*|.*\bexit\b.*|.*\bquit\b.*",
             ["Goodbye!", "See you later!", "Bye!"]),

            (r".*\bthank(s| you)?\b.*",
             ["You're welcome!", "Anytime!", "Glad to help!"]),

            (r".*\bhelp\b.*",
             ["You can ask me about time, date, your name, or just chat."])
        ]

    def save_name(self, match):
        name = match.group(1).strip().title()
        self.memory["name"] = name
        return f"Nice to meet you, {name}."

    def get_name(self):
        return f"Your name is {self.memory['name']}." if "name" in self.memory else "I don't know your name yet."

    def respond(self, text):
        text = text.lower().strip()

        for pattern, responses in self.rules:
            match = re.match(pattern, text)
            if match:
                response = random.choice(responses)
                return response(match) if callable(response) else response

        return random.choice([
            "Interesting.",
            "Tell me more.",
            "I see.",
            "Can you explain that differently?",
            "That's cool."
        ])

bot = ChatBot()

while True:
    user = input("You: ")
    reply = bot.respond(user)
    print("Bot:", reply)

    if user.lower() in ["bye", "exit", "quit"]:
        break