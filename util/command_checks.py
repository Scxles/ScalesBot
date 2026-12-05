import json
from pathlib import Path

import discord
from discord import app_commands

CONFIG_PATH = Path(__file__).resolve().parents[1] / "data" / "config.json"


def command_enabled():
    """Restrict commands using the optional guild/channel settings in config."""

    async def predicate(interaction: discord.Interaction) -> bool:
        try:
            with CONFIG_PATH.open(encoding="utf-8") as config_file:
                config = json.load(config_file)
        except (OSError, json.JSONDecodeError):
            return True

        settings = config.get("commands", {})
        if interaction.guild is None:
            return not settings.get("disable_in_dms", False)

        guild_ids = {int(value) for value in settings.get("allowed_guild_ids", [])}
        channel_ids = {int(value) for value in settings.get("allowed_channel_ids", [])}
        if guild_ids and interaction.guild.id not in guild_ids:
            return False
        return not channel_ids or interaction.channel_id in channel_ids

    return app_commands.check(predicate)
