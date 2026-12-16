import argparse
import hashlib
import json
from pathlib import Path

import pymupdf


def extract_pdf(pdf_path: Path) -> dict:
    """Extract text from a digital legal PDF, preserving page numbers."""

    pages = []

    with pymupdf.open(pdf_path) as document:
        for index, page in enumerate(document):
            pages.append({
                "page_number": index + 1,
                "text": page.get_text("text")
            })

    return {
        "source_file": pdf_path.name,
        "source_hash": hashlib.sha256(
            pdf_path.read_bytes()
        ).hexdigest(),
        "language": "en",
        "total_pages": len(pages),
        "pages": pages
    }


def main():
    parser = argparse.ArgumentParser(
        description="Extract text from a legal PDF."
    )
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)

    args = parser.parse_args()

    result = extract_pdf(args.input)

    args.output.parent.mkdir(parents=True, exist_ok=True)

    with args.output.open("w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=4)

    print(f"Successfully extracted {result['total_pages']} pages.")
    print(f"Output saved to: {args.output}")


if __name__ == "__main__":
    main()
