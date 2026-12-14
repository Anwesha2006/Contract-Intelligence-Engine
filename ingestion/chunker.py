
import re


# 1. Identify common legal clause headings
CLAUSE_PATTERN = re.compile(
    r"(?im)^\s*((?:ARTICLE|SECTION|CLAUSE)\s+\d+[A-Z]?(?:\.\d+)*|"
    r"\d+(?:\.\d+)*\.?)\s+(.+?)\s*$"
)


# 2. Split text using detected clause headings
def split_into_clauses(text):

    matches = list(CLAUSE_PATTERN.finditer(text))

    if not matches:
        return []

    clauses = []

    for i, match in enumerate(matches):

        start = match.start()

        end = (
            matches[i + 1].start()
            if i + 1 < len(matches)
            else len(text)
        )

        clause_text = text[start:end].strip()

        clauses.append({
            "clause_number": match.group(1),
            "clause_title": match.group(2),
            "text": clause_text
        })

    return clauses


# 3. Fallback chunking when clauses aren't detected
def create_fallback_chunks(
    text,
    chunk_size=1000,
    overlap=150
):

    paragraphs = text.split("\n\n")

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        if len(current_chunk) + len(paragraph) <= chunk_size:

            current_chunk += "\n\n" + paragraph

        else:

            if current_chunk:
                chunks.append(current_chunk.strip())

            if len(paragraph) > chunk_size:
                start = 0

                while start < len(paragraph):

                    end = start + chunk_size

                    chunks.append(paragraph[start:end])

                    start += chunk_size - overlap

                current_chunk = ""

            else:
                current_chunk = paragraph

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


# 4. Main chunking function
def chunk_contract(documents):

    all_chunks = []

    for document in documents:

        page_number = document["page_number"]
        text = document["text"]

        clauses = split_into_clauses(text)

        if clauses:

            for clause in clauses:

                all_chunks.append({
                    "page_number": page_number,
                    "clause_number": clause["clause_number"],
                    "clause_title": clause["clause_title"],
                    "text": clause["text"]
                })

        else:

            fallback_chunks = create_fallback_chunks(text)

            for chunk in fallback_chunks:

                all_chunks.append({
                    "page_number": page_number,
                    "clause_number": None,
                    "clause_title": None,
                    "text": chunk
                })

    return all_chunks
