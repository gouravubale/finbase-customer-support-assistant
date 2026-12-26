
import re
import unicodedata

from app.services.document_loader import load_documents


CATEGORY_MAP = {
    "sample_1.pdf": "Wealth Management",
    "sample_2.pdf": "Payments and UPI",
    "sample_3.pdf": "Credit Cards",
    "sample_4.pdf": "Savings and Banking",
    "sample_5.pdf": "Personal Loans",
    "sample_6.pdf": "KYC and Compliance"
}


def clean_text(text):
    text = unicodedata.normalize("NFC", text)

    # Remove unnecessary invisible characters
    text = text.replace("\u200b", "")
    text = text.replace("\ufeff", "")

    # Remove extra spaces while preserving line breaks
    text = re.sub(r"[ \t]+", " ", text)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def preprocess_documents(documents):
    cleaned_documents = []

    for document in documents:
        cleaned_text = clean_text(document["text"])

        if cleaned_text:
            cleaned_documents.append({
                "text": cleaned_text,
                "source": document["source"],
                "page": document["page"],
                "category": CATEGORY_MAP.get(
                    document["source"], "General"
                )
            })

    return cleaned_documents


if __name__ == "__main__":
    documents = load_documents()
    cleaned_documents = preprocess_documents(documents)

    print("\nPreprocessing completed successfully!")
    print(f"Total cleaned pages: {len(cleaned_documents)}")

    if cleaned_documents:
        print("\nSource:", cleaned_documents[0]["source"])
        print("Category:", cleaned_documents[0]["category"])
        print("Page:", cleaned_documents[0]["page"])
        print("\nCleaned text:")
        print(cleaned_documents[0]["text"][:500])
