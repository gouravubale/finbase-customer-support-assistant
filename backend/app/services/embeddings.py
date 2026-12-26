
import os
from pathlib import Path
from functools import lru_cache

from dotenv import load_dotenv
from google import genai
from google.genai import types


ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(ENV_PATH)

MODEL_NAME = "gemini-embedding-001"


@lru_cache(maxsize=1)
def get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env")

    return genai.Client(api_key=api_key)


def generate_embeddings(texts, task_type="RETRIEVAL_DOCUMENT"):

    client = get_client()
    embeddings = []

    for start in range(0, len(texts), 20):

        batch = texts[start:start + 20]

        response = client.models.embed_content(
            model=MODEL_NAME,
            contents=batch,
            config=types.EmbedContentConfig(
                task_type=task_type,
                output_dimensionality=768
            )
        )

        embeddings.extend(
            item.values for item in response.embeddings
        )

    return embeddings


if __name__ == "__main__":

    print("Testing Gemini embedding API...")

    texts = [
        "What is the interest rate for fixed deposits?",
        "How can I apply for a credit card?"
    ]

    embeddings = generate_embeddings(texts)

    print("Gemini embeddings generated successfully!")
    print("Total embeddings:", len(embeddings))
    print("Embedding dimensions:", len(embeddings[0]))
    print("Sample vector:", embeddings[0][:5])
