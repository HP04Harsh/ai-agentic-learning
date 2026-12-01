import datetime
import json
import random
import string
import requests
from config import client, MODEL_NAME


# 1. टूल्स (Tools)
def get_time() -> str:
    return datetime.datetime.now().strftime("%I:%M %p, %d %B %Y")


def get_weather(location: str) -> str:
    res = requests.get(f"https://wttr.in/{location}?format=%C+%t", timeout=10)
    return res.text.strip() if res.status_code == 200 else "Weather data unavailable."


def generate_password(length: int = 12) -> str:
    chars = string.ascii_letters + string.digits + "!@#$%"
    return "".join(random.choice(chars) for _ in range(length))


def save_note(filename: str, content: str) -> str:
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Successfully saved to {filename}"


AVAILABLE_TOOLS = {
    "get_time": get_time,
    "get_weather": get_weather,
    "generate_password": generate_password,
    "save_note": save_note,
}

# 2. Tool Schemas
TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "Get current date and time.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {"location": {"type": "string"}},
                "required": ["location"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "generate_password",
            "description": "Generate a secure random password of given length.",
            "parameters": {
                "type": "object",
                "properties": {"length": {"type": "integer"}},
                "required": ["length"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "save_note",
            "description": "Save text content to a local file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {"type": "string"},
                    "content": {"type": "string"},
                },
                "required": ["filename", "content"],
            },
        },
    },
]


# 3. THE AUTONOMOUS AGENT LOOP (ReAct Pattern: Think -> Act -> Observe -> Repeat)
def run_autonomous_agent(user_goal: str, max_steps: int = 6):
    messages = [
        {
            "role": "system",
            "content": (
                "You are an autonomous AI agent. Break complex goals into steps, "
                "call tools one or more times as needed, inspect tool outputs, "
                "and only give the final answer in Hinglish once every part of the user's goal is done."
            ),
        },
        {"role": "user", "content": user_goal},
    ]

    for step in range(1, max_steps + 1):
        print(f"\n🔄 --- Step {step}: Agent Thinking ---")
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            tools=TOOLS_SCHEMA,
            temperature=0.2,
        )

        msg = response.choices[0].message
        messages.append(msg)

        # अगर कोई टूल कॉल नहीं है -> मतलब गोल पूरा हो गया!
        if not msg.tool_calls:
            return msg.content

        # जितने भी टूल्स एजेंट ने माँगे हैं, सबको चलाओ
        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments or "{}")
            print(f"⚙️ [Action]: {func_name}({func_args})")

            try:
                result = AVAILABLE_TOOLS[func_name](**func_args)
            except Exception as e:
                result = f"Tool Error: {e}"

            print(f"👁️ [Observation]: {result}")

            # रिजल्ट वापस एजेंट की मेमोरी में डालो ताकि वह अगला स्टेप सोच सके
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result),
                }
            )

    return "Max steps reached without finishing the task."


# टेस्ट करो!
if __name__ == "__main__":
    goal = (
        "Abhi ka time dekho, Gondia ka weather check karo, ek 14-character ka password banao, "
        "aur in teeno cheezon ko 'status.txt' file mein save karke mujhe batao."
    )
    final_answer = run_autonomous_agent(goal)
    print(f"\n✅ Final Agent Answer:\n{final_answer}")