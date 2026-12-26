
from pathlib import Path
import pymupdf


DATA_DIR = Path(__file__).resolve().parents[3] / "data"


def load_documents():
    documents = []

    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data folder not found: {DATA_DIR}")

    pdf_files = sorted(DATA_DIR.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError("No PDF files found in data folder.")

    for pdf_path in pdf_files:
        print(f"Reading: {pdf_path.name}")

        with pymupdf.open(pdf_path) as pdf:
            for page_number, page in enumerate(pdf, start=1):
                text = page.get_text(sort=True).strip()

                if text:
                    documents.append({
                        "text": text,
                        "source": pdf_path.name,
                        "page": page_number
                    })

    return documents


if __name__ == "__main__":
    documents = load_documents()

    print("\nPDF extraction completed successfully!")
    print(f"Total pages extracted: {len(documents)}")

    if documents:
        print("\nSample extracted text:")
        print(documents[0]["text"][:500])
