# Prompt Compiler

> A deterministic, LLM-free compiler for coding-agent prompts.

[![PyPI version](https://img.shields.io/pypi/v/prompt-compiler)](https://pypi.org/project/prompt-compiler/)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-SINGHBP29%2FLLM__Optimization__Layer-181717?logo=github)](https://github.com/SINGHBP29/LLM_Optimization_Layer)

Prompt Compiler is an enterprise-oriented, open-source framework that prepares precise, compact prompts and repository context for coding agents—without calling an LLM at any point.

The repository is being delivered in vertical slices. The first slice, **Prompt Cleaning**, is complete: by default it preserves code exactly, normalizes prose whitespace, and emits an audit trail. Filler and duplicate reductions are explicit opt-ins because they can affect emphasis or tone. It is deliberately not a summarizer; preserving meaning is a hard constraint.

## Installation

```bash
pip install prompt-compiler
```

> **Requires Python 3.12+**

## Quick Start

```python
from prompt_compiler.core.pipeline import PromptCompilerPipeline

pipeline = PromptCompilerPipeline()
result = pipeline.run("Please explain how to fix the login bug in my Flask app.")

print(result.optimized_prompt)
print(f"Token reduction: {result.reduction_percentage:.1f}%")
```

## Configuration — Override Classifier Weights

All confidence weights are public and configurable. No source-code changes needed:

```python
from prompt_compiler.infrastructure.config_store import RoleConfidenceConfig
from prompt_compiler.core.modules.role_intent.classifier import RoleIntentModule

# Tune weights to your use case
conf = RoleConfidenceConfig(
    code_block_confidence=1.0,       # Max confidence for fenced code blocks
    redundant_confidence=0.95,       # Duplicate sentence detection
    matched_role_confidence=0.85,    # Lower threshold for stricter classification
    ml_stub_confidence=0.95,         # ML model stub fallback
)

module = RoleIntentModule(conf=conf)
```

You can also override the training pipeline artifact location:

```python
from prompt_compiler.mlops.training_pipeline import ModelTrainingPipeline

pipeline = ModelTrainingPipeline(
    artifact_base_uri="s3://my-bucket/models",
    model_version="v2.0.0",
)
result = pipeline.run_training_job(dataset_path="data/training.jsonl")
```

## Development Setup

Requires Python 3.12+ and Poetry or uv.

```bash
# With Poetry
poetry install
poetry run pytest
poetry run python benchmarks/prompt_cleaning_benchmark.py

# With uv
uv sync
uv run pytest
```

## Architecture

See [the architecture overview](docs/architecture/overview.md) and [the prompt-cleaning module design](docs/modules/prompt-cleaning.md). The core is framework independent and exposes ports for adapters and future infrastructure.

## VS Code Extension

Start the local adapter, then follow [the extension guide](extensions/vscode-prompt-compiler/README.md). The extension provides a side-by-side original/compiled prompt view, rule audit trail, estimated token change, and a cost estimate based on your configured input-token price.

For public-release and multi-agent configuration instructions, see [the release guide](docs/releasing.md).

## Repository

**GitHub**: [https://github.com/SINGHBP29/LLM_Optimization_Layer](https://github.com/SINGHBP29/LLM_Optimization_Layer)

## Repository

**GitHub**: [https://github.com/SINGHBP29/LLM_Optimization_Layer](https://github.com/SINGHBP29/LLM_Optimization_Layer)

## Non-goals

- No LLM SDK, API client, proxy endpoint, or model invocation exists in this project.
- No prompt summarization or paraphrasing is performed.
- Workspace retrieval, static analysis, and ML classification are planned modules, not yet represented as false-complete implementations.

## Contributing

Pull requests are welcome. Please open an [issue](https://github.com/SINGHBP29/LLM_Optimization_Layer/issues) first to discuss any major changes.

## License

[MIT](LICENSE)
