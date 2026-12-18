
import argparse
import json
import re
import unicodedata
from pathlib import Path


def normalize_text(text: str) -> str:
    """Normalize formatting without rewriting legal content."""

    text = unicodedata.normalize("NFC", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\u00a0", " ").replace("\u202f", " ")

    # Preserve indentation and line breaks used by legal provisions.
    lines = [line.rstrip(" \t") for line in text.split("\n")]
    text = "\n".join(lines)

    # Keep one blank line between paragraphs.
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip("\n")


def get_warnings(text: str) -> list[str]:
    """Identify possible extraction problems without guessing corrections."""

    warnings = []

    if not text.strip():
        warnings.append("Empty page")

    if "\ufffd" in text:
        warnings.append("Unicode replacement character detected")

    if any(
        unicodedata.category(char) == "Cc" and char not in "\n\t"
        for char in text
    ):
        warnings.append("Unexpected control character detected")

    return warnings


def clean_document(document: dict) -> dict:
    """Clean each page and preserve the source metadata."""

    pages = document["pages"]

    if len(pages) != document["total_pages"]:
        raise ValueError("Page count does not match the extracted metadata.")

    cleaned_pages = []
    changed_pages = 0

    for expected_number, page in enumerate(pages, start=1):
        if page["page_number"] != expected_number:
            raise ValueError(f"Unexpected page number: {page['page_number']}")

        original_text = page["text"]
        cleaned_text = normalize_text(original_text)

        if cleaned_text != original_text:
            changed_pages += 1

        cleaned_pages.append({
            **page,
            "text": cleaned_text,
            "warnings": get_warnings(cleaned_text)
        })

    return {
        **document,
        "pages": cleaned_pages,
        "cleaning_summary": {
            "total_pages": len(cleaned_pages),
            "changed_pages": changed_pages,
            "pages_with_warnings": sum(
                bool(page["warnings"]) for page in cleaned_pages
            )
        }
    }


def main():
    parser = argparse.ArgumentParser(
        description="Normalize extracted legal document text."
    )
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)

    args = parser.parse_args()

    if args.input.resolve() == args.output.resolve():
        parser.error("Input and output must be different files.")

    with args.input.open("r", encoding="utf-8") as file:
        document = json.load(file)

    result = clean_document(document)

    args.output.parent.mkdir(parents=True, exist_ok=True)

    with args.output.open("w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=4)

    summary = result["cleaning_summary"]
    print(f"Successfully processed {summary['total_pages']} pages.")
    print(f"Pages changed: {summary['changed_pages']}")
    print(f"Pages with warnings: {summary['pages_with_warnings']}")
    print(f"Output saved to: {args.output}")


if __name__ == "__main__":
    main()
