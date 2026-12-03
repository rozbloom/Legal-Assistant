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
flowchart TB
    subgraph KB["1. Structured Bilingual Legal Corpus"]
        C1["Proclamations, Articles & Cassation Rulings<br/>(Paired AM/EN JSON + Metadata)"]
    end

    subgraph RET["2. Multilingual Indexing & Retrieval Layer"]
        R1["Multilingual Embeddings<br/>(BAAI/bge-m3 / Sentence-Transformers)"]
        R2["ChromaDB Vector Store<br/>(Language & Topic Metadata Filtering)"]
        R1 --> R2
    end

    subgraph INTAKE["3. Case Intake & Fact/Issue Extraction"]
        I1["Raw Filings / Notes / Transcripts<br/>(Amharic or English)"]
        I2["Structured Case Fact Sheet<br/>(Parties, Timeline, Claims, Contradictions & Gaps)"]
        I1 --> I2
    end

    subgraph LLM["4. Grounded Reasoning & Draft Generation (HITL)"]
        G1["Guardrailed LLM Synthesis<br/>(Strict Citations • No Autonomous Verdicts • Missing Fact Alerts)"]
        G2["Draft Issue Brief & Tailored Hearing Questions"]
        G1 --> G2
    end

    subgraph UI["5. Verification UI & Evaluation Harness"]
        V1["Side-by-Side Source & Citation Viewer<br/>(Human Judge / Legal Aid Review)"]
        V2["Evaluation Harness<br/>(Citation Accuracy, Faithfulness & Bilingual Consistency)"]
    end

    C1 --> R1
    R2 -->|"Retrieved Statutory Context"| G1
    I2 -->|"Extracted Facts & Flags"| G1
    G2 --> V1
    R2 -.->|"Exact Source Excerpts"| V1
    G2 -.-> V2
