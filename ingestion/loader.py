import pymupdf
def load_contract(pdf_path):
    doc = pymupdf.open(pdf_path)
    documents = []
    for page_number, page in enumerate(doc, start=1):
        text = page.get_text("text")
        if not text.strip():
            print(f"Warning: Page {page_number} contains no extractable text")
            continue
        documents.append({
            "page_number": page_number,
            "text": text.strip()
        })
    doc.close()
    return documents

if __name__ == "__main__":

    documents = load_contract("data/contracts/sample_contract.pdf")
    print("Total extracted pages:", len(documents))
    for document in documents:
        print("\nPage:", document["page_number"])
        print(document["text"][:500])
