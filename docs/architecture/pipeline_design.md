# 10-Step Prompt Optimization Pipeline Specification

The Prompt Optimization Pipeline reduces prompt verbosity while strictly preserving task intent, constraints, technical terms, and negations.

---

## 10-Step Pipeline Workflow

```mermaid
flowchart LR
    S1["1. INPUT"] --> S2["2. PREPROCESSING"]
    S2 --> S3["3. LINGUISTIC ANALYSIS"]
    S3 --> S4["4. SEMANTIC & ROLE ID"]
    S4 --> S5["5. INFORMATION SCORING"]
    S5 --> S6["6. DECISION ENGINE"]
    S6 --> S7["7. COMPRESSION ENGINE"]
    S7 --> S8["8. VALIDATION & SAFETY"]
    S8 --> S9["9. OPTIMIZED PROMPT"]
    S9 --> S10["10. SEND TO LLM"]
```

---

## Step Details

### 1. Input
Ingests raw user prompt text and extracts fenced code blocks to prevent any code mutation.

### 2. Preprocessing Module (Module A)
- **2.1 Normalization**: Standardizes prose whitespace, lowercases matching tokens, and expands contractions.
- **2.2 Sentence Splitter**: Detects sentence boundaries while preserving technical abbreviations.
- **2.3 Tokenization**: Extracts word and phrase tokens with exact character offset metadata.

### 3. Linguistic Analysis Module (Module B)
- **3.1 POS Tagging**: Identifies Parts of Speech (Nouns, Verbs, Adjectives, Negations).
- **3.2 Dependency Parsing**: Constructs syntax dependency trees for phrase pruning.
- **3.3 Named Entity Recognition (NER)**: Detects technical terms, programming languages, and entities.
- **3.4 Lemmatization & Stemming**: Normalizes word variations.
- **3.5 Chunking**: Groups noun and verb phrases.

### 4. Semantic & Role Identification (Module C)
Classifies prompt units into 8 standard role categories:
1. `GREETING`: "Hi", "Hello", "Hey"
2. `FILLER_POLITENESS`: "Could you please", "Would you mind"
3. `TASK_INTENT`: "Explain RAG", "Fix auth"
4. `CONSTRAINT`: "In simple terms", "Keep it simple"
5. `NEGATION`: "Don't use advanced math", "Avoid third-party libraries"
6. `CONTEXT`: "I am a beginner", "For my project"
7. `OUTPUT_FORMAT`: "Give Python example", "Format as table"
8. `REDUNDANT`: Duplicate or repetitive sentences.

### 5. Information Scoring (Module D)
- **5.1 Importance Scoring**: Evaluates role priority and entity density.
- **5.2 Redundancy Scoring**: Measures semantic similarity across sentences.
- **5.3 Information Density**: Ratio of key informational tokens to total tokens.
- **5.4 Final Score Aggregation**: Computes weighted score between 0.0 and 1.0.

### 6. Decision Engine (Module E)
Maps scores and role categories into actions:
- `KEEP`: Critical roles (`TASK_INTENT`, `CONSTRAINT`, `NEGATION`, code blocks) or high final score (≥ 0.6).
- `COMPRESS`: Medium score (0.35 - 0.59) or context sentences.
- `REMOVE`: Greetings, polite fillers, duplicates, or low score (< 0.35).

### 7. Compression Engine (Module F)
- **7.1 Phrase Compression**: Dependency tree pruning.
- **7.2 Template Rewriting**: Converts polite phrasing into compact directives.
- **7.3 Sentence Merger**: Merges short related sentences.
- **7.4 Redundancy Pruning**: Deletes marked redundant units.

### 8. Validation & Safety Checks (Module G)
Ensures risk checks pass:
- **8.1 Intent Preservation Check**: Verifies task verb and target presence.
- **8.2 Constraint Preservation Check**: Verifies explicit constraints.
- **8.3 Entity & Negation Preservation Check**: Guarantees no negative conditions are accidentally deleted.
- **8.6 Fallback Mechanism**: Reverts to original prompt if risk threshold (> 0.3) is exceeded.

### 9. Output Generator (Module H)
Reconstructs final prompt, computes token reduction stats (~40% shorter), and generates audit change log.

### 10. Send to LLM (Integration Layer)
Routes optimized prompt through Model Router and Provider Fallback Manager to target LLM API.
