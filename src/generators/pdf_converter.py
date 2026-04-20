from pathlib import Path
from typing import Tuple

from fpdf import FPDF


def convert_docx_to_pdf(docx_path: str, output_pdf_path: str) -> Tuple[bool, str]:
    try:
        from docx2pdf import convert

        convert(docx_path, output_pdf_path)
        return True, output_pdf_path
    except Exception:
        try:
            from docx import Document

            doc = Document(docx_path)
            text = "\n".join(p.text for p in doc.paragraphs if p.text)
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=11)
            for line in text.splitlines():
                safe_line = line.encode("latin-1", "replace").decode("latin-1")
                pdf.multi_cell(0, 8, safe_line)
            output = Path(output_pdf_path)
            output.parent.mkdir(parents=True, exist_ok=True)
            pdf.output(str(output))
            return False, f"{output} (fallback PDF report)"
        except Exception:
            return False, "PDF-конвертация недоступна. Установите Microsoft Word (Windows) для docx2pdf."
