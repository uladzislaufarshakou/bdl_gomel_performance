# Twitch chat preview

## Live masked chat

Configure your LLM connection in `.env`, then run this from the project root:

```sh
uv run scripts/preview_chat_analysis.py --channel streamer_login
```

New messages appear in arrival order after masking. The AI preview collects chat for up to 1.5 seconds and checks up to 16 messages per request. Requests to NVIDIA are spaced at least two seconds apart. If the provider returns HTTP 429, the preview logs `chat_moderation_rate_limited` and waits before retrying. Messages that still fail verification show as `[message hidden]`. The preview skips older queued messages if a burst exceeds its moderation capacity. Run with `--regex-only` for local masking without a model. Press Ctrl+C to stop.

## Raw ingestion preview

Run this from the project root using the login from a public Twitch channel URL.

```sh
uv run python scripts/preview_twitch_chat.py streamer_login
```

The preview opens a read-only guest IRC session over a secure WebSocket. The only input is the channel login. Application runners can pass `channel` to `TwitchSettings` or set the required login through `TWITCH_CHANNEL`.

Wait for `twitch_irc_joined`. New messages appear as they are sent. If the channel is quiet, send a message from Twitch and look for the matching line in your terminal. Press Ctrl+C to stop.

```text
[19:42:11] chat:streamer_login viewer_name: 'hello chat'
```

Twitch IRC → `TwitchClient` → `ChatIngestionService` → repository → terminal publish callback. This is a developer preview of raw chat. It uses an in-memory repository by default. To retain messages between runs, [prepare Postgres](POSTGRES_SETUP.md) and add `--postgres`.
