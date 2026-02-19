from typing import Optional
import disnake
from disnake.ext import commands
import datetime
from disnake import Localized
import config
from Paginator import CreatePaginator
from main import db, version


class General(commands.Cog):
    """Модуль бота с разными командами"""
    def __init__(self, bot):
        self.bot = bot
        self.ctx = disnake.ApplicationCommandInteraction


    @commands.slash_command(name="avatar", description="Display user avatar")
    async def user_avatar(self, ctx, user: disnake.User = commands.Param(description='Enter the user')):
        """Отправляет ембед сообщение со ссылкой на аватарку пользователя в полном разрешении

        :param ctx: disnake.ApplicationCommandInteraction
        :param user: disnake.User
        :return: None"""

        try:
            await ctx.response.defer(with_message=True, ephemeral=True)
            user_avatar_url = user.avatar.url
            user_name = user.global_name
            user_id = user.id

            embed_avatar = disnake.Embed(title=user_name,
                                         description=f'[Link to full image]({user_avatar_url})',
                                         color=config.white,
                                         timestamp=datetime.datetime.now())
            embed_avatar.set_image(url=user_avatar_url)
            embed_avatar.set_footer(text="User ID: " + str(user_id))
            await ctx.followup.send(embed=embed_avatar)
            return

        except Exception as e:
            await ctx.send(embed=(disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                description=f'{e}',
                                                color=config.red,
                                                timestamp=datetime.datetime.now())))
            return

    @commands.slash_command(name="auto_role", description="Select a role for those who enter the server or boost it")
    async def start_role(self ,ctx, start_role: Optional[disnake.Role] = commands.Param(description='Enter the role that will be assigned to the member when logging into the server', default=None),
    start_auto_give: str = commands.Param(description='Enables and disables the issuance of the start role', choices=(
        Localized('Enabled', key='ENABLED'),
        Localized('Disabled', key='DISABLED'),
    ),default=None), boost_role: Optional[disnake.Role] = commands.Param(description='Enter the role that will be assigned to the member when the server is boosted', default=None),
    boost_auto_give: str = commands.Param(description='Enables and disables the issuance of the boost role',choices=(
        Localized('Enabled', key='ENABLED'),
        Localized('Disabled', key='DISABLED'),
    ),default=None)):
        """Записывает в базу данных айди выбранных ролей и параметр включена ли авто выдача роли на сервере и отправляет
        ембед сообщение

        :param ctx: disnake.ApplicationCommandInteraction
        :param start_role: disnake.Role
        :param start_auto_give: str
        :param boost_role: disnake.Role
        :param boost_auto_give: str
        :return: None"""

        c = db.cursor()
        server_name = ctx.guild.name
        server_name_no_space = server_name.replace(" ", "")
        c.execute("""CREATE TABLE IF NOT EXISTS {} (start_role_id INTEGER, start_auto_give STRING, boost_role_id INTEGER, boost_auto_give STRING)""".format(server_name_no_space))
        db.commit()
        select_start_role = c.execute("""SELECT start_role_id FROM {}""".format(server_name_no_space)).fetchone()
        select_start_auto_give = c.execute("""SELECT start_auto_give FROM {}""".format(server_name_no_space)).fetchone()
        select_boost_role = c.execute("""SELECT boost_role_id FROM {}""".format(server_name_no_space)).fetchone()
        select_boost_auto_give = c.execute("""SELECT boost_auto_give FROM {}""".format(server_name_no_space)).fetchone()
        await ctx.response.defer(with_message=True, ephemeral=True)
        if ctx.author.id == ctx.guild.owner.id:
            try:
                if (start_role is not None
                and start_auto_give is not None
                and boost_role is not None
                and boost_auto_give is not None
                and select_start_role is None
                and select_start_auto_give is None
                and select_boost_role is None
                and select_boost_auto_give is None):
                    start_role_id = start_role.id
                    boost_role_id = boost_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role_id,
                                                                     start_auto_give, boost_role_id, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role selected: {boost_role.mention}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is not None
                and boost_role is not None
                and boost_auto_give is None
                and select_start_role is None
                and select_start_auto_give is None
                and select_boost_role is None):
                    start_role_id = start_role.id
                    boost_role_id = boost_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role_id,
                                                                     start_auto_give, boost_role_id, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}**\n
                                                                                **Start role auto-giving: {start_auto_give.upper()}**\n
                                                                                **Boost role selected: {boost_role.mention}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is not None
                and boost_role is None
                and boost_auto_give
                and select_start_role is None
                and select_start_auto_give is None
                and select_boost_auto_give is None):
                    start_role_id = start_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role_id,
                                                                        start_auto_give, boost_role, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is not None
                and boost_role is None
                and boost_auto_give is None
                and select_start_role is None
                and select_start_auto_give is None):
                    start_role_id = start_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role_id,
                                                                        start_auto_give, boost_role, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Start role auto-giving: {start_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is None
                and boost_role is not None
                and boost_auto_give is not None
                and select_start_role is None
                and select_boost_role is None
                and select_boost_auto_give is None):
                    start_role_id = start_role.id
                    boost_role_id = boost_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role_id,
                                                                     start_auto_give, boost_role_id, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Boost role selected: {boost_role.mention}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is None
                and boost_role is not None
                and boost_auto_give is None
                and select_start_role is None
                and select_boost_role is None):
                    start_role_id = start_role.id
                    boost_role_id = boost_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role_id,
                                                                     start_auto_give, boost_role_id, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Boost role selected: {boost_role.mention}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is None
                and boost_role is None
                and boost_auto_give is not None
                and select_start_role is None
                and select_boost_auto_give is None):
                    start_role_id = start_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role_id,
                                                                        start_auto_give, boost_role, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}**\n
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is None
                and boost_role is None
                and boost_auto_give is None
                and select_start_role is None):
                    start_role_id = start_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role_id,
                                                                        start_auto_give, boost_role, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is not None
                and boost_role is not None
                and boost_auto_give is not None
                and select_start_auto_give is None
                and select_boost_role is None
                and select_boost_auto_give is None):
                    boost_role_id = boost_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role,
                                                                  start_auto_give, boost_role_id, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role selected: {boost_role.mention}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is not None
                and boost_role is not None
                and boost_auto_give is None
                and select_start_auto_give is None
                and select_boost_role is None):
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role,
                                                                     start_auto_give, boost_role, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role selected: {boost_role.mention}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is not None
                and boost_role is None
                and boost_auto_give is not None
                and select_start_auto_give is None
                and select_boost_auto_give is None):
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role,
                                                                     start_auto_give, boost_role, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is not None
                and boost_role is None
                and boost_auto_give is None
                and select_start_auto_give is None):
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role,
                                                                     start_auto_give, boost_role, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role auto-giving: {start_auto_give.upper()}\n**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is None
                and boost_role is not None
                and boost_auto_give is not None
                and select_boost_role is None
                and select_boost_auto_give is None):
                    boost_role_id = boost_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role,
                                                                  start_auto_give, boost_role_id, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Boost role selected: {boost_role.mention}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is None
                and boost_role is not None
                and boost_auto_give is None
                and select_boost_role is None):
                    boost_role_id = boost_role.id
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role,
                                                                  start_auto_give, boost_role_id, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Boost role selected: {boost_role.mention}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is None
                and boost_role is None
                and boost_auto_give is not None
                and select_start_auto_give is None):
                    c.execute("""INSERT INTO {} VALUES (?, ?, ?, ?)""".format(server_name_no_space), (start_role,
                                                                     start_auto_give, boost_role, boost_auto_give))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is not None
                and boost_role is not None
                and boost_auto_give is not None
                and select_start_role is not None
                and select_start_auto_give is not None
                and select_boost_role is not None
                and select_boost_auto_give is not None):
                    start_role_id = start_role.id
                    boost_role_id = boost_role.id
                    c.execute("""UPDATE {} SET start_role_id = ?, start_auto_give = ?, boost_role_id = ?, boost_auto_give = ?""".format(server_name_no_space), (start_role_id, start_auto_give, boost_role_id, boost_auto_give,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role selected: {boost_role.mention}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is not None
                and boost_role is not None
                and boost_auto_give is None
                and select_start_role is not None
                and select_start_auto_give is not None
                and select_boost_role is not None):
                    start_role_id = start_role.id
                    boost_role_id = boost_role.id
                    c.execute("""UPDATE {} SET start_role_id = ?, start_auto_give = ?, boost_role_id = ?""".format(server_name_no_space), (start_role_id, start_auto_give, boost_role_id,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role selected: {boost_role.mention}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is not None
                and boost_role is None
                and boost_auto_give is not None
                and select_start_role is not None
                and select_start_auto_give is not None
                and select_boost_auto_give is not None):
                    start_role_id = start_role.id
                    c.execute("""UPDATE {} SET start_role_id = ?, start_auto_give = ?, boost_auto_give = ?""".format(server_name_no_space), (start_role_id, start_auto_give, boost_auto_give,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is not None
                and boost_role is None
                and boost_auto_give is None
                and select_start_role is not None
                and select_start_auto_give is not None):
                    start_role_id = start_role.id
                    c.execute("""UPDATE {} SET start_role_id = ?, start_auto_give = ?""".format(server_name_no_space), (start_role_id, start_auto_give,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Start role auto-giving: {start_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is None
                and boost_role is not None
                and boost_auto_give is not None
                and select_start_role is not None
                and select_boost_role is not None
                and select_boost_auto_give is not None):
                    start_role_id = start_role.id
                    boost_role_id = boost_role.id
                    c.execute("""UPDATE {} SET start_role_id = ?, boost_role_id = ?, boost_auto_give = ?""".format(server_name_no_space), (start_role_id, boost_role_id, boost_auto_give,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Boost role selected: {boost_role.mention}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is None
                and boost_role is not None
                and boost_auto_give is None
                and select_start_role is not None
                and select_boost_role is not None):
                    start_role_id = start_role.id
                    boost_role_id = boost_role.id
                    c.execute("""UPDATE {} SET start_role_id = ?, boost_role_id = ?""".format(server_name_no_space), (start_role_id, boost_role_id,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Boost role selected: {boost_role.mention}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is None
                and boost_role is None
                and boost_auto_give is not None
                and select_start_role is not None
                and select_boost_auto_give is not None):
                    start_role_id = start_role.id
                    c.execute("""UPDATE {} SET start_role_id = ?, boost_auto_give = ?""".format(server_name_no_space), (start_role_id, boost_auto_give,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is not None
                and start_auto_give is None
                and boost_role is None
                and boost_auto_give is None
                and select_start_role is not None):
                    start_role_id = start_role.id
                    c.execute("""UPDATE {} SET start_role_id = ?""".format(server_name_no_space), (start_role_id,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role selected: {start_role.mention}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is not None
                and boost_role is not None
                and boost_auto_give is not None
                and select_start_auto_give is not None
                and select_boost_role is not None
                and select_boost_auto_give is not None):
                    boost_role_id = boost_role.id
                    c.execute("""UPDATE {} SET start_auto_give = ?, boost_role_id = ?, boost_auto_give = ?""".format(server_name_no_space), (start_auto_give, boost_role_id, boost_auto_give,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role selected: {boost_role.mention}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is not None
                and boost_role is not None
                and boost_auto_give is None
                and select_start_auto_give is not None
                and select_boost_role is not None):
                    c.execute("""UPDATE {} SET start_auto_give = ?, boost_role_id = ?""".format(server_name_no_space), (start_auto_give, boost_role,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role selected: {boost_role.mention}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is not None
                and boost_role is None
                and boost_auto_give is not None
                and select_start_auto_give is not None
                and select_boost_auto_give is not None):
                    c.execute("""UPDATE {} SET start_auto_give = ?, boost_auto_give = ?""".format(server_name_no_space), (start_auto_give, boost_auto_give,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role auto-giving: {start_auto_give.upper()}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is not None
                and boost_role is None
                and boost_auto_give is None
                and select_start_auto_give is not None):
                    c.execute("""UPDATE {} SET start_auto_give = ?""".format(server_name_no_space), (start_auto_give,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Start role auto-giving: {start_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is None
                and boost_role is not None
                and boost_auto_give is not None
                and select_boost_role is not None
                and select_boost_auto_give is not None):
                    boost_role_id = boost_role.id
                    c.execute("""UPDATE {} SET boost_role_id = ?, boost_auto_give = ?""".format(server_name_no_space), (boost_role_id, boost_auto_give,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Boost role selected: {boost_role.mention}\n**
                                                                                **Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is None
                and boost_role is not None
                and boost_auto_give is None
                and select_boost_role is not None):
                    boost_role_id = boost_role.id
                    c.execute("""UPDATE {} SET boost_role_id = ?""".format(server_name_no_space), (boost_role_id,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Boost role selected: {boost_role.mention}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is None
                and boost_role is None
                and boost_auto_give is not None
                and select_start_auto_give is not None):
                    c.execute("""UPDATE {} SET boost_auto_give = ?""".format(server_name_no_space), (boost_auto_give,))
                    db.commit()
                    await ctx.followup.send(embed=disnake.Embed(title="⚙️ SETTINGS ⚙️",
                                                                description=f"""**Boost role auto-giving: {boost_auto_give.upper()}**""",
                                                                color=config.white,
                                                                timestamp=datetime.datetime.now()))
                    return
                elif (start_role is None
                and start_auto_give is None
                and boost_role is None
                and boost_auto_give is None):
                    await ctx.followup.send(embed=disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                                description=f'**No options selected**',
                                                                color=config.red,
                                                                timestamp=datetime.datetime.now()))
                    return

            except Exception as e:
                await ctx.followup.send(embed=disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                        description=f'**{e}**',
                                                        color=config.red,
                                                        timestamp=datetime.datetime.now()))
                return

        else:
            await ctx.followup.send(embed=disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                        description=f'To use this command, you must be the owner of this server',
                                                        color=config.red,
                                                        timestamp=datetime.datetime.now()))
            return


    @commands.slash_command(name="info", description="Show information about Loona")
    async def info(self, ctx):
        """Отправляет ембед сообщение с информацией о боте

        :param ctx: disnake.ApplicationCommandInteraction
        :return: None"""

        c = db.cursor()
        server_name = ctx.guild.name
        server_name_no_space = server_name.replace(" ", "")
        select_start_role = c.execute("""SELECT start_role_id FROM {}""".format(server_name_no_space)).fetchone()
        select_start_auto_give = c.execute("""SELECT start_auto_give FROM {}""".format(server_name_no_space)).fetchone()
        select_boost_role = c.execute("""SELECT boost_role_id FROM {}""".format(server_name_no_space)).fetchone()
        select_boost_auto_give = c.execute("""SELECT boost_auto_give FROM {}""".format(server_name_no_space)).fetchone()
        start_role_on_server = disnake.utils.get(ctx.guild.roles, id=select_start_role[0])
        boost_role_on_server = disnake.utils.get(ctx.guild.roles, id=select_boost_role[0])
        await ctx.response.defer(with_message=True, ephemeral=True)
        try:
            if ctx.author.id == ctx.guild.owner.id:
                embed_bot_info = disnake.Embed(description=f"""**VERSION**
                                                           {version}
                                                           **LIBRARY**
                                                           Disnake (Python)
                                                           **DEVELOPERS**
                                                           ksphnik
                                                           
                                                           **FOR SERVER OWNER**
                                                           **Start role selected: {start_role_on_server}**
                                                           **Start role auto-give: {select_start_auto_give[0]}**
                                                           **Boost role selected: {boost_role_on_server}**
                                                           **Boost role auto-give: {select_boost_auto_give[0]}**""",
                                               color=config.white,
                                               timestamp=datetime.datetime.now())
                embed_bot_info.set_author(name="Loona", icon_url=ctx.bot.user.avatar.url)
                await ctx.followup.send(embed=embed_bot_info)
                return
            else:
                embed_bot_info = disnake.Embed(description=f"""**VERSION**
                                                           {version}
                                                           **LIBRARY**
                                                           Disnake (Python)
                                                           **DEVELOPERS**
                                                           ksphnik""",
                                               color=config.white,
                                               timestamp=datetime.datetime.now())
                embed_bot_info.set_author(name="Loona", icon_url=ctx.bot.user.avatar.url)
                await ctx.followup.send(embed=embed_bot_info)
                return
        except Exception as e:
            await ctx.followup.send(embed=disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                        description=f'**{e}**',
                                                        color=config.red,
                                                        timestamp=datetime.datetime.now()))
            return


    @commands.slash_command(name="help", description="Getting help using commands")
    async def help_pages(self, ctx):
        """Отправляет эмбед с информацией о командах бота

        :param ctx: disnake.ApplicationCommandInteraction"""

        await ctx.response.defer(with_message=True, ephemeral=True)
        embeds = [
            disnake.Embed(title="⚙️ PAGE 1 ⚙️", description="""**/kick [member] [reason]** - Kick member
            
                                                                **/ban [member] [reason]** - Ban member
                                                                
                                                                **/unban [member] [reason]** - Unban member
                                                                
                                                                **/clear [count]** - Clear messages
                                                                
                                                                **/give_role [role] [member]** - Assign a role to a participant""",
                                                timestamp=datetime.datetime.now(),
                                                color=config.white),
            disnake.Embed(title="⚙️ PAGE 2 ⚙️", description="""**/take_role [role] [member]** - Take a role from a participant
            
                                                                **/modify_role [role] [new_color] (Specify the color in HEX!) [new_name] [move_after]** - Modify role
                                                                
                                                                **/server_info** - Get server information
                                                                
                                                                **/user_info [member]** - Get user information
                                                                
                                                                **/role_info [role]** - Get role information""",
                                                timestamp=datetime.datetime.now(),
                                                color=config.white),
            disnake.Embed(title="⚙️ PAGE 3 ⚙️", description="""**/channel_info [channel]** - Get channel information
            
                                                                **/avatar [user]** - Get avatar user
                                                                
                                                                **/auto_role [start_role] [start_auto_give] [boost_role] [boost_auto_give]** - Select a role for those who enter the server or boost it
                                                                
                                                                **/info** - Displays information about the bot
                                                                
                                                                **/help** - Displays information about commands""",
                                                timestamp=datetime.datetime.now(),
                                                color=config.white),
        ]

        await ctx.followup.send(embed=embeds[0], view=CreatePaginator(embeds=embeds))
        return


def setup(bot):
    """Загружает модуль"""
    bot.add_cog(General(bot))
