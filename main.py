import os
import datetime
from disnake.ext.commands import InteractionBot
import config
import disnake
import sqlite3



intents = disnake.Intents.default()
bot = InteractionBot(intents=disnake.Intents.all(), activity=disnake.Game(name="/help"))
version = '1.0.0'
db = sqlite3.connect('Loona_bot.db')


@bot.event
async def on_ready():
    """Выдает уведомления в терминал о загруженных модулях и подключениях, так же подключает модули из папки cogs"""

    print(f'{bot.user} Online! ' + f'V {version}')

    for file in os.listdir('cogs'):
        if file.endswith('.py'):
            bot.load_extension(f'cogs.{file[:-3]}')
            print(f'Extension {file[:-3]} loaded!')
    if db:
        print(f'Database connected!')
    return


@bot.event
async def on_member_join(member):
    """Выдает роль и уведомление в системный канал при входе участника на сервер

    :arg: member
    :return: None"""

    try:
        system_channel = member.guild.system_channel
        c = db.cursor()
        server_name = member.guild.name
        server_name_no_space = server_name.replace(" ", "")
        c.execute("""CREATE TABLE IF NOT EXISTS {} (start_role_id INTEGER, start_auto_give STRING, boost_role_id INTEGER, boost_auto_give STRING)""".format(server_name_no_space))
        db.commit()
        select_start_role = c.execute("""SELECT start_role_id FROM {}""".format(server_name_no_space)).fetchone()
        select_start_auto_give = c.execute("""SELECT start_auto_give FROM {}""".format(server_name_no_space)).fetchone()
        start_role_on_server = disnake.utils.get(member.guild.roles, id=select_start_role[0])
        permissions = system_channel.permissions_for(member.guild.me)

        embed_join = disnake.Embed(
            description=f'**Welcome: {member.mention}**',
            color=config.white,
            timestamp=datetime.datetime.now())

        if (select_start_auto_give[0] == "Enabled"
        and system_channel is not None
        and start_role_on_server is not None
        and permissions.view_channel is True):
            await member.add_roles(disnake.utils.get(member.guild.roles, id=select_start_role[0]))
            embed_join.set_image(url=config.join_art)
            await system_channel.send(embed=embed_join)
            return
        elif (select_start_auto_give[0] == "Enabled"
        and system_channel is not None
        and start_role_on_server is not None
        and permissions.view_channel is False):
            await member.add_roles(disnake.utils.get(member.guild.roles, id=select_start_role[0]))
            return
        elif (select_start_auto_give[0] == "Enabled"
        and system_channel is not None
        and start_role_on_server is None
        and permissions.view_channel is True):
            embed_join.set_image(url=config.join_art)
            await system_channel.send(embed=embed_join)
            await system_channel.send(embed=disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                          description=f"**The start_role is missing from the auto-giving**",
                                                          color=config.red,
                                                          timestamp=datetime.datetime.now()))
            return
        elif (select_start_auto_give[0] == "Enabled"
        and system_channel is None):
            await member.add_roles(disnake.utils.get(member.guild.roles, id=select_start_role[0]))
            return
        elif (select_start_auto_give[0] == "Disabled"
        and system_channel is not None):
            embed_join.set_image(url=config.join_art)
            await system_channel.send(embed=embed_join)
            return
        elif (select_start_auto_give[0] == "Disabled"
        and system_channel is None):
            pass
    except Exception as e:
        system_channel = member.guild.system_channel
        permissions = system_channel.permissions_for(member.guild.me)
        if (system_channel is not None
        and permissions.view_channel is True):
            error_embed = disnake.Embed(title='⚠️ ERROR! ⚠️',
                                        description=f'**{e}**',
                                        color=config.red,
                                        timestamp=datetime.datetime.now())
            await system_channel.send(embed=error_embed)
            return
        elif system_channel is None:
            pass


@bot.event
async def on_member_remove(member):
    """Выдает уведомление в системный канал на сервере, когда кто то выходит из него

    :param member:
    :return: None"""

    try:
        system_channel = member.guild.system_channel
        permissions = system_channel.permissions_for(member.guild.me)
        if (system_channel is not None
        and permissions.view_channel is True):
            embed_remove = disnake.Embed(
                description=f'**Member: {member.mention} is now being removed**',
                color=config.red,
                timestamp=datetime.datetime.now())
            embed_remove.set_image(url=config.remove_art)
            await system_channel.send(embed=embed_remove)
            return
        elif system_channel is None:
            pass
        elif member.id == bot.user.id:
            pass
    except Exception as e:
        system_channel = member.guild.system_channel
        permissions = system_channel.permissions_for(member.guild.me)
        if (system_channel is not None
        and permissions.view_channel):
            error_embed = disnake.Embed(title='⚠️ ERROR! ⚠️',
                                        description=f'**{e}**',
                                        color=config.red,
                                        timestamp=datetime.datetime.now())
            await system_channel.send(embed=error_embed)
            return
        elif system_channel is None:
            pass
        elif permissions.view_channel is None:
            pass


@bot.event
async def premium_guild_subscription(member):
    """Выдает роль и уведомление в системный канал при бусте сервера участником

    :arg: member
    :return: None"""

    try:
        system_channel = member.guild.system_channel
        c = db.cursor()
        server_name = member.guild.name
        server_name_no_space = server_name.replace(" ", "")
        c.execute("""CREATE TABLE IF NOT EXISTS {} (start_role_id INTEGER, start_auto_give STRING, boost_role_id INTEGER, boost_auto_give STRING)""".format(server_name_no_space))
        db.commit()
        select_boost_role = c.execute("""SELECT boost_role_id FROM {}""".format(server_name_no_space)).fetchone()
        select_boost_auto_give = c.execute("""SELECT boost_auto_give FROM {}""".format(server_name_no_space)).fetchone()
        boost_role_on_server = disnake.utils.get(member.guild.roles, id=select_boost_role[0])
        permissions = system_channel.permissions_for(member.guild.me)
        
        embed_boost = disnake.Embed(title=f'Thanks for boosting our guild!',
                                    description=f'**Member: {member.mention} is now being boosted by {member.guild.name}!**',
                                    color=config.pink,
                                    timestamp=datetime.datetime.now())

        if (select_boost_auto_give[0] == "Enabled"
        and system_channel is not None
        and boost_role_on_server is not None
        and permissions.view_channel is True):
            await member.add_roles(disnake.utils.get(member.guild.roles, id=select_boost_role[0]))
            embed_boost.set_image(url=config.boost_art)
            await system_channel.send(embed=embed_boost)
            return
        elif (select_boost_auto_give[0] == "Enabled"
        and system_channel is not None
        and boost_role_on_server is not None
        and permissions.view_channel is False):
            await member.add_roles(disnake.utils.get(member.guild.roles, id=select_boost_role[0]))
            return
        elif (select_boost_auto_give[0] == "Enabled"
        and system_channel is not None
        and boost_role_on_server is None
        and permissions.view_channel is True):
            embed_boost.set_image(url=config.boost_art)
            await system_channel.send(embed=embed_boost)
            await system_channel.send(embed=disnake.Embed(title='⚠️ ERROR! ⚠️',
                                                          description=f"**The start_role is missing from the auto-giving**",
                                                          color=config.red,
                                                          timestamp=datetime.datetime.now()))
            return
        elif (select_boost_auto_give[0] == "Enabled"
              and system_channel is None):
            await member.add_roles(disnake.utils.get(member.guild.roles, id=select_boost_role[0]))
            return
        elif (select_boost_auto_give[0] == "Disabled"
              and system_channel is not None):
            embed_boost.set_image(url=config.boost_art)
            await system_channel.send(embed=embed_boost)
            return
        elif (select_boost_auto_give[0] == "Disabled"
              and system_channel is None):
            pass
    except Exception as e:
        system_channel = member.guild.system_channel
        permissions = system_channel.permissions_for(member.guild.me)
        if (system_channel is not None
                and permissions.view_channel is True):
            error_embed = disnake.Embed(title='⚠️ ERROR! ⚠️',
                                        description=f'**{e}**',
                                        color=config.red,
                                        timestamp=datetime.datetime.now())
            await system_channel.send(embed=error_embed)
            return
        elif system_channel is None:
            pass


if __name__ == '__main__':
    def run():
        bot.run(os.environ.get('DISCORD_TOKEN'))

    run()
