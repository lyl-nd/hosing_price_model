
ENV=dev
LOG_LEVEL=INFO

# Data
PDF_DIR=data/raw/pdfs
ARTIFACTS_DIR=data/staging
MANIFEST_DIR=data/processed/manifest
INGESTED_CACHE=data/ingested_files.txt
RUNS_DIR=data/runs

# Embeddings
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
EMBED_BATCH_SIZE=32
NORMALIZE_EMBEDDINGS=true


# Chunking
CHUNK_CHARS=1200
CHUNK_OVERLAP=200


# Qdrant
QDRANT_HOST=localhost
QDRANT_PORT=6333
QDRANT_COLLECTION=rag_collection
QDRANT_DISTANCE=cosine
UPSERT_BATCH_SIZE=64


MAX_FILES=50