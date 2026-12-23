"""Preview live masked Twitch chat or analyze a single sample message."""

import argparse
import asyncio
import logging

from dishka import make_async_container
from structlog.typing import FilteringBoundLogger

from bdl_gomel_performance.analysis_provider import AnalysisProvider
from bdl_gomel_performance.application import AnalysisService
from bdl_gomel_performance.domain import ChatMessage, IBadWordMasker, LLMProviderError
from bdl_gomel_performance.infrastructure.masking import RegexMasker
from bdl_gomel_performance.infrastructure.twitch import TwitchClient, TwitchSettings
from bdl_gomel_performance.logging import LoggingProvider, configure_logging


async def _stream(
    client: TwitchClient,
    masker: IBadWordMasker,
    language: str,
    logger: FilteringBoundLogger,
    *,
    batch_size: int,
) -> None:
    """Keep reading Twitch while moderating a batch at a time."""
    backlog = asyncio.Queue[ChatMessage](maxsize=64)
    reported_overflow = False

    async def enqueue(message: ChatMessage) -> None:
        nonlocal reported_overflow
        if backlog.full():
            backlog.get_nowait()
            backlog.task_done()
            if not reported_overflow:
                logger.warning("preview_skipping_queued_chat", channel=client.channel)
                reported_overflow = True
        backlog.put_nowait(message)

    async def display() -> None:
        while True:
            try:
                batch = [await backlog.get()]
            except asyncio.QueueShutDown:
                return
            try:
                async with asyncio.timeout(1.5):
                    while len(batch) < batch_size:
                        batch.append(await backlog.get())
            except TimeoutError, asyncio.QueueShutDown:
                pass
            masked_batch = await masker.mask_batch(
                tuple(message.content for message in batch), language
            )
            for message, masked in zip(batch, masked_batch, strict=True):
                print(
                    f"[{message.sent_at:%H:%M:%S}] #{message.streamer} "
                    f"{message.author}: {masked!r}",
                    flush=True,
                )
                backlog.task_done()

    async with asyncio.TaskGroup() as tasks:
        tasks.create_task(display())
        await client.run_forever(enqueue)
        backlog.shutdown()


async def _preview_twitch(channel: str, language: str, *, regex_only: bool) -> None:
    """Open a guest Twitch session and use the selected masking pipeline."""
    settings = TwitchSettings(channel=channel)
    configure_logging()
    logging.getLogger("httpx").setLevel(logging.WARNING)
    providers = [LoggingProvider()]
    if not regex_only:
        providers.append(AnalysisProvider())
    container = make_async_container(*providers)
    try:
        logger = await container.get(FilteringBoundLogger)
        masker = RegexMasker() if regex_only else await container.get(IBadWordMasker)
        await _stream(
            TwitchClient(settings, logger=logger),
            masker,
            language,
            logger,
            batch_size=1 if regex_only else 16,
        )
    finally:
        await container.close()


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
    """Follow a public Twitch channel or analyze a single message."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "text",
        nargs="?",
        help="chat message to analyze",
    )
    parser.add_argument("--channel", metavar="LOGIN", help="stream masked Twitch chat")
    parser.add_argument(
        "--language",
        default="en",
        choices=("en", "ru", "pl", "ukr"),
        help="language hint",
    )
    parser.add_argument(
        "--regex-only", action="store_true", help="use local masking without a model"
    )
    args = parser.parse_args()
    if args.channel and args.text is not None:
        parser.error("Choose either --channel or a single chat message.")
    try:
        if args.channel:
            asyncio.run(
                _preview_twitch(args.channel, args.language, regex_only=args.regex_only)
            )
        else:
            text = (
                args.text if args.text is not None else "This game is fun, you asshole."
            )
            asyncio.run(_preview(text, args.language, regex_only=args.regex_only))
    except* KeyboardInterrupt:
        pass
    except* (LLMProviderError, ValueError) as errors:
        messages = dict.fromkeys(str(error) for error in errors.exceptions)
        parser.exit(1, "\n".join(messages) + "\n")


if __name__ == "__main__":
    main()
