from config import client, MODEL_NAME

# 1. Ek Secret Text File banate hain (Testing ke liye)
secret_data = """
Project Phoenix Details:
- Manager ka naam: Kabir Sharma
- Launch Date: 15 August 2025
- Budget: 50 Lakh Rupees
- Secret Code: BIRYANI-420
"""
with open("secret_doc.txt", "w", encoding="utf-8") as f:
    f.write(secret_data)

# --- LESSON 62-64: File Reader Tool ---
def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return "Error: Bhai file nahi mili!"

# --- LESSON 65-70: Document Q&A Assistant ---
file_content = read_file("secret_doc.txt")
print("📄 File Read Successfully! Ab 'Project Phoenix' ke baare mein kuch bhi pucho.\n")

while True:
    question = input("Ask about Document (or 'exit'): ").strip()
    if not question:
        continue
    if question.lower() == "exit":
        break

    # Lesson 66: File ka content aur User ka sawal ek sath Groq AI ko bhejna
    prompt = f"""
    Use ONLY the following document content to answer the user's question.
    If the answer is not in the document, say 'Mujhe document mein ye nahi mila'.
    
    DOCUMENT:
    {file_content}
    
    USER QUESTION: {question}
    """

    res = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful document assistant. Answer strictly from the provided document.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.2,
    )

    ai_answer = res.choices[0].message.content
    print(f"\n🤖 AI: {ai_answer}\n")