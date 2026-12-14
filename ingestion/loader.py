import pymupdf
import os


def load_contract(pdf_path):

    doc = pymupdf.open(pdf_path)

    documents = []

    metadata = {
        "filename": os.path.basename(pdf_path),
        "total_pages": len(doc)
    }

    for page_number, page in enumerate(doc, start=1):

        text = page.get_text("text")

        if not text.strip():
            continue

        documents.append({
            "filename": metadata["filename"],
            "page_number": page_number,
            "text": text.strip()
        })

    doc.close()

    return documents, metadata

if __name__ == "__main__":

    documents, metadata = load_contract(
        "data/contracts/sample_contract.pdf"
    )

    print("Metadata:", metadata)

    print("Total extracted pages:", len(documents))

    for document in documents:

        print("\nPage:", document["page_number"])
        print(document["text"][:500])