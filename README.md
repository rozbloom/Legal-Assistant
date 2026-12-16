# Legal Assistant

Legal Assistant is a bilingual legal research and case preparation system for Ethiopian judges. It is being developed as a final year Software Engineering project at Bahir Dar University, Bahir Dar Institute of Technology.

The project addresses the time and effort involved in reviewing family law cases, identifying relevant legal provisions, and organizing case information. It uses Retrieval Augmented Generation (RAG) to retrieve legal material from a controlled knowledge base and prepare advisory drafts in Amharic and English.

**Current status:** Initial development and proof of concept (PoC).

The system assists judges in their work. It does not decide cases or replace judicial judgment.

## Project scope

The initial implementation focuses on the Ethiopian federal Revised Family Code and its applicable amendments. Our first milestone is a working bilingual legal search engine. We will implement document extraction, article identification, legal source verification, and retrieval before integrating a generative language model.

The Amhara Regional Family Code is maintained separately for possible regional coverage. Its provisions must not be mixed with federal provisions or treated as interchangeable.

## System features

The following features describe the intended application, not functionality that has already been implemented.

| Feature | Description |
| --- | --- |
| Bilingual legal research | Search legal provisions using Amharic or English queries. |
| Case preparation | Organize submitted documents, party claims, disputed facts, contradictions, and missing information. |
| Legal source management | Upload, review, version, and activate authorized legal documents. |
| Advisory drafting | Prepare issue briefs and hearing checklists using retrieved legal sources. |
| Citation validation | Check article references, source versions, and quoted text against canonical records. |
| Judicial review | Allow judges to inspect the supporting sources and revise or approve drafts. |
| Access control and auditing | Restrict access to authorized cases and record relevant system operations. |

### User roles

| Role | Responsibilities |
| --- | --- |
| Judge | Register and review cases within assigned benches, research legal provisions, examine extracted information, review draft briefs, and verify staged legal sources. |
| System Administrator | Manage user accounts, bench permissions, corpus activation, index synchronization, technical audit records, and runtime configuration. |

Administrators must not have access to confidential case content. The judge retains responsibility for legal interpretation and final decisions.

## Technology stack

| Component | Technology |
| --- | --- |
| Frontend | Next.js, React, TypeScript, Tailwind CSS |
| Backend | Python, FastAPI, Pydantic |
| Database and migrations | PostgreSQL, SQLAlchemy, Alembic |
| Vector search | Qdrant |
| PDF text extraction | PyMuPDF |
| Optical character recognition (OCR) | Tesseract with Amharic and English language data |
| Embeddings | BAAI/bge-m3 |
| Retrieval | Dense search, sparse search, Reciprocal Rank Fusion (RRF) |
| Reranking | BAAI/bge-reranker-v2-m3 |
| Generative language model | To be selected after bilingual and hardware evaluation |
| Model runtime | Ollama or vLLM through a configurable adapter |
| Testing | pytest, frontend and integration tests |
| Deployment | Docker Compose where supported |

The retrieval models are pretrained. Training a model from scratch or fine tuning a language model is outside the initial PoC.

## Architecture

```mermaid
flowchart TD
    UI[Next.js application] --> API[FastAPI backend]
    API --> DB[(PostgreSQL)]
    API --> Search[Retrieval service]
    Search --> Embed[BGE-M3]
    Embed --> Index[(Qdrant)]
    Index --> Fusion[RRF]
    Fusion --> Rank[Cross-encoder reranker]
    Rank --> Check[Source and version checks]
    Check --> DB
    Check --> LLM[Generative model]
    LLM --> Validate[Citation validator]
    Validate --> DB
    Validate --> Review[Judge review]
```

PostgreSQL is the canonical data store for legal sources, provisions, versions, users, permissions, case records, and audit events. Qdrant is a search index derived from the legal corpus. It stores legal text embeddings and the metadata needed to locate the corresponding records in PostgreSQL.

Confidential case filings do not belong in the shared legal vector index. Model inference is intended to run locally. Sending case information to an external inference service would require explicit authorization and a privacy assessment.

## Repository structure

The repository is organized as a monorepo. The directories below define the intended structure and will be populated as development progresses.

```text
legal_assistant/
├── frontend/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── services/
│   ├── migrations/
│   └── requirements.txt
├── data/
│   ├── raw/
│   │   ├── federal/
│   │   │   └── family_code/
│   │   │       ├── federal_revised_family_code_2000_english_50_pages.pdf
│   │   │       ├── federal_revised_family_code_2000_english_96_pages.pdf
│   │   │       ├── federal_revised_family_code_2000_amharic.pdf
│   │   │       └── federal_family_code_amendment_2018_amharic_english.pdf
│   │   └── regional/
│   │       └── amhara/
│   │           ├── amhara_regional_family_code_2003_amharic.pdf
│   │           ├── amhara_regional_family_code_2003_english.pdf
│   │           └── amendments/
│   ├── extracted/
│   ├── cleaned/
│   ├── structured/
│   └── evaluation/
├── scripts/
│   └── ingestion/
│       ├── extract_pdf.py
│       ├── ocr_pdf.py
│       ├── clean_text.py
│       ├── chunk_articles.py
│       └── validate_corpus.py
├── tests/
├── docs/
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

| Directory | Purpose |
| --- | --- |
| `frontend/` | Web application for judges and administrators. |
| `backend/` | API, application services, database models, and retrieval integration. |
| `data/raw/` | Original legal PDF copies, stored locally with restricted access. |
| `data/extracted/` | Text extracted from PDF pages before cleaning. |
| `data/cleaned/` | Normalized text with extraction errors flagged for review. |
| `data/structured/` | Articles, subarticles, legal versions, and source metadata. |
| `data/evaluation/` | Approved test questions and expected legal references. |
| `scripts/ingestion/` | Scripts responsible for converting legal PDFs into structured records. |
| `tests/` | Unit, integration, retrieval, and security tests. |
| `docs/` | Project requirements, design documentation, and technical decisions. |

The PDF filenames are descriptive local names. They are not tracked repository files. Preserve each original document and record its original filename, source, acquisition date, proclamation number, and SHA-256 hash.

## Initial legal documents

Six PDF copies have been collected for the PoC. Rename the local files using the following mapping.

| Downloaded filename | Suggested local filename |
| --- | --- |
| `authorized_family_code.pdf` | `federal_revised_family_code_2000_english_50_pages.pdf` |
| `The Revised Family Code_96_pages.pdf` | `federal_revised_family_code_2000_english_96_pages.pdf` |
| `authorized_family_code_amharic_version.pdf` | `federal_revised_family_code_2000_amharic.pdf` |
| `negarit_gazeta_2_pages.pdf` | `federal_family_code_amendment_2018_amharic_english.pdf` |
| `Amhara_family_code_amharic_.pdf` | `amhara_regional_family_code_2003_amharic.pdf` |
| `Ethiopia_Family-Code-Amhara_english.pdf` | `amhara_regional_family_code_2003_english.pdf` |

### Federal legal documents

The two English copies and the Amharic copy concern the same legal instrument, the Revised Family Code, Proclamation No. 213/2000. The English copies should be compared rather than inserted as two separate laws.

The 50 page English PDF contains a selectable text layer and all 323 article headings were detected during inspection. Some headings and words contain transcription errors. The 96 page English copy has scanned pages and an imperfect text layer. The 99 page Amharic PDF needs OCR because its existing text extraction produces garbled characters.

The bilingual Revised Family Code Amendment, Proclamation No. 1070/2018, must be processed alongside the original code. It affects Article 193 and parts of Article 194 and includes a transitional provision. Record the changes in the legal version history instead of silently replacing or deleting historical text.

### Regional legal documents

The Amhara Regional Family Code, Proclamation No. 79/2003, is a distinct legal instrument. Both collected regional copies report copying and modification restrictions. Obtain permission and authorized machine readable copies before automated processing. They remain outside the initial federal retrieval index until the regional scope is approved.

### Legal source references

* [Ministry of Justice: Family Matters](https://justice.gov.et/en/sector/family-matters-marriage-divorce-inheritance/)
* [Federal Justice and Law Institute: Revised Family Code](https://fjli.gov.et/Tedocs/CE/e7.pdf)
* [Federal Supreme Court](https://www.fsc.gov.et/)
* [Amhara Regional State Supreme Court](https://amhsc.gov.et/?page_id=155)

Collecting a PDF does not establish that it is complete, current, or approved for redistribution. The source register must identify the actual copy used, and qualified legal reviewers must confirm its contents and applicability.

## Legal data ingestion

```mermaid
flowchart TD
    A[Register authorized PDF] --> B{Reliable text layer?}
    B -->|Yes| C[Extract text]
    B -->|No| D[Run OCR]
    C --> E[Preserve page references]
    D --> E
    E --> F[Normalize text and flag errors]
    F --> G[Identify articles and subarticles]
    G --> H[Align Amharic and English provisions]
    H --> I[Stage records in PostgreSQL]
    I --> J{Legal review}
    J -->|Corrections required| F
    J -->|Approved| K[Generate embeddings]
    K --> L[Index in Qdrant]
    L --> M[Verify index and activate source]
```

The ingestion pipeline must preserve article numbers, page references, language, jurisdiction, legal version, and the original source. Text cleaning may correct presentation problems but must not silently change legal meaning.

Each legal provision is linked to a common identifier across the available languages. The database also records legal amendments, effective dates, superseded provisions, and review decisions.

Example of a proposed provision record. The text below is a placeholder, not a legal quotation.

```json
{
  "source_id": "federal_revised_family_code_2000",
  "jurisdiction": "federal",
  "proclamation_no": "213/2000",
  "article_no": 1,
  "sub_article": null,
  "language": "en",
  "text": "Extracted provision text",
  "source_file": "federal_revised_family_code_2000_english_50_pages.pdf",
  "source_page_start": 3,
  "source_page_end": 3,
  "version_no": 1,
  "review_status": "PENDING",
  "legal_status": null
}
```

Review status, current legal validity, and index availability are separate properties. A document must pass legal review and index verification before the administrator activates it for ordinary legal search.

## Retrieval and draft generation

1. Receive a question in Amharic or English.
2. Generate dense and sparse query representations using BGE-M3.
3. Search Qdrant for candidate provisions within the applicable jurisdiction and legal date range.
4. Combine the search rankings using RRF and rerank the candidates with a cross encoder.
5. Verify document identifiers, versions, and source text against PostgreSQL.
6. Provide the verified context to the generative language model.
7. Check the citations in the generated draft against the canonical legal records.
8. Present the draft and supporting sources for judicial review.

The first PoC ends at step 5. We will evaluate retrieval quality before adding generation. Citation validation verifies source references, not the correctness of the model's legal interpretation. Unsupported references must be flagged or blocked.

## Development setup

### Prerequisites

* Git
* Python 3.10 or later and pip
* Node.js and npm for frontend development
* PostgreSQL and Qdrant for retrieval integration
* Tesseract with `amh` and `eng` language data
* Docker and Docker Compose if supported by the development machine

### Initial environment

Clone the repository using its GitHub URL, then run these commands from the repository root on Linux.

```bash
cd legal_assistant

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install pymupdf
```

Check the available OCR languages:

```bash
tesseract --list-langs
```

The expected OCR language codes are `amh` and `eng`.

PyMuPDF is enough to start extracting the digital English PDF. Install the remaining dependencies as their modules are implemented. Database migrations, full application dependencies, and service configuration are not yet complete. This README deliberately does not provide application startup commands for services that have not been implemented.

Use a shared machine with sufficient memory for BGE-M3, reranking, and language model evaluation when necessary.

## Development roadmap

* [x] Project proposal, requirements analysis, and system design
* [x] User interface prototypes and initial technology selection
* [x] Development environment inspection
* [x] Collection of the six initial legal PDF copies
* [ ] Repository initialization and agreement on shared data contracts
* [ ] Legal source registration, extraction, and OCR
* [ ] Text normalization and article based chunking
* [ ] Bilingual alignment and legal review
* [ ] PostgreSQL schema and migrations
* [ ] BGE-M3 embeddings and Qdrant indexing
* [ ] Hybrid search, RRF, reranking, and source checks
* [ ] Bilingual retrieval evaluation
* [ ] LLM integration and citation validation
* [ ] Application development and access control
* [ ] Integration, security, and usability testing
* [ ] Demonstration and deployment of the approved prototype

### First milestone

The PoC is complete when we can take an authorized legal document, convert it into reviewed structured provisions, store it in PostgreSQL, build a Qdrant index, and retrieve the correct articles for Amharic and English queries.

Testing must cover article completeness, source page accuracy, OCR errors, bilingual retrieval, and amendment handling. We will measure Recall@k, ranking quality, and response time using a reviewed set of legal questions. Performance claims will be based on measured results.

## Data protection and repository rules

Keep the repository private during development. Commit source code, configuration templates, and approved documentation. Do not commit legal PDFs with uncertain redistribution permissions or confidential information.

The following files must remain outside the tracked Git history:

* Environment files containing credentials and API keys.
* Original legal documents and their extracted or processed derivatives.
* Confidential court records, case files, generated drafts, prompts, and audit logs.
* Database backups, vector indexes, local model files, and caches.

Use synthetic or approved anonymized case data during development and testing.

Recommended initial `.gitignore`:

```gitignore
# Environment
.env
.env.*
!.env.example

# Local legal corpus and private data
data/raw/**
data/extracted/**
data/cleaned/**
data/structured/**
data/evaluation/**
!data/**/
!data/**/.gitkeep
case_files/
private/
backups/
*.dump
*.sqlite3
*.log
qdrant_storage/
postgres_data/
models_cache/

# Python
.venv/
__pycache__/
*.py[cod]
.pytest_cache/

# Node.js
node_modules/
.next/
```

Create and review these rules before the first commit. Ignoring a file after it has been committed does not remove it from Git history.

## Team workflow

We use Object Oriented Analysis and Design (OOAD) with iterative development. Implementation is divided into three workstreams.

| Workstream | Responsibility |
| --- | --- |
| Frontend | User interfaces, bilingual presentation, and API integration |
| Data and retrieval | Document ingestion, OCR, embeddings, indexing, search, and retrieval evaluation |
| Backend | Database, API endpoints, authentication, case services, LLM integration, and citation validation |

Work on feature branches and use pull requests for review before merging into the main branch. Agree on document schemas and API contracts early to reduce integration problems. All team members participate in source verification, testing, and documentation, with qualified legal personnel responsible for approving legal content.

## Contributors

**Bahir Dar University**  
Bahir Dar Institute of Technology  
Faculty of Computing, Department of Software Engineering

* Roza Getachew Alamrew
* Rediet Mengistu
* Yohannes Amsalu

**Project advisor:** Mr. Bisrat Getnet

We appreciate the guidance of our advisor and the support provided by the court personnel during requirements gathering and throughout the project.

## License

This is an academic development project. A software license has not yet been selected. Legal documents, translations, third party models, and datasets remain subject to their respective rights and usage conditions.
