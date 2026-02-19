import disnake
import datetime
from disnake.ext import commands
import config
from disnake import Localized


class Moderation(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.ctx = disnake.ApplicationCommandInteraction


    @commands.slash_command(name="kick", description="Kicks a user")
    @commands.has_permissions(kick_members=True, use_application_commands=True)
    @commands.bot_has_permissions(kick_members=True, send_messages=True)
    async def kick_member(self, ctx, member: disnake.Member = commands.Param(description="Enter the user"), reason: str = commands.Param(description="Enter the reason")):
        """Кикает выбранного участника с сервера и отправляет эмбед сообщение в чат

        :param ctx: disnake.ApplicationCommandInteraction:
        :param member: disnake.Member:
        :param reason: str
        :return: None"""

        await ctx.response.defer(with_message=True, ephemeral=True)

        kick_embed = disnake.Embed(title='Moderation | Kicked!',
                                   description=f'Kicked member: {member.mention} \n'
                                               f'Who kicked: {ctx.author.mention} \n'
                                               f'Reason: {reason}',
                                   color=config.black,
                                   timestamp=datetime.datetime.now())
        kick_embed.set_image(url=config.kick_art)

        if member == ctx.author:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You can't kick yourself",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
            return
        elif member.top_role >= ctx.author.top_role:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You can't kick someone who has a higher role than you",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
            return
        elif member == member.bot:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You can't kick a bot",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
            return
        else:
            await member.kick()
            await ctx.followup.send(embed=kick_embed)

        return


    @commands.slash_command(name="ban", description="Bans a user")
    @commands.has_permissions(ban_members=True, use_application_commands=True)
    @commands.bot_has_permissions(ban_members=True, send_messages=True)
    async def ban_member(self, ctx, member: disnake.Member = commands.Param(description="Enter the user"), reason: str = commands.Param(description="Enter the reason")):
        """Банит выбранного участника с сервера и отправляет эмбед сообщение в чат

        :param ctx: disnake.ApplicationCommandInteraction:
        :param member: disnake.Member:
        :param reason: str
        :return: None"""

        await ctx.response.defer(with_message=True, ephemeral=True)

        ban_embed = disnake.Embed(title='Moderation | Banned!',
                                  description=f'Banned member: {member.mention} \n'
                                              f'Who banned: {ctx.author.mention} \n'
                                              f'Reason: {reason}',
                                  color=config.red,
                                  timestamp=datetime.datetime.now())

        ban_embed.set_image(url=config.ban_art)

        if member == ctx.author:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You can't kick yourself",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
            return
        elif member.top_role >= ctx.author.top_role:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You can't kick someone who has a higher role than you",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
            return
        elif member == member.bot:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You can't kick a bot",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
            return
        else:
            await member.ban()
            await ctx.followup.send(embed=ban_embed)

        return


    @commands.slash_command(name="unban", description="Unbans a user")
    @commands.has_permissions(ban_members=True, use_application_commands=True)
    @commands.bot_has_permissions(ban_members=True, send_messages=True)
    async def unban_member(self, ctx, member: disnake.User = commands.Param("Enter the user"), reason: str = commands.Param(description="Enter the reason")):
        """Разбанивает выбранного участника с сервера и отправляет эмбед сообщение в чат

        :param ctx: disnake.ApplicationCommandInteraction:
        :param member: disnake.User:
        :param reason: str
        :return: None"""

        await ctx.response.defer(with_message=True, ephemeral=True)

        unban_embed = disnake.Embed(title='Moderation | Unbanned!',
                                    description=f'Unbanned member: {member.mention} \n'
                                                f'Who unbanned: {ctx.author.mention} \n'
                                                f'Reason: {reason}',
                                    color=config.white,
                                    timestamp=datetime.datetime.now())

        unban_embed.set_image(url=config.unban_art)

        if member == ctx.author:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You can't unban yourself.",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
        else:
            await ctx.guild.unban(member)
            await ctx.followup.send(embed=unban_embed)

        return


    @commands.slash_command(name="timeout", description="Timeout a member")
    @commands.has_permissions(moderate_members=True, use_application_commands=True)
    @commands.bot_has_permissions(moderate_members=True, send_messages=True)
    async def timeout_member(self, ctx, member: disnake.Member = "Enter the user", reason: str = "Enter the reason", duration: int = commands.Param("How long to suspend a user"), duration_unit: str = commands.Param(choices=[
        (Localized('seconds', key='seconds')),
        (Localized('minutes', key='minutes')),
        (Localized('hours', key='hours')),
        (Localized('days', key='days'))
    ], default=commands.Param(description="Seconds | Minutes | Hours | Days"))):
        """Временно отстраняет выбранного участника на указанное время участника и отправляет эмбед сообщение в чат

        :param ctx: disnake.ApplicationCommandInteraction:
        :param member: disnake.Member:
        :param reason: str
        :param duration: int
        :param duration_unit: str
        :return: None"""

        await ctx.response.defer(with_message=True, ephemeral=True)

        notification_embed = disnake.Embed(title='⚠️ Notification! ⚠️',
                                           description=f"Enter one of the time units: 'seconds', 'minutes', 'hours', 'days'",
                                           color=config.yellow,
                                           timestamp=datetime.datetime.now())

        if duration_unit not in ['seconds', 'minutes', 'hours', 'days']:
            await ctx.followup.send(embed=notification_embed)

            return

        if duration_unit == 'minutes':
            duration *= 60
        elif duration_unit == 'hours':
            duration *= 3600
        elif duration_unit == 'days':
            duration *= 86400

            return

        if member == ctx.author:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You can't kick yourself",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
        elif member.top_role >= ctx.author.top_role:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You can't kick someone who has a higher role than you",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
        elif member == member.bot:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You can't kick a bot",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
        else:
            await member.timeout(duration=duration)

        timeout_member_embed = disnake.Embed(title='Moderation | Timeout!',
                                             description=f'Member in timeout: {member.mention} \n'
                                                         f'Who gave the timeout: {ctx.author.mention} \n'
                                                         f'Reason: {reason} \n'
                                                         f'Time: {duration} {duration_unit}',
                                             color=config.black,
                                             timestamp=datetime.datetime.now())

        await ctx.followup.send(embed=timeout_member_embed)

        return


    @commands.slash_command(name="clear", description="Clears the messages")
    @commands.has_permissions(manage_messages=True, read_message_history=True, use_application_commands=True)
    @commands.bot_has_permissions(manage_messages=True, read_message_history=True, send_messages=True)
    async def clear(self, ctx, count: int = commands.Param(description="How many messages to clear")):
        """Очищает указанное количество сообщений в том канале, в котором пользователь написал команду

        :param ctx: disnake.ApplicationCommandInteraction:
        :param count: int
        :return: None"""

        await ctx.response.defer(with_message=True, ephemeral=True)

        clear_embed = disnake.Embed(title='Moderation | Clear',
                                    description=f'Member: {ctx.author.mention} clear {count} messages',
                                    color=config.white,
                                    timestamp=datetime.datetime.now())

        if count <= -1:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You cannot delete a negative number of messages",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
            return
        elif count > 100:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="You cannot delete more than 100 messages at a time",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
            return
        else:
            await ctx.channel.purge(limit=count)
            await ctx.followup.send(embed=clear_embed, delete_after=10)

        return


    @commands.slash_command(name="give_role", description="Gives a role")
    @commands.has_permissions(manage_roles=True, use_application_commands=True)
    @commands.bot_has_permissions(manage_roles=True, send_messages=True)
    async def give_role(self, ctx, role: disnake.Role = commands.Param(description="Enter the role"), member: disnake.Member = commands.Param(description="Enter the member")):
        """Выдает указанную роль указанному пользователю

        :param ctx: disnake.ApplicationCommandInteraction:
        :param role: disnake.Role
        :param member: disnake.Member
        :return: None"""

        await ctx.response.defer(with_message=True, ephemeral=True)

        give_role_embed = disnake.Embed(title='Moderation | Give role',
                                        description=f'Role: {role.mention} granted to {member.mention}',
                                        color=config.white,
                                        timestamp=datetime.datetime.now())

        await member.add_roles(role)
        await ctx.followup.send(embed=give_role_embed)

        return


    @commands.slash_command(name="take_role", description="Takes a role")
    @commands.has_permissions(manage_roles=True, use_application_commands=True)
    @commands.bot_has_permissions(manage_roles=True, send_messages=True)
    async def take_role(self, ctx, role: disnake.Role = commands.Param(description="Enter the role"), member: disnake.Member = commands.Param(description="Enter the member")):
        """Забирает выбранную роль у указанного участника и отправляет эмбед сообщение

        :param ctx: disnake.ApplicationCommandInteraction:
        :param role: disnake.Role
        :param member: disnake.Member
        :return: None"""

        await ctx.response.defer(with_message=True, ephemeral=True)

        take_role_embed = disnake.Embed(title='Moderation | Take role',
                                        description=f'Role: {role.mention} taken away a {member.mention}',
                                        color=config.white,
                                        timestamp=datetime.datetime.now())

        await member.remove_roles(role)
        await ctx.followup.send(embed=take_role_embed)

        return


    @commands.slash_command(name="modify_role", description="Modify a role")
    @commands.has_permissions(manage_roles=True, use_application_commands=True)
    @commands.bot_has_permissions(manage_roles=True, send_messages=True)
    async def modify_role(self, ctx, role: disnake.Role = commands.Param("Enter the role"), new_color: str = commands.Param("New role color"), new_name: str = commands.Param("New role name"), move_after: disnake.Role = commands.Param("Move a role up or down the list")):
        """Меняет цвет указанной роли и её название

        :param ctx: disnake.ApplicationCommandInteraction:
        :param role: disnake.Role
        :param new_color: str
        :param new_name: str
        :param move_after: disnake.Role
        :return: None"""

        await ctx.response.defer(with_message=True, ephemeral=True)

        modify_embed = (disnake.Embed(title=f'Moderation | Role modify',
                                      description=f'Role: {new_name} modified \n'
                                                  f'Role moved after: {move_after.mention}',
                                      color=config.white,
                                      timestamp=datetime.datetime.now()))

        new_position = move_after.position - 1

        if len(new_color) in [3, 6] and [r'A-F-0-9']:
            new_color = int(new_color, 16)

            await role.edit(name=new_name,
                            color=new_color,
                            position=new_position)

            await ctx.followup.send(embed=modify_embed)
            return

        else:
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ Notification! ⚠️',
                                                         description="Enter the color in HEX encoding",
                                                         color=config.yellow,
                                                         timestamp=datetime.datetime.now())))
            return


    @kick_member.error
    async def kick_member_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.MissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return

        if isinstance(error, commands.BotMissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.BotMissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return


    @ban_member.error
    async def ban_member_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.MissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return

        if isinstance(error, commands.BotMissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.BotMissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return


    @unban_member.error
    async def unban_member_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.MissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return

        if isinstance(error, commands.BotMissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.BotMissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return


    @timeout_member.error
    async def timeout_member_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.MissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return

        if isinstance(error, commands.BotMissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.BotMissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return


    @clear.error
    async def clear_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.MissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return


        if isinstance(error, commands.BotMissingPermissions):
            await ctx.response.defer(with_message=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.BotMissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return


    @give_role.error
    async def give_role_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.MissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return

        if isinstance(error, commands.BotMissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.BotMissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return


    @take_role.error
    async def take_role_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.MissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return

        if isinstance(error, commands.BotMissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.BotMissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return


    @modify_role.error
    async def modify_role_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.MissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return

        if isinstance (error, commands.BotMissingPermissions):
            await ctx.response.defer(with_message=True, ephemeral=True)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description=f'{commands.BotMissingPermissions(error.missing_permissions)}',
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return
        else:
            Exception(ValueError)
            await ctx.followup.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                         description="Enter the color in HEX encoding",
                                                         color=config.red,
                                                         timestamp=datetime.datetime.now())))
            return



def setup(bot):
    """Загружает модуль"""
    bot.add_cog(Moderation(bot))
