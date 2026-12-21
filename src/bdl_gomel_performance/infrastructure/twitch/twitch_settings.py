"""Channel configuration for public Twitch chat ingestion."""

from typing import Annotated

from pydantic import StringConstraints
from pydantic_settings import BaseSettings, SettingsConfigDict


class TwitchSettings(BaseSettings):
    """Read the target channel from the environment or an explicit login.

    Attributes:
        channel: Twitch login of a public channel, configured as
            ``TWITCH_CHANNEL`` in the environment.
    """

    model_config = SettingsConfigDict(env_prefix="TWITCH_")

    channel: Annotated[
        str, StringConstraints(to_lower=True, pattern=r"^[a-zA-Z0-9_]+$")
    ] = "bdl_gomel"
