# Twitch chat setup

1. Register a Twitch developer application and set its OAuth redirect URL to `http://localhost:3000` for the Twitch CLI. [Twitch app registration](https://dev.twitch.tv/docs/authentication/register-app/)
2. Configure the Twitch CLI with the application's Client ID and secret. Authorize the read-only chat scope using your regular Twitch account. [Twitch CLI token guide](https://dev.twitch.tv/docs/cli/token-command/)

   ```sh
   twitch configure
   twitch token --user-token --scopes user:read:chat
   ```

3. Use your Client ID for `TWITCH_CLIENT_ID`, the user access token for `TWITCH_OAUTH_TOKEN`, and the target channel's login for `TWITCH_CHANNEL`. Export them in the process environment or save them in an ignored local `.env` and use `uv run --env-file .env` to launch a local check. The app validates the token at startup and during long-running connections. Replace the configured token and restart the client when it expires or is revoked.

## Live smoke test

Run this from the project root and send a message in the configured channel.

```sh
uv run --env-file .env python - <<'PY'
import asyncio

from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.infrastructure.twitch import TwitchClient, TwitchSettings


async def main() -> None:
    client = TwitchClient(TwitchSettings())

    async def on_message(message: ChatMessage) -> None:
        print(f"{message.streamer} / {message.author} / {message.message_id}")
        await client.disconnect()

    await asyncio.wait_for(client.run_forever(on_message), timeout=60)


asyncio.run(main())
PY
```
