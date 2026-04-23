"""
Convierte un archivo de raw/ a markdown.
Para PDFs usa pdftotext si está disponible, con markitdown como fallback.
Para otros formatos usa markitdown directamente.

Uso: python scripts/convert.py raw/archivo.pdf
El archivo convertido se guarda como raw/archivo.md
"""

import sys
import shutil
import subprocess
from pathlib import Path


def convert_pdf_pdftotext(src: Path, dest: Path) -> bool:
    if not shutil.which("pdftotext"):
        return False
    result = subprocess.run(
        ["pdftotext", "-layout", str(src), "-"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        return False
    dest.write_text(result.stdout, encoding="utf-8")
    print(f"Convertido con pdftotext: {src.name} → {dest.name}")
    return True


def convert_markitdown(src: Path, dest: Path) -> None:
    from markitdown import MarkItDown
    md = MarkItDown()
    result = md.convert(str(src))
    dest.write_text(result.text_content, encoding="utf-8")
    print(f"Convertido con markitdown: {src.name} → {dest.name}")


def convert(source_path: str) -> None:
    src = Path(source_path)

    if not src.exists():
        print(f"Error: no se encontró el archivo '{src}'")
        sys.exit(1)

    if src.suffix.lower() == ".md":
        print(f"'{src.name}' ya es markdown, no requiere conversión.")
        return

    dest = src.with_suffix(".md")

    if src.suffix.lower() == ".pdf":
        if not convert_pdf_pdftotext(src, dest):
            print("pdftotext no disponible, usando markitdown como fallback...")
            convert_markitdown(src, dest)
    else:
        convert_markitdown(src, dest)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python scripts/convert.py raw/archivo.pdf")
        sys.exit(1)

    convert(sys.argv[1])
