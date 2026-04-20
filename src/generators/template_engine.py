from pathlib import Path
from typing import Dict

from docxtpl import DocxTemplate


def render_docx_template(template_path: str, context: Dict, output_path: str) -> str:
    template = DocxTemplate(template_path)
    template.render(context)
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    template.save(output)
    return str(output)
