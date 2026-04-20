from pathlib import Path
from typing import List, Tuple

from templates.create_sample_template import create_default_templates


def ensure_template_store(base_dir: str = "templates") -> Path:
    templates_dir = Path(base_dir)
    templates_dir.mkdir(parents=True, exist_ok=True)
    if not list(templates_dir.glob("*.docx")):
        create_default_templates(base_dir)
    return templates_dir


def list_available_templates(base_dir: str = "templates") -> List[Tuple[str, str]]:
    templates_dir = ensure_template_store(base_dir)
    templates = sorted(templates_dir.glob("*.docx"))
    return [(template.stem.replace("_", " ").title(), str(template)) for template in templates]
