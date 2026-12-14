
from ingestion.loader import load_contract
from ingestion.chunker import chunk_contract


PDF_PATH = "data/contracts/sample_contract.pdf"


# Step 1: Load PDF
documents, metadata = load_contract(PDF_PATH)

print("Document:", metadata["filename"])
print("Total pages:", metadata["total_pages"])


# Step 2: Create chunks
chunks = chunk_contract(documents)

print("\nTotal chunks:", len(chunks))


# Step 3: Display chunks
for i, chunk in enumerate(chunks):

    print("\n---------------------------")
    print("Chunk:", i + 1)
    print("Page:", chunk["page_number"])
    print("Clause:", chunk["clause_number"])
    print("Title:", chunk["clause_title"])
    print("Text:", chunk["text"][:300])
