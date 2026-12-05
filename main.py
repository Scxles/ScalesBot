import asyncio
import os
import traceback
from datetime import datetime

import discord
from colorama import Fore, Style, init
from discord.ext import commands, tasks
from dotenv import load_dotenv

init(autoreset=True)


load_dotenv()
TOKEN = os.getenv("TOKEN")
COGS_DIR = "cogs"

intents = discord.Intents.all()
intents.members = True
client = commands.AutoShardedBot(command_prefix="s!", shard_count=1, intents=intents)
client.remove_command("help")

def log(msg: str, level: str = "info"):
    time = datetime.now().strftime("%H:%M:%S")
    levels = {
        "info": Fore.CYAN + "[INFO]",
        "success": Fore.GREEN + "[SUCCESS]",
        "warn": Fore.YELLOW + "[WARN]",
        "error": Fore.RED + "[ERROR]",
        "critical": Fore.MAGENTA + "[CRITICAL]",
    }
    tag = levels.get(level, Fore.WHITE + "[LOG]")
    print(f"{Fore.BLACK}[{time}]{Style.RESET_ALL} {tag} {Fore.WHITE}{msg}{Style.RESET_ALL}")

status_messages = [
    "[s] | ScalesJr on YouTube",
    "⚙️ | Type /help for commands!"
]
status_index = 0

@tasks.loop(seconds=10)
async def update_status_loop():
    global status_index

    try:
        guild_count = len(client.guilds)
        latency = round(client.latency * 1000)
        latency_message = "📡 | Ping: 999+ms" if latency > 999 else f"📡 | Ping: {latency}ms"
        all_statuses = status_messages + [latency_message]
        current = all_statuses[status_index % len(all_statuses)].format(guild_count=guild_count)
        status_index += 1
        await client.change_presence(
            status=discord.Status.online,
            activity=discord.Activity(type=discord.ActivityType.watching, name=current)
        )
    except Exception as e:  # noqa: BLE001 - keep the background status loop alive
        log(f"Status update failed: {e}", "error")

async def load_cogs():
    if not os.path.isdir(COGS_DIR):
        log(f"Cog directory '{COGS_DIR}' does not exist.", "critical")
        return

    loaded = 0
    failed = 0

    log("Loading cogs...", "info")

    for filename in sorted(os.listdir(COGS_DIR)):
        if not filename.endswith(".py") or filename.startswith("_"):
            continue

        extension = f"{COGS_DIR}.{filename[:-3]}"

        try:
            await client.load_extension(extension)
            log(f"Loaded {extension}", "success")
            loaded += 1

        except (
            ImportError,
            ModuleNotFoundError,
            AttributeError,
            TypeError,
            commands.ExtensionError,
        ) as e:
            log(f"Failed to load {extension}: {e}", "error")
            traceback.print_exc()
            failed += 1

    log(
        f"Cog loading complete: {loaded} loaded, {failed} failed.",
        "success" if failed == 0 else "warn",
    )

@client.event
async def on_ready():
    if client.user:
        log(f"System online as {client.user} ({client.user.id})", "success")
    log(f"Connected to {len(client.guilds)} guilds.", "info")

    try:
        synced = await client.tree.sync()
        log(f"Slash commands synced: {len(synced)}", "success")
    except Exception as e:  # noqa: BLE001 - log sync failures without stopping the bot
        log(f"Command sync failed: {e}", "error")

    if not update_status_loop.is_running():
        update_status_loop.start()


async def main():
    if not TOKEN:
        log("TOKEN is missing from your .env file.", "critical")
        return

    log("Starting ScalesBot...", "info")

    try:
        await load_cogs()

        await client.start(TOKEN)

    except discord.LoginFailure:
        log("Invalid Discord bot token.", "critical")

    except discord.PrivilegedIntentsRequired:
        log("Missing privileged intents in Discord Developer Portal.", "critical")

    except discord.HTTPException as e:
        log(f"Discord HTTP error: {e}", "error")

    except KeyboardInterrupt:
        log("Shutdown requested.", "warn")

    except (discord.DiscordException, OSError, RuntimeError, ValueError) as e:
        log(f"Unexpected startup error: {e}", "critical")
        traceback.print_exc()

    finally:
        if not client.is_closed():
            await client.close()

        log("ScalesBot has shut down.", "info")


if __name__ == "__main__":
    asyncio.run(main())
