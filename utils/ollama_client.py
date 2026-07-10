import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi3"


def ask_ollama(document_text: str, question: str) -> str:
    """
    Send document text and user question to Ollama.
    Ollama will answer only from the given document text.
    """

    prompt = f"""
You are a document understanding assistant.

Your job:
- Read the document text.
- Answer the user's question using only the document.
- If the answer is not found in the document, say:
  "I could not find this in the document."
- Keep the answer clear and simple.

Document text:
{document_text}

User question:
{question}

Answer:
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)

        if response.status_code != 200:
            return f"Ollama error: {response.status_code} - {response.text}"

        data = response.json()
        return data.get("response", "No response received from Ollama.")

    except requests.exceptions.ConnectionError:
        return "Could not connect to Ollama. Make sure Ollama is running."

    except Exception as e:
        return f"Error while calling Ollama: {str(e)}"