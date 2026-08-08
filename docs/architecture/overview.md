# Enterprise Architecture Overview

Prompt Compiler is an enterprise-grade, scalable prompt optimization framework. It transforms verbose user requests into precise, high-density prompt packages through a 10-step deterministic and NLP-driven pipeline.

## System Architecture Blueprint

```mermaid
flowchart TD
    subgraph ClientLayer ["1. Client Layer"]
        WA["Web App"]
        MA["Mobile App"]
        BE["Browser Extension"]
        AC["API Client"]
    end

    subgraph APIGateway ["2. API Gateway"]
        LB["Load Balancer"] --> RL["Rate Limiter"]
        RL --> Auth["Auth (OAuth/JWT)"]
        Auth --> Log["Request Logger"]
    end

    subgraph CoreEngine ["3. Prompt Optimization Engine (Core Domain)"]
        direction TB
        ModA["Module A: Preprocessing Module\n(Normalizer / Sentence Splitter / Tokenizer)"]
        ModB["Module B: NLP Analysis Module\n(POS Tagger / Dependency Parser / NER / Chunking)"]
        ModC["Module C: Role & Intent Classification\n(Greetings, Filler, Task, Constraint, Context, Format)"]
        ModD["Module D: Information Scoring Module\n(Importance, Redundancy, Info Density)"]
        ModE["Module E: Decision Engine\n(Policy Manager, Threshold Manager, Priority Resolver)"]
        ModF["Module F: Compression Module\n(Phrase Compressor, Dependency Pruner, Template Rewriter)"]
        ModG["Module G: Validation Module\n(Intent, Constraint, Entity & Negation Preservations)"]
        ModH["Module H: Output Generator\n(Prompt Reconstructor, Token Counter, Audit Summary)"]

        ModA --> ModB --> ModC --> ModD --> ModE --> ModF --> ModG --> ModH
    end

    subgraph IntegrationLayer ["4. Integration Layer"]
        Router["Model Router"] --> Fallback["Fallback Manager"]
        Fallback --> Providers["LLM Providers (OpenAI, Anthropic, Gemini, Mistral, Azure)"]
    end

    subgraph ResponseLayer ["5. Response Management Layer"]
        RP["Response Parser"] --> Cit["Citation Tracker"]
        Cit --> TT["Token Usage Tracker"]
        TT --> CC["Cost Calculator"]
        CC --> FB["User Feedback Collector"]
    end

    subgraph DataLayer ["6. Data, Model & Infrastructure Layer"]
        CFG["Config Store\n(System, Rules, Thresholds, Role Patterns)"]
        MSTORE["Model Store\n(NL Classification, Embeddings, Redundancy)"]
        DSTORE["Data Store\n(Logs DB, Analytics DB, User Feedback DB, Redis Cache)"]
        OBS["Observability & Monitoring\n(Prometheus Metrics, Grafana, Jaeger Tracing)"]
    end

    ClientLayer --> APIGateway
    APIGateway --> CoreEngine
    ModH --> IntegrationLayer
    Providers --> ResponseLayer
    CoreEngine <--> CFG
    CoreEngine <--> MSTORE
    CoreEngine <--> DSTORE
    CoreEngine <--> OBS
```

## Directory Structure & Clean Architecture Boundaries

```
src/prompt_compiler/
├── core/                           # Core Engine & Domain Models (LLM-Free & Framework-Independent)
│   ├── domain/                     # Core Domain Models, Enums, Policies & Value Objects
│   ├── modules/                    # 8 Modular Sub-Engines (Module A through H)
│   │   ├── preprocessing/          # Module A: Preprocessing & Tokenization
│   │   ├── nlp_analysis/           # Module B: POS Tagging, Dependency Parsing & NER
│   │   ├── role_intent/            # Module C: Semantic Role & Intent Identification
│   │   ├── scoring/                # Module D: Information Scoring Engine
│   │   ├── decision_engine/        # Module E: KEEP / COMPRESS / REMOVE Decision Engine
│   │   ├── compression/            # Module F: Pruning, Template Rewriting & Merger
│   │   ├── validation/             # Module G: Intent/Constraint Safety Risk Analyzer
│   │   └── output_generator/       # Module H: Prompt Reconstructor & Audit Summary
│   ├── pipeline.py                 # 10-Step Optimization Pipeline Orchestrator
│   └── cleaning/                   # Backwards Compatibility Alias Layer
├── integration/                    # LLM Provider Gateway Adapters & Model Router
├── response/                       # Response Management & Post-Execution Analytics
├── infrastructure/                 # Storage, Config Stores & Observability Adapters
└── apps/                           # FastAPI REST API Gateway & CLI Interfaces
```

## Delivery & Scalability Principles

1. **Independent Sub-Modules**: Each module (A to H) operates through strict typed inputs/outputs and can be benchmarked or swapped independently.
2. **Deterministic & Auditable**: Every modification creates an `AuditChange` log.
3. **Safety Fallback**: If Step 8 Validation detects a breach in intent or constraint preservation, the system gracefully falls back to the original prompt.
