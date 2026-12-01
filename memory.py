import groq, os
from dotenv import load_dotenv
from config import GROQ_API_KEY, MODEL_NAME

load_dotenv()
chat_history = []

client = groq.Client(api_key=GROQ_API_KEY)

while True:
    user_input = input("You: ")
    chat_history.append({"role": "user", "content": user_input})

    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break
    elif user_input.lower() == "memory":
        print("Chat History:")
        for message in chat_history:
            print(f"{message['role'].capitalize()}: {message['content']}")

    response = client.chat.completions.create(
        model= MODEL_NAME,
        messages=chat_history,
        max_tokens=150,
        temperature=0.7,
    )            

    ai_message = response.choices[0].message.content
    chat_history.append({"role": "assistant", "content": ai_message})
    print(f"AI: {ai_message}")

if __name__ == "__main__":
    pass 