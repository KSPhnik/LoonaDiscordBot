import disnake
import datetime
from disnake.ext import commands
import config
from disnake import Localized

TIME_MULTIPLIERS = {
    "seconds": 1,
    "minutes": 60,
    "hours": 3600,
    "days": 86400,
}
MAX_TIMEOUT_SECONDS = 28 * 86400 # 28 days limit in Discord API


class Moderation(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.ctx = disnake.ApplicationCommandInteraction

    @staticmethod
    def _build_warning_embed(message: str) -> disnake.Embed:
        """Create a standardized warning embed"""
        return disnake.Embed(
            title="⚠️ Notification! ⚠️",
            description=message,
            color=config.yellow,
            timestamp=datetime.datetime.now(),
        )

    @staticmethod
    def _build_error_embed(err: str) -> disnake.Embed:
        """Create a standardized error embed"""
        return disnake.Embed(
            title='⚠️ ERROR! ⚠️',
            description=f"**{err}**",
            color=config.red,
            timestamp=datetime.datetime.now(),
        )

    async def _can_manage_role(
            self, ctx: disnake.AppCmdInter, role: disnake.Role
    ) -> bool:
        """Check if the author and the bot are allowed to assign or remove the role."""
        if role.is_default() or role.managed:
            await ctx.followup.send(
                embed=self._build_warning_embed(
                    "This role cannot be managed manually!"
                )
            )
            return False

        if ctx.author != ctx.guild.owner and role >= ctx.author.top_role:
            await ctx.followup.send(
                embed=self._build_warning_embed(
                    "You can't manage a role that is higher or equal to your top role!"
                )
            )
            return False

        if role >= ctx.guild.me.top_role:
            ctx.followup.send(
                embed=self._build_warning_embed(
                    "I can't manage this role because it is higher or equal to my top role!"
                )
            )
            return False

        return True

    @commands.slash_command(name="kick", description="Kicks a user")
    @commands.has_permissions(kick_members=True)
    @commands.bot_has_permissions(kick_members=True, send_messages=True)
    async def kick_member(
        self,
        ctx,
        member: disnake.Member = commands.Param(description="Enter the user"),
        reason: str = commands.Param(default="No reason provided", description="Enter the reason"
        ),
    ) -> None:
        """Kick a selected member from the server and send a confirmation embed"""
        await ctx.response.defer(with_message=True, ephemeral=True)

        try:
            if member == ctx.author:
                await ctx.followup.send(embed=self._build_warning_embed("You cannot kick yourself!")
                )
                return

            if member.bot:
                await ctx.followup.send(embed=self._build_warning_embed("You can't kick a bot!")
                )
                return

            if ctx.author != ctx.guild.owner and member.top_role >= ctx.author.top_role:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        "You can't kick someone who has a higher or equal role than you!"
                    )
                )
                return

            if member.top_role >= ctx.guild.me.top_role:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        "I can't kick this user because their role is higher than mine!"
                    )
                )
                return

            await member.kick(reason=reason)

            kick_embed = disnake.Embed(
                title='Moderation | Kicked!',
                description=(f'Kicked member: {member.mention}** \n'
                             f'**Who kicked: {ctx.author.mention}** \n'
                             f'**Reason: {reason}** \n'
                ),
                color=config.black,
                timestamp=datetime.datetime.now(),
            )
            kick_embed.set_image(url=config.kick_art)
            await ctx.followup.send(embed=kick_embed)

        except Exception as err:
            await ctx.followup.send(embed=self._build_error_embed(str(err)))


    @commands.slash_command(name="unban", description="Unbans a user")
    @commands.has_permissions(ban_members=True)
    @commands.bot_has_permissions(ban_members=True, send_messages=True)
    async def unban_member(
        self,
        ctx,
        member: disnake.User = commands.Param("Enter the user or their ID"),
        reason: str = commands.Param(
            default="No reason provided", description="Enter the reason"
        ),
    ) -> None:
        """Unban a selected user from the server and send a confirmation embed."""
        await ctx.response.defer(with_message=True, ephemeral=True)

        try:
            if member == ctx.author:
                await ctx.followup.send(embed=self._build_warning_embed("You can't unban yourself!"))
                return

            try:
                await ctx.guild.unban(member, reason=reason)
            except disnake.NotFound:
                await ctx.followup.send(
                    embed=self._build_warning_embed("This user is not banned on this server!")
                )
                return


            unban_embed = disnake.Embed(
                title='Moderation | Unbanned!',
                description=(
                    f'**Unbanned member: {member.mention}** \n'
                    f'**Who unbanned: {ctx.author.mention}** \n'
                    f'**Reason: {reason}** \n'),
                color=config.white,
                timestamp=datetime.datetime.now())
            unban_embed.set_image(url=config.unban_art)
            await ctx.followup.send(embed=unban_embed)
            return

        except Exception as err:
            await ctx.followup.send(embed=self._build_error_embed(str(err)))


    @commands.slash_command(name="timeout", description="Timeout a member")
    @commands.has_permissions(moderate_members=True)
    @commands.bot_has_permissions(moderate_members=True, send_messages=True)
    async def timeout_member(
        self, ctx,
        member: disnake.Member = "Enter the user",
        duration: int = commands.Param("How long to suspend a user"),
        duration_unit: str = commands.Param(
            description="Select time unit",
            choices=[
                Localized('seconds', key='seconds'),
                Localized('minutes', key='minutes'),
                Localized('hours', key='hours'),
                Localized('days', key='days'),
            ],
        ),
        reason: str = commands.Param(
            default="No reason provided", description="Enter the reason"
        ),
    ) -> None:
        """Temporarily mute a selected member for a specified duration."""
        await ctx.response.defer(with_message=True, ephemeral=True)

        try:
            if member == ctx.author:
                await ctx.followup.send(embed=self._build_warning_embed("You can't timeout yourself!")
                )
                return

            if member.bot:
                await ctx.followup.send(embed=self._build_warning_embed("You can't timeout a bot!")
                )
                return

            if member.guild_permissions.administrator:
                await ctx.followup.send(
                    embed=self._build_warning_embed("You can't timeout an administrator!"
                    )
                )
                return

            if member.guild != ctx.guild.owner and member.top_role >= ctx.author.top_role:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        "You can't timeout someone who has a higher or equal role than you!"
                    )
                )
                return

            if member.top_role >= ctx.guild.me.top_role:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        "I can't timeout this user because their role is higher than mine!"
                    )
                )
                return

            total_seconds = duration * TIME_MULTIPLIERS[duration_unit]
            if total_seconds > MAX_TIMEOUT_SECONDS:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        "Timeout duration cannot exceed 28 days!"
                    )
                )
                return

            await member.timeout(duration=total_seconds, reason=reason)

            timeout_member_embed = disnake.Embed(
                title='Moderation | Timeout!',
                description=(
                    f'**Member in timeout: {member.mention}** \n'
                    f'**Who gave the timeout: {ctx.author.mention}** \n'
                    f'**Reason: {reason}** \n'
                    f'**Time: {duration} {duration_unit}**'),
                color=config.black,
                timestamp=datetime.datetime.now())

            await ctx.followup.send(embed=timeout_member_embed)

        except Exception as err:
            await ctx.followup.send(embed=self._build_error_embed(str(err)))


    @commands.slash_command(name="clear", description="Clears the messages")
    @commands.has_permissions(manage_messages=True, read_message_history=True)
    @commands.bot_has_permissions(manage_messages=True, read_message_history=True, send_messages=True)
    async def clear(
            self,
            ctx,
            count: int = commands.Param(
                ge=1,
                le=100,
                description="How many messages to clear (1-100)"
            ),
    ) -> None:
        """Delete a specified number of messages in the current channel."""
        await ctx.response.defer(with_message=True, ephemeral=True)

        try:
            await ctx.channel.purge(limit=count)

            clear_embed = disnake.Embed(
                title='Moderation | Clear',
                description=f'**Member: {ctx.author.mention} clear {count} messages**',
                color=config.white,
                timestamp=datetime.datetime.now(),
            )
            await ctx.followup.send(embed=clear_embed)

        except Exception as err:
            await ctx.followup.send(embed=self._build_error_embed(str(err)))


    @commands.slash_command(name="give_role", description="Gives a role")
    @commands.has_permissions(manage_roles=True)
    @commands.bot_has_permissions(manage_roles=True, send_messages=True)
    async def give_role(
            self,
            ctx,
            role: disnake.Role = commands.Param(description="Enter the role"),
            member: disnake.Member = commands.Param(description="Enter the member"),
    ) -> None:
        """Assign a specified role to a guild member."""
        await ctx.response.defer(with_message=True, ephemeral=True)
        try:

            if role.is_default() or role.managed:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        "This role cannot be assigned manually!"
                    )
                )
                return

            if ctx.author != ctx.guild.owner and role >= ctx.author.top_role:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        "You can't assign a role that is higher or equal to your top role!"
                    )
                )
                return

            if role >= ctx.guild.me.top_role:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        "I can't assign this role because it is higher or equal to my top role!"
                    )
                )

            if role in member.roles:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        f"{member.mention} already has the {role.mention} role."
                    )
                )
                return

            await member.add_roles(role, reason=f"Granted by {ctx.author}")

            give_role_embed = disnake.Embed(title='Moderation | Give role',
                                            description=f'**Role: {role.mention} granted to {member.mention}**',
                                            color=config.white,
                                            timestamp=datetime.datetime.now(),
            )
            await ctx.followup.send(embed=give_role_embed)

        except Exception as err:
            await ctx.followup.send(embed=self._build_error_embed(str(err)))


    @commands.slash_command(name="take_role", description="Takes a role")
    @commands.has_permissions(manage_roles=True)
    @commands.bot_has_permissions(manage_roles=True, send_messages=True)
    async def take_role(
            self,
            ctx,
            role:
            disnake.Role = commands.Param(description="Enter the role"),
            member: disnake.Member = commands.Param(description="Enter the member")
    ) -> None:
        """Remove a specified role from a guild member."""
        await ctx.response.defer(with_message=True, ephemeral=True)

        try:
            if not await self._can_manage_role(ctx, role):
                return

            if role not in member.roles:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        f"{member.mention} doesn't have the {role.mention} role."
                    )
                )
                return

            await member.remove_roles(role, reason=f"Removed by {ctx.author}")

            take_role_embed = disnake.Embed(
                title='Moderation | Take role',
                description=f'Role: {role.mention} taken away a {member.mention}',
                color=config.white,
                timestamp=datetime.datetime.now(),
            )
            await ctx.followup.send(embed=take_role_embed)

        except Exception as err:
            await ctx.followup.send(embed=self._build_error_embed(str(err)))


    @commands.slash_command(name="modify_role", description="Modify a role")
    @commands.has_permissions(manage_roles=True)
    @commands.bot_has_permissions(manage_roles=True, send_messages=True)
    async def modify_role(
            self,
            ctx: disnake.GuildCommandInteraction,
            role: disnake.Role = commands.Param("Enter the role"),
            new_name: str | None = commands.Param(
                default=None,
                description="New role name"
            ),
            new_color: int | None = commands.Param(
                default=None, description="New role color in HEX (e.g. #FF5733 or FF5733)"
            ),
            move_after: disnake.Role | None = commands.Param(
                default=None,
                description="Move a role up or down the list"
            ),
    ) -> None:
        """Modify a role's name, color, or hierarchy position."""
        await ctx.response.defer(with_message=True, ephemeral=True)

        try:
            if not await self._can_manage_role(ctx, role):
                return

            if new_name is None and new_color is None and move_after is None:
                await ctx.followup.send(
                    embed=self._build_warning_embed(
                        "Please specify at least one parameter to modify!"
                    )
                )
                return

            edit_kwargs: dict = {"**reason**": f"**Modified by {ctx.author}"}
            changes_log: list[str] = []

            if new_name is not None:
                edit_kwargs["name"] = new_name
                changes_log.append(f"**New name: {new_name}**")

            if new_color is not None:
                cleaned_hex = new_color.strip().lstrip("#")
                if len(cleaned_hex) not in (3, 6):
                    await ctx.followup.send(
                        embed=self._build_warning_embed(
                            "Enter a valid HEX color (3 or 6 characters, e.g. #FF5733)!"
                        )
                    )
                    return
                try:
                    if len(cleaned_hex) == 3:
                        cleaned_hex = "".join(ch * 2 for ch in cleaned_hex)
                    edit_kwargs["color"] = disnake.Color(int(cleaned_hex, 16))
                    changes_log.append(f"New color: #{cleaned_hex.upper()}")
                except ValueError:
                    await ctx.followup.send(
                        embed=self._build_warning_embed(
                            "Invalid HEX color format. Use digits 0-9 and letters A-F!"
                        )
                    )
                    return

                if move_after is not None:
                    if move_after.is_default():
                        await ctx.followup.send(
                            embed=self._build_warning_embed(
                                "Cannot place a role below @everyone!"
                            )
                        )
                        return
                    if not await self._can_manage_role(ctx, move_after):
                        return

                    new_position = max(1, move_after.position - 1)
                    edit_kwargs["position"] = new_position
                    changes_log.append(f"Moved below: {move_after.mention}")

                await role.edit(**edit_kwargs)

                modify_embed = (disnake.Embed(
                    title=f'Moderation | Role modify',
                    description=(
                        f'**Role: {new_name} modified** \n'
                        f'**Role moved after: {move_after.mention}** \n'
                    ),
                    color=config.white,
                    timestamp=datetime.datetime.now()),
                )
                await ctx.followup.send(embed=modify_embed)

        except Exception as err:
            await ctx.followup.send(embed=self._build_error_embed(str(err)))


def setup(bot):
    """Load a module"""
    bot.add_cog(Moderation(bot))