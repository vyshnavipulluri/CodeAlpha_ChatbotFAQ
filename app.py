import json
from difflib import get_close_matches

# Load FAQ data
with open("faq_data.json", "r") as file:
    faq = json.load(file)

print("===== FAQ Chatbot =====")
print("Type 'exit' to quit.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Bot: Thank you! Goodbye.")
        break

    match = get_close_matches(question, faq.keys(), n=1, cutoff=0.5)

    if match:
        print("Bot:", faq[match[0]])
    else:
        print("Bot: Sorry, I don't know the answer to that question.")