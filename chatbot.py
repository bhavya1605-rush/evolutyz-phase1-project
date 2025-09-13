import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def chat_with_ai(user_input, history=[]):
    messages = [{"role": "system", "content": "You are a helpful AI chatbot."}]
    
    for h in history:
        messages.append({"role": "user", "content": h[0]})
        messages.append({"role": "assistant", "content": h[1]})
    
    messages.append({"role": "user", "content": user_input})

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=messages,
        temperature=0.7,
        max_tokens=300
    )

    return response.choices[0].message["content"]
