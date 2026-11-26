# Negarit RAG: Amharic–English Legal Information Assistant

A bilingual (Amharic/English) assistant that answers questions about Ethiopian federal laws in plain language and **cites the exact article** it relies on. It is a final year project at Bahir Dar University.

> **Disclaimer:** This tool provides legal *information*, not legal advice. Always check the official Federal Negarit Gazeta for the authoritative text.

## Why this project

Ethiopian federal laws are published in the Federal Negarit Gazeta (the Amharic text prevails over the English one), but the documents are long, formal, and hard to search unless you already know the proclamation number. This project makes them searchable by plain-language question, with citations, and flags provisions that have been amended or repealed.

## How it works

```
Laws (text/PDF) → clean → split by article → embed → vector DB + keyword index
                                                        ↓
User question → hybrid retrieval → LLM answer grounded in retrieved articles (with citations)
```

If the retrieved articles don't support an answer, the assistant says so instead of guessing.

## Scope (version 1)

- Federal-level legislation only: labour law, Civil Code, commercial registration laws
- Legislative texts only (no court decisions)
- Amharic and English questions

## Status

Early development. See the roadmap in `docs/` once added.

| Area | State |
|---|---|
| Data collection | from Ministry of Justice permission |
| Chunking and metadata | In progress |
| Retrieval and answering | Not started |
| Web / Telegram app | Not started |
| Evaluation set | Not started |

## Repository structure

```
negarit-rag/
├── .github/workflows/ci.yml   # lint and tests on every push / PR
├── data/
│   ├── raw/                   # downloaded source files (not committed)
│   └── processed/             # cleaned text and chunks
├── notebooks/                 # experiments; move working code into src/
├── src/
│   ├── scraper.py             # data collection
│   ├── ocr.py                 # PDF → Amharic text (only for scanned files)
│   ├── chunker.py             # split by Part / Article / Sub-article
│   └── indexer.py             # embeddings and vector index
├── tests/
├── requirements.txt
└── README.md
```

## Chunk format

Every chunk follows one shared schema, which is the contract between the data, retrieval, and application parts of the project:

```json
{
  "doc_id": "proc_1156_2019",
  "title": "Labour Proclamation",
  "language": "am",
  "article": "39",
  "sub_article": "1",
  "section_path": "Part Five > Termination of Contract",
  "text": "...",
  "status": "in_force",
  "amends": [],
  "repealed_by": null,
  "source_url": "..."
}
```

Check document numbers against the official Gazette before relying on them.

## Getting started (Ubuntu)

```bash
sudo apt update
sudo apt install git python3-pip python3-venv

git clone https://github.com/rozbloom/negarit-rag.git
cd negarit-rag

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install ruff pytest

pytest          # run the tests
ruff check src tests
```

For OCR work later:

```bash
sudo apt install tesseract-ocr tesseract-ocr-amh poppler-utils
```

Everyone on the team should use the same Python version (CI uses 3.12).

## Data

- The laws come from the Ministry of Justice portal and the Federal Negarit Gazeta.
- The portal currently blocks automated requests with bot protection. **Do not try to bypass it.** We are requesting access from the Ministry. In the meantime, use manually saved pages and other lawful sources.
- Raw data, API keys, and `.env` files are **never committed**. Secrets go in environment variables or GitHub Actions secrets.
- Always record the source URL for every document.

## Team workflow

1. Create a branch from `main` (`feature/<short-name>`).
2. Keep changes small, and add or update tests when you change logic.
3. Open a pull request. At least one teammate reviews it, and CI must pass before merging.
4. New dependency? Add one line to `requirements.txt` in the same pull request.
5. Short weekly check-in: what's done, what's blocked.

## Evaluation

We measure the system on a test set of at least 100 questions written with input from law students or legal-aid practitioners:

- Retrieval: recall@5 and MRR
- Answers: correctness, citation accuracy, and hallucination rate (rated by independent reviewers)
- Comparison against a plain keyword-search baseline
- A usability test with 10–15 users

## Team

| Name | Role |
|---|---|
| Roza Getachew | Data and NLP pipeline |
| Rediet Mengistu | Retrieval and AI |
| Yohannes Amsalu | Application and evaluation |

Supervisor: Bisrat Getnet

## License

[To be decided with the team and supervisor. Note that the legal texts remain subject to the source's terms.]

## Acknowledgements

Data sources: Ministry of Justice of Ethiopia and the Federal Negarit Gazeta.
