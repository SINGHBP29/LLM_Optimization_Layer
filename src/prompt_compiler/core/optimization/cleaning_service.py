"""Deterministic implementation of the prompt-cleaning use case."""

from __future__ import annotations

import re

from .domain import ChangeKind, CleaningChange, CleaningPolicy, CleaningResult, CodeBlock

_FENCE_PATTERN = re.compile(
    r"(?P<raw>```(?P<language>[^\r\n`]*)\r?\n(?P<content>.*?)(?:\r?\n)?```)", re.DOTALL
)
_SENTENCE_PATTERN = re.compile(r"[^.!?\n]+[.!?]+|[^.!?\n]+$", re.MULTILINE)
_SPACE_PATTERN = re.compile(r"[ \t]+")
_BLANK_LINES_PATTERN = re.compile(r"\n{3,}")
_SAFE_FILLER_PREFIXES = (
    "could you please ",
    "can you please ",
    "please ",
)


class PromptCleaningService:
    """Conservative cleaner that never summarizes, translates, or paraphrases input."""

    def clean(self, prompt: str, policy: CleaningPolicy | None = None) -> CleaningResult:
        if not isinstance(prompt, str):
            raise TypeError("prompt must be a string")

        active_policy = policy or CleaningPolicy()
        blocks: list[CodeBlock] = []
        changes: list[CleaningChange] = []
        segments: list[str] = []
        cursor = 0

        for match in _FENCE_PATTERN.finditer(prompt):
            prose_before_block = prompt[cursor : match.start()]
            segments.append(self._clean_prose(prose_before_block, active_policy, changes))
            language = match.group("language").strip() or None
            content = match.group("content")
            blocks.append(CodeBlock(language=language, content=content))
            # The raw fence is deliberately returned unchanged. This includes
            # line endings and the presence (or absence) of a final newline.
            segments.append(match.group("raw"))
            cursor = match.end()

        segments.append(self._clean_prose(prompt[cursor:], active_policy, changes))
        cleaned = "".join(segments).strip()
        return CleaningResult(
            original=prompt,
            cleaned=cleaned,
            code_blocks=tuple(blocks),
            changes=tuple(changes),
        )

    def _clean_prose(
        self, prose: str, policy: CleaningPolicy, changes: list[CleaningChange]
    ) -> str:
        normalized = _SPACE_PATTERN.sub(" ", prose)
        normalized = _BLANK_LINES_PATTERN.sub("\n\n", normalized)
        if normalized != prose:
            changes.append(
                CleaningChange(ChangeKind.WHITESPACE_NORMALIZED, "normalized prose spacing")
            )

        if policy.remove_safe_filler_prefixes:
            normalized = self._remove_filler_prefixes(normalized, changes)
        if policy.remove_duplicate_sentences:
            normalized = self._remove_duplicate_sentences(normalized, changes)
        return normalized

    @staticmethod
    def _remove_filler_prefixes(text: str, changes: list[CleaningChange]) -> str:
        def replace(match: re.Match[str]) -> str:
            prefix = match.group(0)
            if prefix.lower() in _SAFE_FILLER_PREFIXES:
                changes.append(CleaningChange(ChangeKind.FILLER_PREFIX_REMOVED, prefix.strip()))
                return ""
            return prefix

        return re.sub(r"(?im)(?<!\S)(?:could you please |can you please |please )", replace, text)

    @staticmethod
    def _remove_duplicate_sentences(text: str, changes: list[CleaningChange]) -> str:
        seen: set[str] = set()
        retained: list[str] = []
        last_index = 0
        for match in _SENTENCE_PATTERN.finditer(text):
            retained.append(text[last_index : match.start()])
            sentence = match.group(0)
            key = _SPACE_PATTERN.sub(" ", sentence).strip().casefold()
            if key and key in seen:
                changes.append(
                    CleaningChange(ChangeKind.DUPLICATE_SENTENCE_REMOVED, sentence.strip())
                )
            else:
                seen.add(key)
                retained.append(sentence)
            last_index = match.end()
        retained.append(text[last_index:])
        return "".join(retained)
