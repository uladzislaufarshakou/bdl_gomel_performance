"""Preview Phase 4 chat masking, toxicity scoring, and topic extraction."""

import argparse
import asyncio

from dishka import make_async_container

from bdl_gomel_performance.analysis_provider import AnalysisProvider
from bdl_gomel_performance.application import AnalysisService
from bdl_gomel_performance.domain import ChatMessage, LLMProviderError
from bdl_gomel_performance.infrastructure.masking import RegexMasker


async def _preview(text: str, language: str, *, regex_only: bool) -> None:
    """Run the requested analysis and print the results."""
    if regex_only:
        masked = await RegexMasker().mask(text, language)
        print(f"Masked: {masked!r}")
        return

    container = make_async_container(AnalysisProvider())
    try:
        service = await container.get(AnalysisService)
        message = ChatMessage.create("preview", "viewer", text)
        enriched, result = await service.analyze(message, language)
    finally:
        await container.close()

    print(f"Provider: {result.provider}")
    print(f"Masked: {enriched.masked_content!r}")
    print(f"Toxicity: {result.toxicity_score:.3f} ({result.toxicity_level.level})")
    print(f"Topics: {[topic.name for topic in result.topics]!r}")


def main() -> None:
    """Analyze the supplied chat text or a sample message."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "text",
        nargs="?",
        default="This game is fun, you asshole.",
        help="chat message to analyze",
    )
    parser.add_argument(
        "--language",
        default="en",
        choices=("en", "ru", "pl", "ukr"),
        help="language hint",
    )
    parser.add_argument(
        "--regex-only", action="store_true", help="test local masking without a model"
    )
    args = parser.parse_args()
    try:
        asyncio.run(_preview(args.text, args.language, regex_only=args.regex_only))
    except* (LLMProviderError, ValueError) as errors:
        messages = dict.fromkeys(str(error) for error in errors.exceptions)
        parser.exit(1, "\n".join(messages) + "\n")


if __name__ == "__main__":
    main()
