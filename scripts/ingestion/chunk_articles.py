import argparse
import json
import re
from pathlib import Path


# Accept known heading variations in the 50-page English Family Code.
ARTICLE_HEADING = re.compile(
    r"^\s*(?P<label>Article\.?|Art\.)\s*"
    r"(?P<number>[I\d](?:[ \t]?\d){0,2})\s*"
    r"[.\-—–_:]+\s*(?P<title>.*)$",
    re.IGNORECASE
)

CHAPTER_HEADING = re.compile(
    r"^\s*CHAPTER\s+(?:ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|"
    r"EIGHT|NINE|TEN|ELEVEN|TWELVE|THIRTEEN)\s*$",
    re.IGNORECASE
)

SECTION_HEADING = re.compile(
    r"^\s*(?:Sub-)?Section\s+(?:/|(?:[IVX]+|\d+)(?=[\s.\-/]|$))",
    re.IGNORECASE
)


def article_number(raw_number: str) -> int:
    """Normalize the heading identifier, not the legal text."""
    return int(re.sub(r"\s+", "", raw_number.upper()).replace("I", "1"))


def source_details(lines: list[tuple[int, int, str]]) -> dict:
    """Preserve the text and its locations in the cleaned JSON pages."""

    nonempty = [entry for entry in lines if entry[2].strip()]

    if not nonempty:
        raise ValueError("Cannot create a record without text.")

    ranges = []

    for page, line, _ in nonempty:
        if not ranges or ranges[-1]["page_number"] != page:
            ranges.append({
                "page_number": page,
                "start_line": line,
                "end_line": line
            })
        else:
            ranges[-1]["end_line"] = line

    return {
        "text": "\n".join(line for _, _, line in lines).strip("\n"),
        "source_page_start": nonempty[0][0],
        "source_page_end": nonempty[-1][0],
        "source_ranges": ranges
    }


def chunk_document(document: dict, expected_articles: int) -> dict:
    """Split a cleaned English Family Code into complete article records."""

    if document.get("language") != "en":
        raise ValueError("This parser currently supports English only.")

    if len(document["pages"]) != document["total_pages"]:
        raise ValueError("Page count does not match document metadata.")

    articles = []
    other_blocks = []
    buffer = []
    current = None
    block_type = "front_matter"
    chapter = None
    section = None
    subsection = None

    def flush():
        """Finish the current article or non-article block."""
        nonlocal buffer, current

        if any(line.strip() for _, _, line in buffer):
            details = source_details(buffer)

            if current is not None:
                articles.append({**current, **details})
            else:
                other_blocks.append({"type": block_type, **details})

        buffer = []
        current = None

    for expected_page, page in enumerate(document["pages"], start=1):
        page_no = page["page_number"]

        if page_no != expected_page:
            raise ValueError(f"Unexpected page number: {page_no}")

        for line_no, line in enumerate(page["text"].splitlines(), start=1):
            match = ARTICLE_HEADING.match(line)

            if match:
                flush()

                raw_number = match.group("number")
                number = article_number(raw_number)
                warnings = []

                if raw_number != str(number) or match.group("label") != "Article":
                    warnings.append("Nonstandard article heading; verify against source.")

                current = {
                    "article_number": number,
                    "original_heading": line,
                    "title": match.group("title").lstrip(".-—–_: "),
                    "language": document["language"],
                    "jurisdiction": "federal",
                    "proclamation_no": "213/2000",
                    "source_file": document["source_file"],
                    "source_hash": document["source_hash"],
                    "chapter": chapter,
                    "section": section,
                    "subsection": subsection,
                    "review_status": "PENDING",
                    "legal_status": None,
                    "warnings": warnings
                }

            elif CHAPTER_HEADING.match(line):
                flush()
                block_type = "chapter_heading"
                chapter = line.strip()
                section = None
                subsection = None

            elif SECTION_HEADING.match(line):
                flush()
                block_type = "section_heading"

                if line.strip().lower().startswith("sub-"):
                    subsection = line.strip()
                else:
                    section = line.strip()
                    subsection = None

            # Do not flush at page boundaries: an article may span pages.
            buffer.append((page_no, line_no, line))

    flush()

    numbers = [item["article_number"] for item in articles]

    if numbers != list(range(1, expected_articles + 1)):
        missing = sorted(set(range(1, expected_articles + 1)) - set(numbers))
        duplicates = sorted({n for n in numbers if numbers.count(n) > 1})
        raise ValueError(
            f"Article sequence invalid. Found {len(numbers)}; "
            f"expected {expected_articles}. Missing: {missing}. "
            f"Duplicates: {duplicates}. Check heading order and parsing."
        )

    return {
        **{key: value for key, value in document.items() if key != "pages"},
        "jurisdiction": "federal",
        "proclamation_no": "213/2000",
        "articles": articles,
        "non_article_blocks": other_blocks,
        "chunking_summary": {
            "total_articles": len(articles),
            "multi_page_articles": sum(
                a["source_page_start"] != a["source_page_end"]
                for a in articles
            ),
            "articles_with_warnings": sum(bool(a["warnings"]) for a in articles),
            "non_article_blocks": len(other_blocks)
        }
    }


def main():
    parser = argparse.ArgumentParser(
        description="Chunk the cleaned English Federal Family Code by article."
    )
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--expected-articles", type=int, default=323)

    args = parser.parse_args()

    if args.expected_articles < 1:
        parser.error("Expected article count must be positive.")

    if args.input.resolve() == args.output.resolve():
        parser.error("Input and output must be different files.")

    with args.input.open("r", encoding="utf-8") as file:
        document = json.load(file)

    result = chunk_document(document, args.expected_articles)

    args.output.parent.mkdir(parents=True, exist_ok=True)

    with args.output.open("w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=4)

    summary = result["chunking_summary"]

    print(f"Successfully identified {summary['total_articles']} articles.")
    print(f"Articles spanning multiple pages: {summary['multi_page_articles']}")
    print(f"Articles requiring heading review: {summary['articles_with_warnings']}")
    print(f"Retained non-article blocks: {summary['non_article_blocks']}")
    print(f"Output saved to: {args.output}")


if __name__ == "__main__":
    main()
