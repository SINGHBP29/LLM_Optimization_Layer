"""Module A: NLP-Driven Preprocessing Module.

Uses NLTK Punkt sentence tokenizer for automatic sentence boundary detection.
No regex for sentence splitting — boundaries are learned from statistical language models.
"""

from __future__ import annotations

import re
from prompt_compiler.core.domain.models import PromptUnit

# NLTK lazy-loaded
_nltk_loaded = False
_sent_tokenize = None
_word_tokenize = None
_FENCE_PATTERN = re.compile(
    r"(?P<raw>```(?P<language>[^\r\n`]*)\r?\n(?P<content>.*?)(?:\r?\n)?```)", re.DOTALL
)


def _load_nltk() -> None:
    global _nltk_loaded, _sent_tokenize, _word_tokenize
    if not _nltk_loaded:
        import nltk
        from nltk.tokenize import sent_tokenize, word_tokenize
        _sent_tokenize = sent_tokenize
        _word_tokenize = word_tokenize
        _nltk_loaded = True


class PreprocessingModule:
    """Step 2: Preprocessing using NLTK statistical sentence tokenizer."""

    def process(self, prompt: str) -> list[PromptUnit]:
        if not isinstance(prompt, str):
            raise TypeError("prompt must be a string")

        _load_nltk()

        units: list[PromptUnit] = []
        cursor = 0
        unit_id = 0

        # Extract fenced code blocks first (preserve byte-for-byte)
        for match in _FENCE_PATTERN.finditer(prompt):
            prose_before = prompt[cursor: match.start()]
            if prose_before.strip():
                units.extend(self._process_prose(prose_before, unit_id))
                unit_id = len(units)

            raw_code = match.group("raw")
            language = match.group("language").strip() or None
            units.append(PromptUnit(
                id=unit_id,
                text=raw_code,
                raw_text=raw_code,
                is_code=True,
                code_language=language,
                start_idx=match.start(),
                end_idx=match.end(),
                tokens=_word_tokenize(match.group("content")),
            ))
            unit_id += 1
            cursor = match.end()

        remaining = prompt[cursor:]
        if remaining.strip():
            units.extend(self._process_prose(remaining, unit_id))

        return units

    def _process_prose(self, prose: str, start_id: int) -> list[PromptUnit]:
        """Split prose into sentences using NLTK Punkt (statistical, not regex)."""
        units: list[PromptUnit] = []
        uid = start_id

        # NLTK Punkt sentence boundary detection
        sentences = _sent_tokenize(prose.strip())
        for sent in sentences:
            sent = sent.strip()
            if not sent:
                continue
            tokens = _word_tokenize(sent)
            units.append(PromptUnit(
                id=uid,
                text=sent,
                raw_text=sent,
                is_code=False,
                tokens=tokens,
            ))
            uid += 1
        return units
