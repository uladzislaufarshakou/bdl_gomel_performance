# Twitch chat preview

Run this from the project root using the login from a public Twitch channel URL.

```sh
uv run python scripts/preview_twitch_chat.py streamer_login
```

The preview opens a read-only guest IRC session over a secure WebSocket. The only input is the channel login. For application runners that construct `TwitchSettings()`, `TWITCH_CHANNEL` sets the default channel through the environment.

Wait for `twitch_irc_joined`. New messages appear as they are sent. If the channel is quiet, send a message from Twitch and look for the matching line in your terminal. Press Ctrl+C to stop.

```text
[19:42:11] chat:streamer_login viewer_name: 'hello chat'
```

Twitch IRC → `TwitchClient` → `ChatIngestionService` → in-memory repository → terminal publish callback. This is a developer preview of raw chat. The application will use a Postgres repository for persistence and Redis to deliver chat to the web UI.
