import os
import datetime
from disnake.ext import commands
from disnake.ext.commands import InteractionBot
from dotenv import load_dotenv
import config
import sqlite3
import disnake

load_dotenv()

bot = InteractionBot(intents=disnake.Intents.all(), activity=disnake.Game(name="/help"))
version = '1.0.1'
db = sqlite3.connect('Loona_bot.db')
db.cursor()
db.execute("""CREATE TABLE IF NOT EXISTS guild_settings (start_role_id INTEGER, start_auto_give STRING,
boost_role_id INTEGER, boost_auto_give STRING, guild_id INTEGER PRIMARY KEY)""")
db.commit()

def _build_error_embed(err: Exception | str) -> disnake.Embed:
    return disnake.Embed(
        title='⚠️ ERROR! ⚠️',
        description=f"**{err}**",
        color=config.red,
        timestamp=datetime.datetime.now()
    )

@bot.event
async def on_ready():
    """Load cog extensions and log startup status once the bot is ready"""

    bot.app_info = await bot.application_info()

    print(f'{bot.user} Online! ' + f'V {version}')

    for file in os.listdir('cogs'):
        if file.endswith('.py'):
            bot.load_extension(f'cogs.{file[:-3]}')
            print(f'Extension {file[:-3]} loaded!')
    if db:
        print(f'Database connected!')


@bot.event
async def on_member_join(member: disnake.Member) -> None:
    """Assign a start role and send a welcome message when a member joins"""
    guild = member.guild
    system_channel = guild.system_channel
    can_send_welcome = (
        system_channel is not None
        and system_channel.permissions_for(guild.me).view_channel
        and system_channel.permissions_for(guild.me).send_messages
    )

    try:
        cursor = db.cursor()
        cursor.execute(
            "SELECT start_role_id, start_auto_give FROM guild_settings WHERE guild_id = ?",
            (guild.id,),
        )
        row = cursor.fetchone()
        if row and row[1] == "Enabled":
            role = guild.get_role(row[0])
            if role is not None:
                await member.add_roles(role)

            elif can_send_welcome:
                await system_channel.send(
                    embed=_build_error_embed("**The start_role is missing from the auto-giving**"))

        if can_send_welcome:
            embed_welcome = disnake.Embed(
                description=f'**Welcome: {member.mention}**',
                color=config.white,
                timestamp=datetime.datetime.now(),
            )
            embed_welcome.set_image(url=config.join_art)
            await system_channel.send(embed=embed_welcome)

    except Exception as err:
        if can_send_welcome:
            await system_channel.send(embed=_build_error_embed(err))


@bot.event
async def on_member_remove(member) -> None:
    """Sends a notification to the channel when a member is removed"""

    if member.id == bot.user.id:
        return

    guild = member.guild
    system_channel = guild.system_channel
    if system_channel is None:
        return

    permissions = system_channel.permissions_for(guild.me)
    if not (permissions.view_channel and permissions.send_messages):
        return

    try:
        embed_remove = disnake.Embed(
            description=f'**Member: {member.mention} is now being removed**',
            color=config.red,
            timestamp=datetime.datetime.now(),
        )
        embed_remove.set_image(url=config.remove_art)
        await system_channel.send(embed=embed_remove)

    except Exception as err:
        await system_channel.send(embed=_build_error_embed(err))


@bot.event
async def on_member_update(before, after) -> None:
    """Sends a notification to a channel if someone boosts the Discord server"""
    if not (before.premium_since is None and after.premium_since is not None): return

    guild = after.guild
    system_channel = guild.system_channel
    can_send_boost = (
        system_channel is not None
        and system_channel.permissions_for(guild.me).view_channel
        and system_channel.permissions_for(guild.me).send_messages
    )
    try:
        cursor = db.cursor()
        cursor.execute(
            "SELECT boost_role_id, boost_auto_give FROM guild_settings WHERE guild_id = ?",
            (guild.id,),
        )
        row = cursor.fetchone()
        if row and row[1] == "Enabled":
            role = guild.get_role(row[0])
            if role is not None:
                await after.add_roles(role)

            elif can_send_boost:
                await system_channel.send(
                    embed=_build_error_embed("**The boost_role is missing from the auto-giving**"))

        if can_send_boost:
            embed_boost = disnake.Embed(title=f'Thanks for boosting our guild!',
                                        description=f'**Member: {after.mention} is now being boosted by {after.guild.name}!**',
                                        color=config.pink,
                                        timestamp=datetime.datetime.now(),
            )
            embed_boost.set_image(url=config.boost_art)
            await system_channel.send(embed=embed_boost)

    except Exception as err:
        if can_send_boost:
            await system_channel.send(embed=_build_error_embed(err))


@bot.event
async def on_slash_command_error(inter: disnake.ApplicationCommandInteraction,
                                 error: commands.CommandError):
    if isinstance(error, commands.BotMissingPermissions):
        perms = ", ".join(error.missing_permissions)
        msg = f"**❌ The bot does not have sufficient permissions to execute the command: {perms}**"
    elif isinstance(error, commands.BotMissingPermissions):
        perms = ", ".join(error.missing_permissions)
        msg = f"**❌ You do not have sufficient permissions: {perms}**"
    else:
        original = getattr(error, "original", error)
        msg = f"⚠️ An error occurred: `{original}`"

    if inter.response.is_done():
        await inter.followup.send(msg, ephemeral=True)
    else:
        await inter.response.send_message(msg, ephemeral=True)


bot.run(os.getenv('DISCORD_TOKEN'))