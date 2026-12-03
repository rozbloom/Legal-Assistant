# Legal Assistant ⚖️🇪🇹

A bilingual (**Amharic + English**, and architecturally expandable to other Ethiopian languages) **Judicial Decision-Support & Case-Triage Assistant** tailored to Ethiopia’s federal and regional court structure and statutory codes (including the **Revised Family Code** and **Labour Proclamation**).

Rather than issuing autonomous verdicts, **Legal Aid Assistant** acts as a **human-in-the-loop digital judicial clerk**—organizing case filings, flagging missing details or factual contradictions, retrieving relevant proclamations and Cassation precedents, and drafting structured issue briefs and hearing checklists for a human judge or legal aid officer to verify.

---

## 🎯 Why This Project? (Problems Solved)

- **Heavy Caseloads & Slow Pre-Hearing Preparation:** Judges, clerks, and legal aid practitioners spend substantial time reading dense filings, locating applicable statutory articles, and preparing structured summaries or draft orders before and during hearings.
- **Inconsistent Issue Framing & Omissions:** In high-volume disputes (such as family claims, labour disputes, contract breaches, or routine procedural filings), critical dates, statutory prerequisites, or contradictions between party statements can easily be overlooked.
- **Bilingual & Multi-Format Friction:** Ethiopian legal workflows span **Amharic** (the primary working language of courts and proclamations) and **English** (statutory translations, reference materials, and legal commentary), alongside scanned PDFs and unstructured notes. A cross-lingual retrieval and drafting pipeline bridges both languages cleanly.

---

## 🏗️ System Architecture

```mermaid
flowchart BT

    CORPUS["1. STRUCTURED BILINGUAL LEGAL CORPUS<br/>(KNOWLEDGE BASE)<br/><br/>Proclamations & Cassation<br/>Paired AM/EN JSON Records"]

    RETRIEVAL["2. MULTILINGUAL INDEXING & RETRIEVAL LAYER<br/><br/>BAAI/bge-m3 Embeddings<br/>ChromaDB + Metadata Filters"]

    INTAKE["3. CASE INTAKE & FACT / ISSUE EXTRACTION MODULE<br/><br/>Parties • Timeline • Claims<br/>Contradiction & Gap Flagging"]

    LLM["4. GROUNDED REASONING & DRAFT GENERATION (LLM)<br/><br/>Strict Citation Rules<br/>Zero-Hallucination Fallback<br/>No Verdicts"]

    UI["5. VERIFICATION UI & EVALUATION HARNESS<br/><br/>Dual-Panel Source Viewer<br/>Citation & Faithfulness Benchmarks"]

    JUDGE["HUMAN JUDGE / LEGAL AID REVIEWER<br/><br/>Reviews Draft Briefs • Audits Citations • Makes Final Decisions"]


    CORPUS --> RETRIEVAL
    RETRIEVAL --> INTAKE
    RETRIEVAL --> LLM
    INTAKE --> LLM
    LLM --> UI
    UI -->|"Side-by-Side Verification"| JUDGE
