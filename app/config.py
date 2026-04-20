from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
INCOMING_DIR = DATA_DIR / "incoming"
PROCESSED_DIR = DATA_DIR / "processed"
EXPORTS_DIR = DATA_DIR / "exports"

TRAINING_DATA = DATA_DIR / "training_documents.csv"
PROCESSED_CSV = DATA_DIR / "processed_documents.csv"
KNOWLEDGE_BASE = DATA_DIR / "knowledge_base.json"

DUPLICATE_THRESHOLD = 0.82
DATE_EXPIRED_DAYS = 365
ALLOWED_DOC_TYPES = {"invoice", "receipt", "contract", "resume", "other"}