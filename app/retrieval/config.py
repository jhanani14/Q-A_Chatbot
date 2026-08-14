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

# Temporary embedding size.
# This is currently used by your dummy embedding implementation.
# Later this must match Member 3's BGE-M3 embedding output.
VECTOR_SIZE = 1024


# ============================================================
# RETRIEVAL
# ============================================================

DEFAULT_TOP_K = 5

MIN_RETRIEVAL_SCORE = 0.0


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