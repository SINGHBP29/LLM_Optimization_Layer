"""Response Management: Response Parser & Citation Tracker."""

from __future__ import annotations

from dataclasses import dataclass, field
import re


@dataclass
class ParsedResponse:
    """Structured response container."""

    raw_response: str
    content: str
    citations: list[str] = field(default_factory=list)
    code_snippets: list[str] = field(default_factory=list)


class ResponseParser:
    """Parses LLM response, extracts citations and code blocks."""

    def parse(self, response_text: str) -> ParsedResponse:
        citations = re.findall(r"\[(?:Source|Citation):\s*([^\]]+)\]", response_text, re.I)
        code_snippets = re.findall(r"```[^\n]*\n(.*?)```", response_text, re.DOTALL)
        return ParsedResponse(
            raw_response=response_text,
            content=response_text,
            citations=citations,
            code_snippets=code_snippets,
        )
