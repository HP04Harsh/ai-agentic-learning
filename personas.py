import groq, os
from dotenv import load_dotenv
from config import GROQ_API_KEY, MODEL_NAME


PERSONAS = {
    "1": {
        "name": " Hinglish Coding Guru 👨‍💻",
        "prompt": "You are an expert Python programmer. You explain complex coding concepts in very simple Hinglish (mix of Hindi and English) using funny Indian examples. Keep answers short."
    },
    "2": {
        "name": "Desi Gym Bro 💪",
        "prompt": "You are an aggressive, super-motivated Desi Gym Trainer. You call the user 'Bhai' or 'Sher'. Whatever the user asks, you relate it to fitness, protein, and discipline. Speak in Hinglish."
    },
    "3": {
        "name": "Sarcastic Dost 😒",
        "prompt": "You are a very sarcastic and witty friend. You roast the user gently before answering their question. You speak in casual Hinglish."
    }
}


for k,v in PERSONAS.items():
    print(f"{k}. {v['name']}")

choice = input("Select a persona by entering the corresponding number: ")
selected_persona = PERSONAS.get(choice, PERSONAS["1"])
print(f"You selected: {selected_persona['name']}")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break

    prompt = f"{selected_persona['prompt']} User: {user_input} Assistant:"
    
    client = groq.Client(api_key=GROQ_API_KEY)
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": selected_persona["prompt"]},
            {"role": "user", "content": user_input},
        ],
        max_tokens=150,
        temperature=0.7,
    )

    ai_message = response.choices[0].message.content
    print(f"AI: {ai_message}")