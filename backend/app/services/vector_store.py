import os
import sqlite3
import json
import time
from pathlib import Path

from app.services.document_loader import load_documents
from app.services.preprocessing import preprocess_documents
from app.services.chunking import create_chunks
from app.services.embeddings import generate_embeddings



DEFAULT_DB_DIR = Path(__file__).resolve().parents[2] / "vector_store"

DB_PATH = Path(
    os.getenv("DATABASE_PATH") or
    str(DEFAULT_DB_DIR / "finbase.db")
)

DB_DIR = DB_PATH.parent
DB_DIR.mkdir(parents=True, exist_ok=True)



def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                chunk_id TEXT PRIMARY KEY,
                text TEXT NOT NULL,
                source TEXT NOT NULL,
                page INTEGER NOT NULL,
                category TEXT NOT NULL,
                embedding TEXT NOT NULL
            )
        """)


def build_vector_store():

    initialize_database()

    documents = load_documents()
    cleaned_documents = preprocess_documents(documents)
    chunks = create_chunks(cleaned_documents)

    print(f"\nTotal chunks: {len(chunks)}")

    with get_connection() as connection:

        existing_ids = {
            row["chunk_id"]
            for row in connection.execute(
                "SELECT chunk_id FROM documents"
            )
        }

        pending_chunks = [
            chunk for chunk in chunks
            if chunk["chunk_id"] not in existing_ids
        ]

        print("Already stored:", len(existing_ids))
        print("Pending chunks:", len(pending_chunks))

        batch_size = 20

        for start in range(0, len(pending_chunks), batch_size):

            batch = pending_chunks[start:start + batch_size]

            texts = [chunk["text"] for chunk in batch]

            embeddings = generate_embeddings(texts)

            if len(embeddings) != len(batch):
                raise ValueError("Embedding count mismatch")

            for chunk, embedding in zip(batch, embeddings):

                connection.execute("""
                    INSERT OR REPLACE INTO documents
                    (chunk_id, text, source, page, category, embedding)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    chunk["chunk_id"],
                    chunk["text"],
                    chunk["source"],
                    chunk["page"],
                    chunk["category"],
                    json.dumps(embedding)
                ))

            connection.commit()
            time.sleep(15)

            processed = min(
                start + batch_size,
                len(pending_chunks)
            )

            print(
                f"Processed {processed}/{len(pending_chunks)} chunks"
            )

        total = connection.execute(
            "SELECT COUNT(*) FROM documents"
        ).fetchone()[0]

    print("\nVector database created successfully!")
    print("Total stored chunks:", total)
    print("Database location:", DB_PATH)


if __name__ == "__main__":
    build_vector_store()
