import json
import random

# Load JSON file
with open("products.json", "r", encoding="utf-8") as file:
    data = json.load(file)

intents = data["intents"]

# Welcome
print("Welcome to the Beauty Store!")
print("Type 'exit' to quit.")

# Chatbot loop
while True:

    user = input("\nYou: ").lower().strip()

    found = False

    for intent in intents:

        for pattern in intent["patterns"]:

            if pattern in user:

                response = random.choice(intent["responses"])

                print("Bot:", response)

                found = True
                break

        if found:
            break

    if not found:
        print("Bot: Sorry, I didn't understand. Please try again.")