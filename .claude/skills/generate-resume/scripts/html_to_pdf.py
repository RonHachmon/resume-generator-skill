#!/usr/bin/env python3
"""Convert HTML resume to PDF using WeasyPrint."""

import sys
from pathlib import Path
from weasyprint import HTML


def convert(html_path: str, pdf_path: str) -> int:
    """Convert HTML to PDF, validate single page."""
    path = Path(html_path)
    if not path.exists():
        print(f"ERROR: File not found: {html_path}")
        return 1

    document = HTML(filename=html_path).render()

    if len(document.pages) > 1:
        print(f"ERROR: Resume is {len(document.pages)} pages (must be 1)")
        print("Trim content and regenerate.")
        return 1

    document.write_pdf(pdf_path)
    print(f"SUCCESS: Generated {pdf_path}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: html_to_pdf.py <input.html> <output.pdf>")
        sys.exit(1)
    sys.exit(convert(sys.argv[1], sys.argv[2]))
