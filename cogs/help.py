import discord
from discord import app_commands
from discord.ext import commands


class HelpCommand(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    def build_embed(self, category: str) -> discord.Embed:
        embed = discord.Embed(
            title="📖 • ScalesBot's Commands & Features",
            color=discord.Color.magenta()
        )

        if category in ("all", "moderation"):
            embed.add_field(
                name="📌 Moderation Tools",
                value=(
                    "• `/mute <user> <duration> [reason]` — Temporarily mute a user.\n"
                    "• `/warn <user> <reason>` — Warn a member.\n"
                    "• `/warnings <user>` — Show warnings for a user.\n"
                    "• `/delwarn <warning_id>` — Delete a specific warning.\n"
                    "• `/clearwarns <user>` — Clear all warnings for a user.\n"
                    "• `/kick <user> [reason]` — Kick a member.\n"
                    "• `/ban <user> [reason]` — Ban a member.\n"
                    "• `/unban <user>` — Unban a previously banned user.\n"
                    "• `/setlogs <channel>` — Set ScalesBot's moderation log channel.\n"
                    "• `/antiraid <on|off> [reason]` — Enable or disable anti-raid lockdown."
                ),
                inline=False
            )


        if category in ("all", "vc"):
            embed.add_field(
                name="🔊 VC Tools",
                value=(
                    "• `/move <user> <target_vc>` — Move a user to another voice channel.\n"
                    "• `/vc_mute <user>` — Server mute a user in VC.\n"
                    "• `/vc_unmute <user>` — Unmute a user in VC.\n"
                    "• `/deafen <user>` — Server deafen a user.\n"
                    "• `/undeafen <user>` — Undeafen a user.\n"
                    "• `/kickvc <user>` — Disconnect a user from voice chat."
                ),
                inline=False
            )

        if category in ("all", "utility"):
            embed.add_field(
                name="💡 Utility Commands",
                value=(
                    "• `/whois <user>` — View detailed info about a member.\n"
                    "• `/serverinfo` — Show info about the current server.\n"
                    "• `/userinfo <user>` — Display account details.\n"
                    "• `/avatar <user>` — View a user's avatar or banner.\n"
                    "• `/ping` — Check bot latency.\n"
                    "• `/uptime` — Show how long ScalesBot's been online.\n"
                    "• `/botinfo` — Display system stats and command info."
                ),
                inline=False
            )

        if category in ("all", "minigames"):
            embed.add_field(
                name="🎮 Mini-Games & Fun",
                value=(
                    "• `/coinflip` — Flip a coin.\n"
                    "• `/dice [sides]` — Roll a dice (default 6 sides).\n"
                    "• `/8ball <question>` — Ask the magic 8-ball.\n"
                    "• `/rps <choice>` — Play Rock, Paper, Scissors against ScalesBot.\n"
                    "• `/trivia` — Answer a random trivia question.\n"
                    "• `/guessnumber` — Guess a number between 1-100."
                ),
                inline=False
            )

        if category in ("all", "developer"):
            embed.add_field(
                name="🛠️ Developer Tools",
                value=(
                    "• `/update` — Pull updates and restart ScalesBot.\n"
                    "• `/update_commits` — View recent repository commits.\n"
                    "• `/update_test` — Preview update behavior.\n"
                    "• `/update_reload` — Reload bot extensions.\n"
                    "• `/update_status` — View version, branch, and uptime.\n"
                    "• `/update_info` — View update details.\n"
                    "Update, commit, test, and reload commands require the developer role."
                ),
                inline=False
            )


        embed.set_footer(text="Need help? Ask a server moderator.")
        return embed

    @app_commands.command(name="help", description="Get a list of ScalesBot's available commands")
    @app_commands.describe(category="Pick a category to view its commands")
    @app_commands.choices(category=[
        app_commands.Choice(name="All", value="all"),
        app_commands.Choice(name="Moderation", value="moderation"),
        app_commands.Choice(name="VC Tools", value="vc"),
        app_commands.Choice(name="Utility", value="utility"),
        app_commands.Choice(name="Mini-Games", value="minigames"),
        app_commands.Choice(name="Developer Tools", value="developer"),
    ])
    async def help(
        self,
        interaction: discord.Interaction,
        category: app_commands.Choice[str] | None = None,
    ):
        selected_category = category.value if category else "all"
        embed = self.build_embed(selected_category)
        view = HelpView(self)
        await interaction.response.send_message(embed=embed, view=view, ephemeral=False)


class HelpView(discord.ui.View):
    def __init__(self, cog: HelpCommand):
        super().__init__(timeout=120)
        self.cog = cog

    @discord.ui.select(
        placeholder="Select a command category...",
        min_values=1,
        max_values=1,
        options=[
            discord.SelectOption(label="All", value="all", emoji="📖"),
            discord.SelectOption(label="Moderation", value="moderation", emoji="📌"),
            discord.SelectOption(label="VC Tools", value="vc", emoji="🔊"),
            discord.SelectOption(label="Utility", value="utility", emoji="💡"),
            discord.SelectOption(label="Mini-Games & Fun", value="minigames", emoji="🎮"),
            discord.SelectOption(label="Developer Tools", value="developer", emoji="🛠️"),
        ]
    )
    async def select_callback(self, interaction: discord.Interaction, select: discord.ui.Select):
        value = select.values[0]
        embed = self.cog.build_embed(value)
        await interaction.response.edit_message(embed=embed, view=self)

    async def on_timeout(self):
        for child in self.children:
            if isinstance(child, (discord.ui.Button, discord.ui.Select)):
                child.disabled = True


async def setup(bot: commands.Bot):
    await bot.add_cog(HelpCommand(bot))
