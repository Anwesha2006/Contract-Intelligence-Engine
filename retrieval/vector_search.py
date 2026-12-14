
from sentence_transformers import SentenceTransformer
from database.connection import get_connection
from pgvector.psycopg import register_vector

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


def generate_embedding(text):

    embedding = model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding.tolist()


def store_chunks(chunks, contract_id):

    conn = get_connection()

    try:
        register_vector(conn)

        with conn.cursor() as cur:

            for chunk in chunks:

                embedding = generate_embedding(chunk["text"])

                cur.execute(
                    """
                    INSERT INTO contract_chunks
                    (
                        contract_id,
                        chunk_text,
                        page_number,
                        clause_number,
                        clause_title,
                        embedding
                    )
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    (
                        contract_id,
                        chunk["text"],
                        chunk["page_number"],
                        chunk["clause_number"],
                        chunk["clause_title"],
                        embedding
                    )
                )

        conn.commit()

        print(f"Successfully stored {len(chunks)} chunks!")

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


if __name__ == "__main__":

    sample_text = "The agreement may be terminated by either party."

    vector = generate_embedding(sample_text)

    print("Embedding dimensions:", len(vector))
    print("Embedding generated successfully!")
