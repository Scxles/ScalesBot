<p align="center">
  <img src="assets/icon.png" alt="ScalesBot icon" width="200" height="200">
</p>

<h1 align="center">ScalesBot</h1>

<p align="center">
  A modular Discord bot for moderation, voice channel tools, utilities, mini-games, and anti-raid protection.<br>
  Built with <code>discord.py</code> and managed with <code>uv</code>.
</p>

<p align="center">
  <a href="#installation"><img src="https://img.shields.io/badge/Python-3.13%2B-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white" alt="Python 3.13 or newer"></a>
  <a href="https://docs.astral.sh/uv/"><img src="https://img.shields.io/badge/uv-managed-DE5FE9?style=for-the-badge&amp;logo=uv&amp;logoColor=white" alt="Managed with uv"></a>
</p>

<p align="center">
  <a href="https://github.com/Scxles/ScalesBot/actions/workflows/lint.yml"><img src="https://img.shields.io/badge/CI-Ruff%20%26%20Pyright-D7FF64?style=for-the-badge&amp;logo=githubactions&amp;logoColor=222" alt="Ruff and Pyright checks"></a>
</p>

<p align="center">
  <a href="#installation">Installation</a> &middot;
  <a href="#configuration">Configuration</a> &middot;
  <a href="#commands">Commands</a> &middot;
  <a href="#creating-a-cog">Cogs</a>
</p>

---

## Features

- **Modular Cogs** — Commands and features are organized in `cogs/` and loaded at startup.
- **Moderation** — Warnings, timeouts, kicks, bans, and moderation log setup.
- **Voice tools** — Move, mute, deafen, and disconnect members in voice channels.
- **Community utilities** — Member and server information, avatars, uptime, and bot status.
- **Mini-games and anti-raid** — Casual commands and a configurable lockdown command.
- **Developer tools** — Update and reload commands for the configured developer role.
- **Error handling and console logs** — Reports command errors, extension load results, and connection status.

## Installation

You need Python 3.13 or newer, [uv](https://docs.astral.sh/uv/getting-started/installation/), and a Discord application with a bot user.

Clone the repository and install its dependencies:

```bash
git clone https://github.com/Scxles/ScalesBot.git
cd ScalesBot
uv sync
```

## Configuration

Create a `.env` file in the project root and add your bot token:

```dotenv
TOKEN=YOUR_DISCORD_BOT_TOKEN
```

Keep the token private. The repository's `.gitignore` excludes `.env` and the local virtual environment.

Command access settings are in `data/config.json`. The allowed guild and channel lists are unrestricted when empty. `disable_in_dms` controls whether commands that use the shared command check can run in direct messages.

Enable the privileged intents requested in `main.py` in the Discord Developer Portal. Invite ScalesBot with the application commands scope and grant only the server permissions its enabled moderation and voice commands need.

## Run ScalesBot

Start the bot from the project root:

```bash
uv run python main.py
```

On startup, ScalesBot loads Python extensions from `cogs/` and syncs its slash commands. Use `/help` in Discord to browse commands by category.

## Commands

The `/help` command in Discord is the current command reference. It includes these categories:

- **Moderation** — Warnings, timeouts, member actions, log setup, and anti-raid lockdown.
- **Voice tools** — Moving, muting, deafening, and disconnecting members.
- **Utility** — Ping, uptime, bot information, member details, server details, and avatars.
- **Mini-games** — Coin flip, dice, 8-ball, rock-paper-scissors, trivia, and number guessing.
- **Developer tools** — Update and extension maintenance commands. Some require the configured developer role.

## Creating a Cog

ScalesBot discovers Python files in `cogs/` at startup. A cog should subclass `commands.Cog` and provide an asynchronous `setup(bot)` function:

```python
from discord.ext import commands


class ExampleCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print("ExampleCog is ready")


async def setup(bot: commands.Bot):
    await bot.add_cog(ExampleCog(bot))
```

Save the file as `cogs/example.py`. It will load the next time ScalesBot starts.

## Development

GitHub Actions runs Ruff and Pyright on pushes to `main` and pull requests. Run the same checks locally with:

```bash
uvx ruff check .
uv run pyright .
```

---

<p align="center">
  <strong>ScalesBot</strong> &mdash; Modular tools for Discord communities.
</p>
