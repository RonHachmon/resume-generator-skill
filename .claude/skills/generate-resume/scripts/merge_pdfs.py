#!/usr/bin/env python3
"""Merge two PDF files into one."""

import sys
from pathlib import Path

from pypdf import PdfWriter


def merge(pdf1_path: str, pdf2_path: str, output_path: str) -> int:
    """Merge two PDFs sequentially into a single output file."""
    for p in (pdf1_path, pdf2_path):
        if not Path(p).exists():
            print(f"ERROR: File not found: {p}")
            return 1

    writer = PdfWriter()
    writer.append(pdf1_path)
    writer.append(pdf2_path)
    writer.write(output_path)
    writer.close()

    print(f"SUCCESS: Merged into {output_path}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: merge_pdfs.py <first.pdf> <second.pdf> <output.pdf>")
        sys.exit(1)
    sys.exit(merge(sys.argv[1], sys.argv[2], sys.argv[3]))
