# Twitch chat setup

1. Register a Twitch developer application and set its OAuth redirect URL to `http://localhost:3000` for the Twitch CLI. [Twitch app registration](https://dev.twitch.tv/docs/authentication/register-app/)
2. Configure the Twitch CLI with the application's Client ID and secret. Authorize the read-only chat scope using your regular Twitch account. [Twitch CLI token guide](https://dev.twitch.tv/docs/cli/token-command/)

   ```sh
   twitch configure
   twitch token --user-token --scopes user:read:chat
   ```

3. Use your Client ID for `TWITCH_CLIENT_ID`, the user access token for `TWITCH_OAUTH_TOKEN`, and the target channel's login for `TWITCH_CHANNEL`. Export them in the process environment or save them in an ignored local `.env` and use `uv run --env-file .env` to launch a local check. The app validates the token at startup and during long-running connections. Replace the configured token and restart the client when it expires or is revoked.

## Live terminal preview

Save `TWITCH_CLIENT_ID` and `TWITCH_OAUTH_TOKEN` in your local `.env`. From the project root, run the preview with the login from a Twitch channel URL. The command argument selects the channel for this run.

```sh
uv run --env-file .env python scripts/preview_twitch_chat.py streamer_login
```

Wait for `twitch_eventsub_subscribed`. New messages appear as they are sent. If the channel is quiet, send a message from Twitch and look for the matching line in your terminal. Press Ctrl+C to stop.

```text
[19:42:11] chat:streamer_login viewer_name: 'hello chat'
```

The path is Twitch EventSub → `TwitchClient` → `ChatIngestionService` → in-memory repository → terminal publish callback. This is a developer preview of raw chat. The application will use a Postgres repository for persistence and Redis to deliver chat to the web UI.
