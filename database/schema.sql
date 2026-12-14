CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS contract_chunks (
    id BIGSERIAL PRIMARY KEY,
    contract_id TEXT NOT NULL,
    chunk_text TEXT NOT NULL,
    page_number INTEGER,
    clause_number TEXT,
    clause_title TEXT,
    embedding VECTOR(384)
);