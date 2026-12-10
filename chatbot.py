
import os
from google import genai
from dotenv import load_dotenv

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    API_KEY = input("Enter your Gemini API Key: ").strip()

# Initialize Gemini
client = genai.Client(api_key=API_KEY)

MODEL = "gemini-2.5-flash"

print("\n================================")
print("       AI CHATBOT")
print("================================")
print("Hello! Ask me anything.")
print("Type 'exit' to stop.\n")

# Conversation history
conversation = []

while True:

    user_input = input("You: ").strip()

    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Bot: Goodbye! Have a nice day.")
        break

    if not user_input:
        continue

    conversation.append({
        "role": "user",
        "parts": [{"text": user_input}]
    })

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=conversation
        )

        bot_reply = response.text

        print("\nBot:", bot_reply, "\n")

        conversation.append({
            "role": "model",
            "parts": [{"text": bot_reply}]
        })

    except Exception as e:
        print("\nError:", e, "\n")
