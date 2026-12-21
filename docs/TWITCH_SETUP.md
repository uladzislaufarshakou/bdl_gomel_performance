# Twitch chat preview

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
