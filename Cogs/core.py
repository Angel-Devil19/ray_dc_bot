import discord
from discord.ext import commands
from discord import app_commands

class Core(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    # Prefix command ?ping
    @commands.command(name="ping")
    async def ping_prefix(self, ctx: commands.Context):
        ms = round(self.bot.latency * 1000)
        await ctx.reply(f"Pong! {ms}ms")

    # Slash command /ping
    @app_commands.command(name="ping", description="Check bot latency")
    async def ping_slash(self, interaction: discord.Interaction):
        ms = round(self.bot.latency * 1000)
        await interaction.response.send_message(f"Pong! {ms}ms")

async def setup(bot: commands.Bot):
    await bot.add_cog(Core(bot))
