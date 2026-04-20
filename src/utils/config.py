from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
TEMPLATES_DIR = PROJECT_ROOT / "templates"
DEFAULT_REGISTRY_PATH = DATA_DIR / "processed_registry.xlsx"
DEFAULT_TEMPLATE_PATH = TEMPLATES_DIR / "sample_template.docx"

SUPPORTED_EXTENSIONS = {".docx", ".pdf", ".png", ".jpg", ".jpeg"}
DOC_TYPES = ["заявление", "договор", "счет", "резюме", "жалоба", "прочее"]
