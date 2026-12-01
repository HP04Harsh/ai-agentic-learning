# AI Agentic Course

**Description:** A hands-on Python learning project exploring Groq-powered chat assistants, tool calling, chat history, personas, document Q&A, and retrieval-augmented generation (RAG).

This repository contains small, standalone examples that build up common AI application patterns. Each script is an independent demo rather than a single packaged application.

## What you'll learn

- Connect Python applications to Groq chat models using the OpenAI-compatible API.
- Build interactive chat loops and persona-based assistants.
- Let an assistant call Python tools for tasks such as checking the time and weather.
- Answer questions from a local document.
- Retrieve relevant text with sentence-transformer embeddings and cosine similarity.

## Requirements

- Python 3.10 or newer
- A Groq API key

Install the dependencies from the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install openai groq python-dotenv requests sentence-transformers
```

Create a `.env` file in the project root:

```dotenv
GROQ_API_KEY=your_groq_api_key
# Optional: defaults to the model configured in config.py
GROQ_MODEL=your_available_groq_model
```

Keep API keys private. `.env`, the local virtual environment, Python cache files, and the generated `secret_doc.txt` are excluded from Git.

## Run a demo

Run commands from the project root with the virtual environment active:

| Script | Demo |
| --- | --- |
| `assitant.py` | Interactive Hinglish chat assistant |
| `autonamous_agent.py` | Agent that can call time, weather, password-generation, and local note-saving tools |
| `document_reader.py` | Document Q&A; creates a local sample `secret_doc.txt` when run |
| `memory.py` | Chat loop with conversation history for the current run |
| `personas.py` | Chat with a selected assistant persona |
| `rag_assitant.py` | Semantic retrieval and question answering over a small sample knowledge base |
| `setup.py` | One-shot chat completion example |

For example:

```powershell
python .\assitant.py
```

Most demos make live requests to Groq. The autonomous agent's weather tool also queries `wttr.in`, and the RAG demo downloads its sentence-transformer model the first time it runs. Model availability depends on your Groq account.

## Notes

- Chat history in `memory.py` is held in memory and is not saved between runs.
- The document and RAG examples use illustrative sample content. Replace it with data you are authorized to use.
- The autonomous agent's sample password generator uses Python's `random` module and is not suitable for real credentials.
- This is a learning project; review tool behavior and use non-sensitive test data before adapting the examples.
