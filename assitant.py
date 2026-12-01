from config import client, MODEL_NAME

SYSTEM_PROMPT = (
    "You are a helpful AI assistant. "
    "Reply in clear Hinglish (Roman Hindi + English technical terms). "
    "Keep answers short and practical."
)


def chat(user_text: str) -> str:
    """Ek message bhejo, jawab wapas lao."""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ],
        temperature=0.7,
        max_tokens=400,
    )
    return response.choices[0].message.content


def main():
    print("=" * 46)
    print("  🤖  AI Assistant v1  (Groq)")
    print("  Type 'quit' ya 'exit' to stop")
    print("=" * 46)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye! 👋")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "bye"):
            print("AI: Bye! 👋")
            break

        try:
            reply = chat(user_input)
            print(f"AI: {reply}")
        except Exception as e:
            print(f"[Error] {e}")
            print("Tip: key, model name ya internet check karo.")


if __name__ == "__main__":
    main()