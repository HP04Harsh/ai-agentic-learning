import datetime
import json
import requests
from config import client, MODEL_NAME


def get_time():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_weather(location):
    response = requests.get(f"https://wttr.in/{location}?format=%C+%t", timeout=10)
    return response.text.strip() if response.status_code == 200 else "Unable to fetch weather data."


available_tools = {
    "get_time": get_time,
    "get_weather": get_weather,
}

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "Get the current date and time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city or location.",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "City name and region, e.g. 'Gondia, MH'",
                    }
                },
                "required": ["location"],
            },
        },
    },
]

# Messages ko ek variable mein rakho taaki baad mein tool result append kar sakein
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant that can provide the current time and weather information. Use the available tools to answer user queries.",
    },
    {
        "role": "user",
        "content": "What is temperature in Gondia?",
    },
]

# Step 1: Pehli API call
response = client.chat.completions.create(
    model=MODEL_NAME,
    messages=messages,
    tools=tools,
    temperature=0.6,
    max_tokens=120,
)

response_message = response.choices[0].message

# Step 2: Check karo ki kya AI ne tool call manga hai
if response_message.tool_calls:
    # Assistant ka tool_call request messages list mein jodo
    messages.append(response_message)

    for tool_call in response_message.tool_calls:
        func_name = tool_call.function.name
        func_args = json.loads(tool_call.function.arguments or "{}")

        print(f"⚙️ [Running Tool: {func_name} with {func_args}]")

        # Asli Python function execute karo
        tool_result = available_tools[func_name](**func_args)

        # Tool ka output wapas messages mein dalo
        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(tool_result),
            }
        )

    # Step 3: Tool ke data ke saath doosri API call taaki final answer mile
    final_response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0.6,
        max_tokens=120,
    )
    print("AI:", final_response.choices[0].message.content)
else:
    # Agar tool ki zaroorat nahi padi toh seedha jawab print karo
    print("AI:", response_message.content)