"""Micro-benchmark for the first module; run with `python benchmarks/prompt_cleaning_benchmark.py`."""

from __future__ import annotations

from timeit import timeit

from prompt_compiler.core.cleaning import PromptCleaningService

PROMPT = ("Please   fix the authentication bug. Fix the authentication bug.\n" * 100) + (
    "```python\ndef authenticate(token):\n    return token is not None\n```"
)


if __name__ == "__main__":
    cleaner = PromptCleaningService()
    iterations = 1_000
    elapsed = timeit(lambda: cleaner.clean(PROMPT), number=iterations)
    print(f"{iterations / elapsed:.0f} prompts/second ({elapsed / iterations * 1_000:.3f} ms/prompt)")
