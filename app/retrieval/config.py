from pathlib import Path


# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"

QDRANT_PATH = DATA_DIR / "qdrant"


# ============================================================
# QDRANT
# ============================================================

COLLECTION_NAME = "document_chunks"

# Current vector size.
# Must match the embedding size produced by embeddings.py.
# BGE-M3 dense embedding size = 1024.
VECTOR_SIZE = 1024


# ============================================================
# RETRIEVAL
# ============================================================

DEFAULT_TOP_K = 5

# Number retrieved independently from dense and sparse search
DENSE_TOP_K = 10
SPARSE_TOP_K = 10

# Final number returned after hybrid + reranking
FINAL_TOP_K = 5

# Minimum score before accepting a result.
MIN_RETRIEVAL_SCORE = 0.0


# ============================================================
# HYBRID RETRIEVAL
# ============================================================

# Weight for dense semantic retrieval
DENSE_WEIGHT = 0.6

# Weight for sparse BM25 retrieval
SPARSE_WEIGHT = 0.4


# ============================================================
# RERANKER
# ============================================================

# BGE cross-encoder reranker
RERANKER_MODEL = "BAAI/bge-reranker-v2-m3"

# Number of candidates sent to reranker
RERANK_TOP_K = 10


# ============================================================
# FILTERING
# ============================================================

DEFAULT_DOCUMENT_NAME = None

DEFAULT_DOCUMENT_TYPE = None


# ============================================================
# CONTEXT
# ============================================================

MAX_CONTEXT_CHUNKS = 5


# ============================================================
# DEBUG
# ============================================================

DEBUG = True