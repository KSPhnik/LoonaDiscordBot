from typing import Optional
from disnake.ext import commands
import datetime
from disnake import Localized
import disnake
import config
from Paginator import CreatePaginator
import sqlite3


class General(commands.Cog):
    """Bot module with various commands"""
    def __init__(self, bot):
        self.bot = bot

    @staticmethod
    def _build_error_embed(err: str) -> disnake.Embed:
        """Create a standardized warning embed"""
        return disnake.Embed(
            title='⚠️ ERROR! ⚠️',
            description=f"**{err}**",
            color=config.red,
            timestamp=datetime.datetime.now()
        )

    @staticmethod
    def _build_settings_embed(start_role,
                              start_auto_give: str,
                              boost_role,
                              boost_auto_give: str
                              ) -> disnake.Embed:

            start_role_text = start_role.mention if start_role else "Not set"
            start_auto_give_text = start_auto_give.upper() if start_auto_give else "Not set"
            boost_role_text = boost_role.mention if boost_role else "Not set"
            boost_auto_give_text = boost_auto_give.upper() if boost_auto_give else "Not set"

            return disnake.Embed(
                title="⚙️ SETTINGS ⚙️",
                description=(f'**Start role selected: {start_role_text}**\n'
                             f'**Start role auto-giving: {start_auto_give_text}**\n'
                             f'**Boost role selected: {boost_role_text}**\n'
                             f'**Boost role auto-giving: {boost_auto_give_text}**\n'
                             ),
                color=config.white,
                timestamp=datetime.datetime.now()
            )

    @staticmethod
    def _build_bot_info_embed(ctx,
                              app_info,
                              start_role,
                              start_auto_give: str,
                              boost_role,
                              boost_auto_give: str
                              ) -> disnake.Embed:

        start_role_text = start_role.mention if start_role else "Not set"
        start_auto_give_text = start_auto_give.upper() if start_auto_give else "Not set"
        boost_role_text = boost_role.mention if boost_role else "Not set"
        boost_auto_give_text = boost_auto_give.upper() if boost_auto_give else "Not set"

        description = (f'**LIBRARY**\n'
                       f'**Disnake (Python)**\n'
                       f'**DEVELOPERS**\n'
                       f'**NAME:** {app_info.owner.global_name or app_info.owner.name}\n'
                       f'**MENTION: {app_info.owner.mention}**\n'
                       )

        if (ctx.author.guild_permissions.administrator
                or ctx.author.guild_permissions.kick_members
                or ctx.author.guild_permissions.ban_members):

            description += (f'**FOR SERVER ADMINS**\n'
                            f'**Start role selected: {start_role_text}**\n'
                            f'**Start role auto-give: {start_auto_give_text}**\n'
                            f'**Boost role selected: {boost_role_text}**\n'
                            f'**Boost role auto-give: {boost_auto_give_text}**\n'
                            )

        return disnake.Embed(
            title="⚙️ INFORMATION ABOUT LOONA ⚙️",
            description=description,
            color=config.white,
            timestamp=datetime.datetime.now()
        ).set_image(url=app_info.owner.display_avatar.url)

    @commands.slash_command(name="avatar", description="Display user avatar")
    async def user_avatar(self,
                          ctx,
                          user: disnake.User = commands.Param(
                              default=None,
                              description='Enter the user'),
    ) -> None:
        """Post a message containing a link to the user's avatar in full resolution"""
        await ctx.response.defer(with_message=True, ephemeral=True)

        if user is None:
            user = ctx.author

        user_avatar_url = user.display_avatar
        user_name = user.global_name or user.name
        user_id = user.id

        try:
            embed_avatar = disnake.Embed(title=user_name,
                                         description=f'[Link to full image]({user_avatar_url})',
                                         color=config.white,
                                         timestamp=datetime.datetime.now())
            embed_avatar.set_image(url=user_avatar_url)
            embed_avatar.set_footer(text="User ID: " + str(user_id))
            await ctx.followup.send(embed=embed_avatar)

        except Exception as err:
            await ctx.followup.send(embed=self._build_error_embed(str(err)))


    @commands.slash_command(name="auto_role", description="Select a role for those who enter the server or boost it")
    @commands.has_permissions(manage_roles=True)
    @commands.bot_has_permissions(manage_roles=True, send_messages=True)
    async def start_role(self ,ctx, start_role: Optional[disnake.Role] = commands.Param(
        description='Enter the role that will be assigned to the member when logging into the server',
        default=None),
    start_auto_give: str = commands.Param(
        description='Enables and disables the issuance of the start role',
        choices=(
                Localized('Enabled', key='ENABLED'),
                Localized('Disabled', key='DISABLED'),
        ),default=None),
    boost_role: Optional[disnake.Role] = commands.Param(
        description='Enter the role that will be assigned to the member when the server is boosted',
        default=None),
    boost_auto_give: str = commands.Param(
        description='Enables and disables the issuance of the boost role',
        choices=(
        Localized('Enabled', key='ENABLED'),
        Localized('Disabled', key='DISABLED'),
    ),default=None)) -> None:
        """Saves the selected roles and the parameter enabled in automatic mode to the database,
         displays the roles on the screen, and sends a message."""
        await ctx.response.defer(with_message=True, ephemeral=True)

        guild_id = ctx.guild.id

        try:
            db = sqlite3.connect('Loona_bot.db')
            cursor = db.cursor()

            start_role = start_role.id if start_role else None
            boost_role = boost_role.id if boost_role else None

            cursor.execute("""CREATE TABLE IF NOT EXISTS guild_settings (start_role_id INTEGER, start_auto_give STRING,
            boost_role_id INTEGER, boost_auto_give STRING, guild_id INTEGER PRIMARY KEY)""")

            cursor.execute(
                """SELECT start_role_id, start_auto_give, boost_role_id, boost_auto_give FROM guild_settings WHERE guild_id = ?""",
                (guild_id,))

            row = cursor.fetchone()
            start_role_id = start_role if start_role is not None else (row[0] if row else None)
            final_start_auto_give = start_auto_give if start_auto_give is not None else (row[1] if row else None)
            boost_role_id = boost_role if boost_role is not None else (row[2] if row else None)
            final_boost_auto_give = boost_auto_give if boost_auto_give is not None else (row[3] if row else None)

            cursor.execute("""INSERT OR REPLACE INTO guild_settings VALUES (?, ?, ?, ?, ?)""", (start_role_id,
                                                                                                final_start_auto_give,
                                                                                                boost_role_id,
                                                                                                final_boost_auto_give,
                                                                                                guild_id,))

            db.commit()

            final_start_role = ctx.guild.get_role(start_role_id)
            final_boost_role = ctx.guild.get_role(boost_role_id)

            await ctx.followup.send(embed=self._build_settings_embed(final_start_role,
                                                                     final_start_auto_give,
                                                                     final_boost_role,
                                                                     final_boost_auto_give)
            )

        except Exception as err:
            await ctx.followup.send(embed=self._build_error_embed(str(err)))


    @commands.slash_command(name="info", description="Show information about Loona")
    async def info(self, ctx):
        """Send a message containing information about the bot"""
        await ctx.response.defer(with_message=True, ephemeral=True)

        guild_id = ctx.guild.id

        app_info = getattr(self.bot, "app_info", None) or await self.bot.application_info()

        try:
            db = sqlite3.connect('Loona_bot.db')
            cursor = db.cursor()
            cursor.execute("""SELECT start_role_id, start_auto_give, boost_role_id, boost_auto_give FROM guild_settings
            WHERE guild_id = ?""",(guild_id,))

            row = cursor.fetchone()
            start_role_id = row[0] if row else None
            final_start_auto_give = row[1] if row else None
            boost_role_id = row[2] if row else None
            final_boost_auto_give = row[3] if row else None

            final_start_role = ctx.guild.get_role(start_role_id)
            final_boost_role = ctx.guild.get_role(boost_role_id)

            await ctx.followup.send(embed=self._build_bot_info_embed(
                ctx,
                app_info,
                final_start_role,
                final_start_auto_give,
                final_boost_role,
                final_boost_auto_give,
            ))

        except Exception as err:
            await ctx.followup.send(embed=self._build_error_embed(str(err)))


    @commands.slash_command(name="help", description="Getting help using commands")
    async def help_pages(self, ctx):
        """Send embed with information about the bot's commands"""
        await ctx.response.defer(with_message=True, ephemeral=True)

        embeds: list[disnake.Embed] = []

        for cog_name, cog in self.bot.cogs.items():
            lines: list[str] = []

            for cmd in cog.get_slash_commands():
                try:
                    can_run = await cmd.can_run(ctx)
                    if not can_run:
                        continue
                except commands.CommandError:
                    continue

                options_str = " ".join(
                    f"<{opt.name}>" if opt.required else f"[{opt.name}]"
                    for opt in cmd.options
                )
                signature = f"/{cmd.name} {options_str}".strip()
                lines.append(f"**{signature}** - {cmd.description}")

            if lines:
                embed = disnake.Embed(
                    title=f"⚙️ {cog_name.upper()} ⚙️",
                    description="\n".join(lines),
                    color=config.white,
                    timestamp=datetime.datetime.now()
                    )
                embeds.append(embed)

        if not embeds:
            await ctx.followup.send(embed=self._build_error_embed("You don't have access to any commands!")
            )
            return

        for index, embed in enumerate(embeds, start=1):
            embed.set_footer(text=f"Page {index}/{len(embeds)}")

        if len(embeds) == 1:
            await ctx.followup.send(embed=embeds[0])
        else:
            await ctx.followup.send(embed=embeds[0], view=CreatePaginator(embeds=embeds))


def setup(bot):
    """Load a module"""
    bot.add_cog(General(bot))
