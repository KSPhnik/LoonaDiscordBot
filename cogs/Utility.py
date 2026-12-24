import datetime
import disnake
from disnake.ext import commands
import config


class Utility(commands.Cog):
    """Module containing secondary bot commands"""
    def __init__(self, bot):
        self.bot = bot

    @staticmethod
    def _build_error_embed(err: str) -> disnake.Embed:
        return disnake.Embed(
            title='⚠️ ERROR! ⚠️',
            description=f"**{err}**",
            color=config.red,
            timestamp=datetime.datetime.now()
        )

    @staticmethod
    def _bool_to_yes_no(value: bool) -> str:
        value = "Yes" if value else "No"
        return value

    @staticmethod
    def _build_info_embeds(description: str,
                           name: str,
                           icon: str | None,
                           color: disnake.Color = config.white) -> disnake.Embed:
        """Create a standardized warning embed"""
        return disnake.Embed(
            description=description,
            color=color,
            timestamp=datetime.datetime.now()
        ).set_author(name=f'{name}', icon_url=icon).set_footer(text=f'{name}', icon_url=icon)

    @commands.slash_command(name='server_info', description='Get server info')
    async def server_info(self, ctx):
        """Send embed message containing information about the server"""
        await ctx.response.defer(with_message=True, ephemeral=True)

        try:
            server_id = ctx.guild.id
            count_member = ctx.guild.member_count
            text_channels_list = ctx.guild.text_channels
            text_channels_count = len(text_channels_list)
            voice_channels_list = ctx.guild.voice_channels
            voice_channels_count = len(voice_channels_list)
            server_name = ctx.guild.name
            server_created = ctx.guild.created_at.strftime("%d/%m/%Y %H:%M:%S")
            server_roles_list = ctx.guild.roles
            server_roles_count = len(server_roles_list)

            server_roles_mentions = [role.mention for role in ctx.guild.roles]
            server_roles_result = ", ".join(server_roles_mentions[:5])

            server_avatar = ctx.guild.icon.url if ctx.guild.icon else None
            server_owner = ctx.guild.owner.mention if ctx.guild.owner else "Unknown"

            embed_server_info = disnake.Embed(
                description=f'**ID: {server_id}** \n'
                            f'**Member count: {count_member}** \n'
                            f'**Channel count: VOICE: {voice_channels_count} | TEXT: {text_channels_count}** \n'
                            f'**Owner: {server_owner}** \n'
                            f'**Roles: {server_roles_result}** \n'
                            f'**Roles count: {server_roles_count}** \n'
                            f'**Created: {server_created}** \n',
                colour=config.white,
                timestamp=datetime.datetime.now()
            )

            embed_server_info.set_footer(text=f'{server_name} Info', icon_url=server_avatar)
            embed_server_info.set_author(name=f'{server_name} Info', icon_url=server_avatar)
            embed_server_info.set_thumbnail(url=server_avatar)

            await ctx.followup.send(embed=embed_server_info)

        except Exception as e:
            await ctx.followup.send(embed=self._build_error_embed(str(e)))


    @commands.slash_command(name='user_info', description='Get user info')
    async def user_info(self, ctx, user: disnake.Member = commands.Param(description='Enter the user')):
        """Send embed message with information about the selected member"""
        await ctx.response.defer(with_message=True, ephemeral=True)

        try:
            user_id = user.id
            user_name = user.global_name or user.name
            user_status = user.status
            user_roles = user.roles
            user_roles_count = len(user_roles)
            user_joined = user.joined_at.strftime("%d/%m/%Y")
            user_created = user.created_at.strftime("%d/%m/%Y")
            user_avatar = user.display_avatar.url
            user_mention = user.mention

            user_roles_mentions = [role.mention for role in user.roles]
            user_roles_result = ", ".join(user_roles_mentions[:5])
            user_avatar = user_avatar if user.display_avatar.url else None

            embed_user_info = disnake.Embed(
                description=f'**ID: {user_id}** \n'
                            f'**Mention: {user_mention}** \n'
                            f'**Status: {user_status}** \n'
                            f'**Roles: {user_roles_result}** \n'
                            f'**Roles count: {user_roles_count}** \n'
                            f'**Joined: {user_joined}** \n'
                            f'**Created: {user_created}** \n',
                colour=config.white,
                timestamp=datetime.datetime.now())

            embed_user_info.set_footer(text=f'{user_name} Info', icon_url=user_avatar)
            embed_user_info.set_author(name=f'{user_name} Info', icon_url=user_avatar)
            upd_user_info = embed_user_info.set_thumbnail(url=user_avatar)

            await ctx.followup.send(embed=upd_user_info)

        except Exception as e:
            await ctx.followup.send(embed=self._build_error_embed(str(e)))

    @commands.slash_command(name='role_info', description='Get role info')
    async def role_info(self, ctx, role: disnake.Role = commands.Param(description='Enter the role')):
        """Send an embed message with information about the selected role"""
        await ctx.response.defer(with_message=True, ephemeral=True)

        try:
            role_id = role.id
            role_name = role.name
            colour_value = role.color
            role_created = role.created_at.strftime("%d/%m/%Y")
            member_list = role.members
            member_count = len(member_list)
            role_position = role.position
            role_mention = role.mention
            role_mentionable = role.mentionable
            role_hoist = role.hoist
            role_managed = role.managed

            role_mentionable = self._bool_to_yes_no(role_mentionable)
            role_hoist = self._bool_to_yes_no(role_hoist)
            role_managed = self._bool_to_yes_no(role_managed)

            server_avatar = ctx.guild.icon.url if ctx.guild.icon else None

            description = (
                f'**ID: {role_id}** \n'
                f'**Members: {member_count}** \n'
                f'**Position: {role_position}** \n'
                f'**Color: {colour_value}** \n'
                f'**Mentionable: {role_mentionable}** \n'
                f'**Mention: {role_mention}** \n'
                f'**Hoist: {role_hoist}** \n'
                f'**Managed: {role_managed}** \n'
                f'**Created: {role_created}** \n'
            )



            await ctx.followup.send(embed=self._build_info_embeds(
                description,
                name=role_name,
                icon=server_avatar,
                color=colour_value)
            )
        except Exception as e:
            await ctx.followup.send(embed=self._build_error_embed(str(e)))

    @commands.slash_command(name='channel_info', description='Get channel info')
    async def channel_info(self, ctx, channel: disnake.abc.GuildChannel = commands.Param(description='Enter the channel')):
        """Provide information about the selected channel"""
        await ctx.response.defer(with_message=True, ephemeral=True)
        try:
            channel_mention = channel.mention
            channel_id = channel.id
            channel_name = channel.name
            channel_type = channel.type
            title_channel_type = str(channel_type).title()
            channel_category = channel.category
            channel_position = channel.position
            channel_created = channel.created_at.strftime("%d/%m/%Y")

            channel_category = channel.category if channel_category else 'Unavailable'
            server_avatar = ctx.guild.icon.url if ctx.guild.icon else None

            description = (
                f'**ID: {channel_id}** \n'
                f'**Name: {channel_name}** \n'
                f'**Channel Type: {title_channel_type}** \n'
                f'**Category: {channel_category}** \n'
                f'**Created: {channel_created}** \n'
            )

            if isinstance(channel, disnake.TextChannel):
                txt_channel_for_adult = channel.nsfw
                txt_channel_topic = channel.topic if channel.topic else 'Unavailable'
                txt_channel_for_adult = self._bool_to_yes_no(txt_channel_for_adult)

                description += (
                    f'**For Adult: {txt_channel_for_adult}** \n'
                    f'**Position: {channel_position}** \n'
                    f'**Mention: {channel_mention}** \n'
                    f'**Topic: {txt_channel_topic}** \n'
                )

            if isinstance(channel, disnake.VoiceChannel):
                vc_connected_users_list = channel.members
                vc_connected_users = len(vc_connected_users_list)
                vc_channel_rtc_region = channel.rtc_region
                vc_channel_bitrate = channel.bitrate

                vc_channel_rtc_region = channel.rtc_region if vc_channel_rtc_region else "Automatic"
                title_vc_channel_rtc_region = str(vc_channel_rtc_region).title()
                server_avatar = ctx.guild.icon.url if ctx.guild.icon else None

                description += (
                    f'**Voice Bitrate: {vc_channel_bitrate}** \n'
                    f'** Connected Users: {vc_connected_users}** \n'
                    f'** RTC Region: {title_vc_channel_rtc_region}** \n'
                    f'** Created: {channel_created}** \n'
                )

            if isinstance(channel, disnake.CategoryChannel):

                description += (
                    f'**Type: {title_channel_type}** \n'
                )

            await ((ctx.followup.send(embed=self._build_info_embeds(
                name=ctx.guild.name,
                description=description,
                icon=server_avatar)))
            )

        except Exception as e:
            await ctx.followup.send(embed=self._build_error_embed(str(e)))


def setup(bot):
    """Load a module"""
    bot.add_cog(Utility(bot))
