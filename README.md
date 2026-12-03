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

flowchart TD

    CORPUS["1. Structured Bilingual Legal Corpus<br/>Knowledge Base<br/><br/>Proclamations and Cassation<br/>Paired AM/EN JSON Records"]

    RETRIEVAL["2. Multilingual Indexing and Retrieval Layer<br/><br/>BAAI/bge-m3 Embeddings<br/>ChromaDB and Metadata Filters"]

    INTAKE["3. Case Intake and Fact/Issue Extraction<br/><br/>Parties, Timeline, Claims<br/>Contradiction and Gap Flagging"]

    LLM["4. Grounded Reasoning and Draft Generation<br/><br/>Strict Citation Rules<br/>Zero-Hallucination Fallback<br/>No Verdicts"]

    UI["5. Verification UI and Evaluation Harness<br/><br/>Dual-Panel Source Viewer<br/>Citation and Faithfulness Benchmarks"]

    JUDGE["Human Judge / Legal Aid Reviewer<br/><br/>Reviews Draft Briefs<br/>Audits Citations<br/>Makes Final Decisions"]

    CORPUS --> RETRIEVAL
    RETRIEVAL --> INTAKE
    RETRIEVAL --> LLM
    INTAKE --> LLM
    LLM --> UI
    UI --> JUDGE
```
