"""Verify multilingual masking and the AI fallback's redaction checks."""

from unittest.mock import AsyncMock, Mock, call

import pytest

from bdl_gomel_performance.domain import ILLMProvider, LLMProviderError
from bdl_gomel_performance.infrastructure.masking import (
    AIMasker,
    BadWordMaskerImpl,
    RegexMasker,
)


@pytest.mark.parametrize(
    ("text", "expected", "language"),
    [
        ("wow, Boobs!", "wow, *****!", "en"),
        ("вот блядь!", "вот *****!", "ru"),
        ("ты бы проебал", "ты бы *******", "ru"),
        ("no kurwą", "no *****", "pl"),
        ("це гівно!", "це *****!", "ukr"),
        ("блядь kurwa гівно b00bs", "***** ***** ***** *****", "en"),
        (
            "b o o b s ＢＯＯＢＳ bοоbs b\u200boobs",
            "********* ***** ***** ******",
            "ru",
        ),
        ("f.u.c.k f*ck", "******* ****", "en"),
        ("go\u0301wno", "******", "pl"),
        (
            "hello class grass bookshelf dickens",
            "hello class grass bookshelf dickens",
            "en",
        ),
        ("", "", "ukr"),
    ],
)
async def test_regex_masking(text: str, expected: str, language: str) -> None:
    """Handle varied spellings and retain unmasked source characters."""
    assert await RegexMasker().mask(text, language) == expected


async def test_masking_uses_ai_after_local_redaction() -> None:
    """Send only the locally redacted version to the fallback model."""
    provider = Mock(spec=ILLMProvider)
    provider.mask_bad_words = AsyncMock(return_value="***** ****** chat")
    masker = BadWordMaskerImpl(RegexMasker(), AIMasker(provider))

    assert await masker.mask("boobs subtle chat", "ru") == "***** ****** chat"
    provider.mask_bad_words.assert_awaited_once_with("***** subtle chat", "ru")
    assert await masker.mask("boobs  ") == "*****  "
    assert provider.mask_bad_words.await_count == 1


async def test_batch_recovers_only_unverified_messages_on_retry() -> None:
    """Keep local redactions and retry the entries that failed AI verification."""
    provider = Mock(spec=ILLMProvider)
    provider.mask_bad_words_batch = AsyncMock(side_effect=[("hello", None), ("*****",)])
    masker = BadWordMaskerImpl(RegexMasker(), AIMasker(provider))

    assert await masker.mask_batch(("hello", "boobs", "idiot"), "en") == (
        "hello",
        "*****",
        "*****",
    )
    assert provider.mask_bad_words_batch.await_args_list == [
        call(("hello", "idiot"), "en"),
        call(("idiot",), "en"),
    ]


@pytest.mark.parametrize(
    "model_output", ["boobs hello", "rewritten", "***** world", None]
)
async def test_ai_masker_hides_unusable_output(model_output: str | None) -> None:
    """Hide input when the model would reveal or alter original characters."""
    provider = Mock(spec=ILLMProvider)
    provider.mask_bad_words = AsyncMock(return_value=model_output)
    if model_output is None:
        provider.mask_bad_words.side_effect = LLMProviderError("endpoint unavailable")

    assert await AIMasker(provider).mask("***** hello") == "[message hidden]"
