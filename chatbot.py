import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
URL = "https://api.groq.com/openai/v1/chat/completions"

def get_response(user_input, chat_history):
    if not API_KEY:
        return " API key not loaded. Check your .env file."

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    messages = [
        {
            "role": "system",
            "content": (
                "You are a professional customer support chatbot. "
                "Respond dynamically, politely, and helpfully."
            )
        }
    ]

    for chat in chat_history:
        messages.append({"role": "user", "content": chat["user"]})
        messages.append({"role": "assistant", "content": chat["bot"]})

    messages.append({"role": "user", "content": user_input})

    payload = {
    "model": "llama-3.1-8b-instant",
    "messages": messages,
    "temperature": 0.7
    }


    try:
        response = requests.post(URL, headers=headers, json=payload, timeout=30)
        data = response.json()

        # CRITICAL SAFETY CHECK
        if "choices" not in data:
            return f" Groq API returned an error:\n{data}"

        return data["choices"][0]["message"]["content"]

    except Exception as e:
        return f" Connection error: {str(e)}"
