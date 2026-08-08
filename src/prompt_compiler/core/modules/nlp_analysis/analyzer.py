"""Module B: NLP Analysis Module (Step 3: POS Tagging, Dependency Parsing, NER, Lemmatization, Chunking)."""

from __future__ import annotations

import re
from typing import Any
from prompt_compiler.core.domain.models import PromptUnit

_NOUNS = {"rag", "python", "example", "terms", "math", "beginner", "auth", "api", "code"}
_VERBS = {"explain", "keep", "give", "use", "avoid", "fix", "include", "build", "create"}


class NLPAnalysisModule:
    """Step 3: Linguistic Analysis Module."""

    def process(self, units: list[PromptUnit]) -> list[PromptUnit]:
        for unit in units:
            if unit.is_code:
                continue

            # 3.1 POS Tagging & 3.4 Lemmatization
            pos_tags: list[tuple[str, str]] = []
            for token in unit.tokens:
                lower = token.lower()
                if lower in _VERBS:
                    pos_tags.append((token, "VERB"))
                elif lower in _NOUNS:
                    pos_tags.append((token, "NOUN"))
                elif lower in {"simple", "advanced", "detail", "short"}:
                    pos_tags.append((token, "ADJ"))
                elif lower in {"not", "don't", "avoid", "never"}:
                    pos_tags.append((token, "NEG"))
                else:
                    pos_tags.append((token, "X"))
            unit.pos_tags = pos_tags

            # 3.3 Named Entity Recognition (NER)
            entities: list[tuple[str, str]] = []
            for token in unit.tokens:
                if token.isupper() and len(token) > 1:
                    entities.append((token, "TECH_TERM"))
                elif token.lower() in {"rag", "python", "fastapi", "redis", "docker"}:
                    entities.append((token, "TECH_TERM"))
            unit.entities = entities

            # 3.2 Dependency Parsing Stub
            deps: list[dict[str, Any]] = []
            if unit.tokens:
                root = unit.tokens[0]
                deps.append({"word": root, "dep": "ROOT", "head": None})
                for child in unit.tokens[1:]:
                    deps.append({"word": child, "dep": "dep", "head": root})
            unit.dependency_tree = deps

        return units
