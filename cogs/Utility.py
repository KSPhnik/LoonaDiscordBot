import datetime
import disnake
from disnake.ext import commands
import config


class Utility(commands.Cog):
    """Модуль с второстепенными командами бота"""
    def __init__(self, bot):
        self.bot = bot
        self.ctx = disnake.ApplicationCommandInteraction
        self.member = disnake.Member


    @commands.slash_command(name='server_info', description='Get server info')
    async def server_info(self, ctx):
        """Выдает эмбед сообщение с информацией о сервере

        :arg ctx: disnake.ApplicationCommandInteraction
        :return: None"""

        try:
            await ctx.response.defer(with_message=True)
            server_id = ctx.guild.id
            count_member = ctx.guild.member_count
            text_channels_list = ctx.guild.text_channels
            text_channels_count = len(text_channels_list)
            voice_channels_list = ctx.guild.voice_channels
            voice_channels_count = len(voice_channels_list)
            server_name = ctx.guild.name
            server_avatar = ctx.guild.icon
            server_owner = ctx.guild.owner.mention
            server_created = ctx.guild.created_at.strftime("%d/%m/%Y %H:%M:%S")
            server_roles_list = ctx.guild.roles
            server_roles_count = len(server_roles_list)
            server_roles_mentions = [role.mention for role in ctx.guild.roles]
            server_roles_result = "".join(server_roles_mentions)

            embed_server_info = disnake.Embed(description=f'''**ID: {server_id}\n**
                                                            **Member count: {count_member}\n**
                                                            **Channel count: VOICE: {voice_channels_count} | TEXT: {text_channels_count}\n**
                                                            **Owner: {server_owner}\n**
                                                            **Roles: {server_roles_result}\n**
                                                            **Roles count: {server_roles_count}\n**
                                                            **Created: {server_created}**''',
                                              colour=config.white,
                                              timestamp=datetime.datetime.now())

            embed_server_info.set_footer(text=f'{server_name} Info', icon_url=server_avatar)
            embed_server_info.set_author(name=f'{server_name} Info', icon_url=server_avatar)
            upd_server_info = embed_server_info.set_thumbnail(url=server_avatar)

            await ctx.followup.send(embed=upd_server_info)
            return

        except Exception as e:
            await ctx.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                description=f'**{e}**',
                                                color=config.red,
                                                timestamp=datetime.datetime.now())))
        return


    @commands.slash_command(name='user_info', description='Get user info')
    async def user_info(self, ctx, user: disnake.Member = commands.Param(description='Enter the user')):
        """Отправляет эмбед сообщение с информацией о выбранном участнике

        :param ctx: disnake.ApplicationCommandInteraction:
        :param user:
        :return: None"""

        try:
            await ctx.response.defer(with_message=True, ephemeral=True)
            user_id = user.id
            user_name = user.name
            user_status = user.status
            user_roles = user.roles
            user_roles_count = len(user_roles)
            user_joined = user.joined_at.strftime("%d/%m/%Y")
            user_created = user.created_at.strftime("%d/%m/%Y")
            user_avatar = user.avatar.url
            user_mention = user.mention
            user_roles_mentions = [role.mention for role in user.roles]
            user_roles_result = "".join(user_roles_mentions)

            embed_user_info = disnake.Embed(description=f'''**ID: {user_id}\n**
                                                            **Mention: {user_mention}\n**
                                                            **Status: {user_status}\n**
                                                            **Roles: {user_roles_result}\n**
                                                            **Roles count: {user_roles_count}\n**
                                                            **Joined: {user_joined}\n**
                                                            **Created: {user_created}**''',
                                            colour=config.white,
                                            timestamp=datetime.datetime.now())

            embed_user_info.set_footer(text=f'{user_name} Info', icon_url=user_avatar)
            embed_user_info.set_author(name=f'{user_name} Info', icon_url=user_avatar)
            upd_user_info = embed_user_info.set_thumbnail(url=user_avatar)

            await ctx.followup.send(embed=upd_user_info)
            return

        except Exception as e:
            await ctx.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                description=f'**{e}**',
                                                color=config.red,
                                                timestamp=datetime.datetime.now())))


    @commands.slash_command(name='role_info', description='Get role info')
    async def role_info(self, ctx, role: disnake.Role = commands.Param(description='Enter the role')):
        """Отправляет эмбед сообщение с информацией выбранной о роли

        :param ctx: disnake.ApplicationCommandInteraction:
        :param role:
        :return: None"""

        try:
            await ctx.response.defer(with_message=True, ephemeral=True)
            role_id = role.id
            role_name = role.name
            colour_value = role.color
            colour = role.color
            role_created = role.created_at.strftime("%d/%m/%Y")
            member_list = role.members
            member_count = len(member_list)
            role_position = role.position
            role_mentionable = role.mentionable
            role_mention = role.mention
            role_hoist = role.hoist
            role_managed = role.managed

            if role_mentionable:
                role_mentionable = "Yes"
            elif not role_mentionable:
                role_mentionable = "No"

            if role_hoist:
                role_hoist = "Yes"
            elif not role_hoist:
                role_hoist = "No"

            if role_managed:
                role_managed = "Yes"
            elif not role_managed:
                role_managed = "No"

            role_info_embed = disnake.Embed(description=f'''**ID: {role_id}\n**
                                                        **Members: {member_count}\n**
                                                        **Position: {role_position}\n**
                                                        **Color: {colour_value}\n**
                                                        **Mentionable: {role_mentionable}\n**
                                                        **Mention: {role_mention}\n**
                                                        **Hoist: {role_hoist}\n**
                                                        **Managed: {role_managed}\n**
                                                        **Created: {role_created}**''',
                                            timestamp=datetime.datetime.now(),
                                            colour=colour)

            role_info_embed.set_footer(text=f'{role_name}', icon_url=ctx.guild.icon)
            role_info_embed.set_author(name=f'{role_name}', icon_url=ctx.guild.icon)

            await ctx.followup.send(embed=role_info_embed)
            return

        except Exception as e:
            await ctx.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                description=f'**{e}**',
                                                color=config.red,
                                                timestamp=datetime.datetime.now())))
        return


    @commands.slash_command(name='channel_info', description='Get channel info')
    async def channel_info(self, ctx, channel: disnake.abc.GuildChannel = commands.Param(description='Enter the channel')):
        """Выдает информацию о выбранном канале

        :param ctx: disnake.ApplicationCommandInteraction:
        :param channel:
        :return: None
        """
        try:
            await ctx.response.defer(with_message=True, ephemeral=True)
            channel_mention = channel.mention
            channel_id = channel.id
            channel_name = channel.name
            channel_type = channel.type
            title_channel_type = str(channel_type).title()
            channel_category = channel.category
            channel_position = channel.position
            channel_created = channel.created_at.strftime("%d/%m/%Y")

            if not channel_category:
                channel_category = 'Unavailable'

            if channel.type == disnake.ChannelType.text:
                txt_channel_topic = channel.guild.get_channel(channel_id).__getattribute__('topic')
                txt_channel_for_adult = channel.guild.get_channel(channel_id).__getattribute__('nsfw')

                if not txt_channel_for_adult:
                    txt_channel_for_adult = 'No'
                elif txt_channel_for_adult:
                    txt_channel_for_adult = 'Yes'

                if not txt_channel_topic:
                    txt_channel_topic = 'Unavailable'

                embed_text_channel_info = disnake.Embed(description=f'''**ID: {channel_id}\n**
                                                                        **Name: {channel_name}\n**
                                                                        **Position: {channel_position}\n**
                                                                        **Mention: {channel_mention}\n**
                                                                        **Channel Type: {title_channel_type}\n**
                                                                        **Category: {channel_category}\n**
                                                                        **Topic: {txt_channel_topic}\n**
                                                                        **For Adult: {txt_channel_for_adult}\n**
                                                                        **Created: {channel_created}**''',
                                                        timestamp=datetime.datetime.now(),
                                                        colour=config.white)
                embed_text_channel_info.set_author(name=f'{channel_name}', icon_url=ctx.guild.icon)
                embed_text_channel_info.set_footer(text=f'{channel_name}', icon_url=ctx.guild.icon)
                await ctx.followup.send(embed=embed_text_channel_info)
                return

            elif channel.type == disnake.ChannelType.voice:
                vc_connected_users_list = channel.guild.get_channel(channel_id).members
                vc_connected_users = len(vc_connected_users_list)
                vc_channel_for_adult = channel.guild.get_channel(channel_id).__getattribute__('nsfw')
                vc_channel_rtc_region = channel.guild.get_channel(channel_id).__getattribute__('rtc_region')
                title_vc_channel_rtc_region = str(vc_channel_rtc_region).title()
                vc_channel_bitrate = channel.guild.get_channel(channel_id).__getattribute__('bitrate')

                if not vc_channel_for_adult:
                    vc_channel_for_adult = 'No'
                elif vc_channel_for_adult:
                    vc_channel_for_adult = 'Yes'

                if not vc_channel_rtc_region:
                    title_vc_channel_rtc_region = 'Automatic'

                embed_voice_channel_info = disnake.Embed(description=f'''**ID: {channel_id}\n**
                                                                     **Name: {channel_name}\n**
                                                                     **Voice Bitrate: {vc_channel_bitrate}\n**
                                                                     **Connected Users: {vc_connected_users}\n**
                                                                     **Channel Type: {title_channel_type}\n**
                                                                     **Category: {channel_category}\n**
                                                                     **RTC Region: {title_vc_channel_rtc_region}\n**
                                                                     **For Adult: {vc_channel_for_adult}**\n
                                                                     **Created: {channel_created}**''',
                                                         timestamp=datetime.datetime.now(),
                                                         colour=config.white)
                embed_voice_channel_info.set_author(name=f'{channel_name}', icon_url=ctx.guild.icon)
                embed_voice_channel_info.set_footer(text=f'{channel_name}', icon_url=ctx.guild.icon)
                await ctx.followup.send(embed=embed_voice_channel_info)
                return

            elif channel.type == disnake.ChannelType.category:
                ct_category_for_adult = channel.guild.get_channel(channel_id).__getattribute__('nsfw')

                if not ct_category_for_adult:
                    ct_category_for_adult = 'No'
                elif ct_category_for_adult:
                    ct_category_for_adult = 'Yes'

                embed_category_info = disnake.Embed(description=f'''**ID: {channel_id}\n**
                                                                **Name: {channel_name}\n**
                                                                **Type: {title_channel_type}\n**
                                                                **For Adult: {ct_category_for_adult}\n**
                                                                **Created: {channel_created}**''',
                                                    timestamp=datetime.datetime.now(),
                                                    colour=config.white)
                embed_category_info.set_author(name=f'{channel_name}', icon_url=ctx.guild.icon)
                embed_category_info.set_footer(text=f'{channel_name}', icon_url=ctx.guild.icon)
                await ctx.followup.send(embed=embed_category_info)
                return

        except Exception as e:
            await ctx.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                description=f'**{e}**',
                                                color=config.red,
                                                timestamp=datetime.datetime.now())))
        return


def setup(bot):
    """Загружает модуль"""
    bot.add_cog(Utility(bot))
