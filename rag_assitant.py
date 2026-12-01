import math
from sentence_transformers import SentenceTransformer
from config import client, MODEL_NAME

# --- LESSON 73: Knowledge Base (Multiple Documents) ---
KNOWLEDGE_BASE = [
    "Leave Policy: Employees ko saal mein 24 paid leaves aur 10 sick leaves milti hain.",
    "Wi-Fi Password: Office ke Wi-Fi ka naam 'TechCorp_5G' hai aur password 'ChaiSamosa@123' hai.",
    "Canteen Timing: Lunch dopahar 1 baje se 2:30 baje tak milta hai. Friday ko Biryani banti hai.",
    "WFH Policy: Hafte mein 2 din Work From Home allowed hai, manager ke approval ke baad.",
]

# --- LESSON 80-81: Generate Embeddings (Local lightweight model) ---
embed_model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(text):
    return embed_model.encode(text).tolist()

# --- LESSON 84-86: Cosine Similarity ---
def cosine_similarity(vec1, vec2):
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    magnitude1 = math.sqrt(sum(a * a for a in vec1))
    magnitude2 = math.sqrt(sum(b * b for b in vec2))
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0
    return dot_product / (magnitude1 * magnitude2)

# Pehle se saare documents ke Embeddings bana kar rakh lo
print("⏳ Knowledge Base index ho raha hai...")
doc_embeddings = [get_embedding(doc) for doc in KNOWLEDGE_BASE]
print("✅ Groq RAG System Ready! Office policies, Wi-Fi, ya Canteen ke baare mein pucho.\n")

# --- LESSON 87: Semantic Document Retriever ---
def retrieve_best_doc(query):
    query_vec = get_embedding(query)
    best_score = -1
    best_doc = ""

    for i, doc_vec in enumerate(doc_embeddings):
        score = cosine_similarity(query_vec, doc_vec)
        if score > best_score:
            best_score = score
            best_doc = KNOWLEDGE_BASE[i]

    return best_doc, best_score

# --- LESSON 88-90: Complete End-to-End RAG Application (Groq) ---
while True:
    user_query = input("You: ").strip()
    if not user_query:
        continue
    if user_query.lower() == "exit":
        break

    # Step 1: Retrieve (Sabse milta-julta document dhoondo)
    relevant_doc, similarity_score = retrieve_best_doc(user_query)
    print(f"🔍 [Retrieved Doc (Match: {similarity_score:.2f})]: {relevant_doc}")

    # Step 2: Augment & Generate using Groq
    rag_prompt = f"""
    Answer the user's question naturally in Hinglish using ONLY this context.
    If the answer is not in the context, say "Mujhe is baare mein policy mein jaankari nahi mili."

    Context: {relevant_doc}
    Question: {user_query}
    """

    res = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful HR & Office assistant. Answer strictly from the provided context in casual Hinglish.",
            },
            {
                "role": "user",
                "content": rag_prompt,
            },
        ],
        temperature=0.2,
    )

    print(f"🤖 AI: {res.choices[0].message.content}\n")