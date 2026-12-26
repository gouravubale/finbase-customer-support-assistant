
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.services.document_loader import load_documents
from app.services.preprocessing import preprocess_documents


def create_chunks(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = []

    for document in documents:

        text_chunks = splitter.split_text(document["text"])

        for index, text in enumerate(text_chunks):

            chunks.append({
                "chunk_id": (
                    f"{document['source']}_"
                    f"{document['page']}_{index}"
                ),
                "text": text,
                "source": document["source"],
                "page": document["page"],
                "category": document["category"]
            })

    return chunks


if __name__ == "__main__":

    documents = load_documents()

    cleaned_documents = preprocess_documents(documents)

    chunks = create_chunks(cleaned_documents)

    print("\nChunking completed successfully!")
    print(f"Total chunks created: {len(chunks)}")

    if chunks:
        print("\nSample chunk:")
        print("Chunk ID:", chunks[0]["chunk_id"])
        print("Source:", chunks[0]["source"])
        print("Page:", chunks[0]["page"])
        print("Category:", chunks[0]["category"])
        print("\nText:", chunks[0]["text"])
