
import json
import math

from contextlib import closing
from app.services.vector_store import get_connection
from app.services.embeddings import generate_embeddings


def cosine_similarity(vector_a, vector_b):

    if len(vector_a) != len(vector_b):
        raise ValueError("Embedding dimensions do not match")

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    norm_a = math.sqrt(
        sum(a * a for a in vector_a)
    )

    norm_b = math.sqrt(
        sum(b * b for b in vector_b)
    )

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)


def retrieve_documents(question, top_k=4, category=None):

    if not question.strip():
        raise ValueError("Question cannot be empty")

    query_embedding = generate_embeddings(
        [question],
        task_type="RETRIEVAL_QUERY"
    )[0]

    with closing(get_connection()) as connection:

        if category:
            rows = connection.execute(
                "SELECT * FROM documents WHERE category = ?",
                (category,)
            ).fetchall()
        else:
            rows = connection.execute(
                "SELECT * FROM documents"
            ).fetchall()

    results = []

    for row in rows:

        stored_embedding = json.loads(row["embedding"])

        score = cosine_similarity(
            query_embedding,
            stored_embedding
        )

        results.append({
            "chunk_id": row["chunk_id"],
            "text": row["text"],
            "source": row["source"],
            "page": row["page"],
            "category": row["category"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":

    question = input("Enter your question: ")

    results = retrieve_documents(question)

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")
        print("Source:", result["source"])
        print("Page:", result["page"])
        print("Category:", result["category"])
        print("Similarity:", round(result["score"], 4))
        print("Text:", result["text"])
        print("-" * 50)

