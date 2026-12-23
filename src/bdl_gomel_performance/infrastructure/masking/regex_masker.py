"""Deterministic masking across supported languages and common altered spellings."""

import re
import unicodedata
from itertools import chain

from bdl_gomel_performance.domain import IBadWordMasker

from .word_lists import WORDS_BY_LANGUAGE

_CHARACTER_GROUPS: tuple[str, ...] = (
    "aаα4@",
    "bв8",
    "cс",
    "eе3",
    "hн",
    "iі1!",
    "kк",
    "mм",
    "oоο0",
    "pр",
    "s5$",
    "tт7",
    "xх",
    "yу",
)
_CHARACTER_PATTERNS: dict[str, str] = {
    char: f"[{re.escape(group)}]" for group in _CHARACTER_GROUPS for char in group
}
_SEPARATORS = r"[\s._*·‐‑–—-]*"


def _normalize(text: str) -> tuple[str, list[int], list[int]]:
    """Return folded text and the corresponding source character ranges."""
    characters: list[str] = []
    starts: list[int] = []
    ends: list[int] = []
    for index, character in enumerate(text):
        folded = unicodedata.normalize("NFKD", character.casefold()).casefold()
        for part in folded:
            category = unicodedata.category(part)
            if category.startswith("M"):
                if ends:
                    ends[-1] = index + 1
            elif category != "Cf":
                characters.append("l" if part == "ł" else part)
                starts.append(index)
                ends.append(index + 1)
    return "".join(characters), starts, ends


def _compile_pattern() -> re.Pattern[str]:
    """Compile the lexicons once with whole-word boundaries and character variants."""
    words = {
        _normalize(word)[0] for word in chain.from_iterable(WORDS_BY_LANGUAGE.values())
    }
    alternatives = [
        _SEPARATORS.join(
            _CHARACTER_PATTERNS.get(char, re.escape(char)) for char in word
        )
        for word in sorted(words, key=lambda word: (-len(word), word))
    ]
    return re.compile(r"(?<![^\W_])(?:" + "|".join(alternatives) + r")(?![^\W_])")


class RegexMasker(IBadWordMasker):
    """Redact profane words while preserving the original layout and other text."""

    _pattern: re.Pattern[str] = _compile_pattern()

    async def mask(self, text: str, language: str = "en") -> str:
        """Check all four lexicons, including when chat mixes languages."""
        normalized, starts, ends = _normalize(text)
        masked = list(text)
        for match in self._pattern.finditer(normalized):
            start = starts[match.start()]
            end = ends[match.end() - 1]
            masked[start:end] = "*" * (end - start)
        return "".join(masked)
