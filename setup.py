from config import client, MODEL_NAME

response = client.chat.completions.create(
    model=MODEL_NAME,
    messages=[
        {
            "role":"user",
            "content":"Where is the Gondia,MH"
        }
    ],
    temperature=0.6,
    max_tokens=120,
)

message = response.choices[0].message.content
print(message)