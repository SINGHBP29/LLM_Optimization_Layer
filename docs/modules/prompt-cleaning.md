# Prompt cleaning

## Purpose

This first module implements conservative, deterministic normalization. Its default policy does not summarize, rewrite, translate, infer intent, delete repetition, or remove filler. Every material edit is recorded in an audit trail.

## UML

```mermaid
classDiagram
    class PromptCleaner {
      <<protocol>>
      +clean(prompt, policy) CleaningResult
    }
    class PromptCleaningService {
      +clean(prompt, policy) CleaningResult
    }
    class CleaningPolicy
    class CleaningResult
    class CodeBlock
    PromptCleaner <|.. PromptCleaningService
    PromptCleaningService --> CleaningPolicy
    PromptCleaningService --> CleaningResult
    CleaningResult --> CodeBlock
```

## Rules and safety

- The default policy only normalizes prose whitespace; fenced-code blocks, including line endings and final newlines, are returned exactly as received.
- Exact duplicate prose sentences can be removed in a case- and whitespace-insensitive comparison, but only through an explicit policy opt-in. Code is never deduplicated.
- The three courtesy-prefix reductions (`please`, `can you please`, and `could you please`) are also opt-in.
- Each action becomes a typed `CleaningChange`, allowing validation and future telemetry without retaining prompt content externally.
- Semantic-risk transformations are disabled by default through `CleaningPolicy`.

## Verification

Run `pytest` for unit coverage and `python benchmarks/prompt_cleaning_benchmark.py` for the reproducible micro-benchmark. The benchmark is intentionally not a performance claim; record hardware, Python version, input corpus, and commit SHA when publishing results.
