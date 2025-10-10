# Imports
import discord
from   discord.ext import commands
import logging
from   dotenv import load_dotenv
import os
import random
import time

# Etc
import textos

# Setup token e log
load_dotenv()
token   = os.getenv('DISCORD_TOKEN')
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

# Intents
intents = discord.Intents.default()
intents.message_content = True
intents.members         = True

# Criando bot
bot = commands.Bot(command_prefix='#', intents=intents)

# Eventos
@bot.event
async def on_ready():
    print(f'O pai, {bot.user.name}, tá on!')

@bot.event
async def on_member_join(member):
    await member.send(f'Bem vindo {member.name}, você é um viadão! <3')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    await bot.process_commands(message)

# Comandos
@bot.command()
async def pintogames(ctx):
    await ctx.send(f'{ctx.author.mention} adora muito um grande \n {textos.Ascii.PINTO}')

@bot.command()
async def chupetao(ctx):
    await ctx.send(file=discord.File('src/images/cachorro-chupetao.jpg'))

@bot.command()
async def ggmarlon(ctx):
    await ctx.send(f'NÃO MORRA MAIS NO COMEÇO DE NASUS \n({ctx.author.mention}): gg marlon \n(Irelia): quem é marlon poha')

@bot.command()
async def souzasoul(ctx):
    await ctx.send(random.choice(textos.Falas.SOUZA_SOUL))

@bot.command()
async def lol(ctx):
    await ctx.send(random.choice(textos.Falas.LEAGUE_OF_LEGENDS))

@bot.command()
async def olioemnois(ctx):
    await ctx.author.send(file=discord.File('src/images/olioemnois.jpg'))

@bot.command()
async def wx(ctx):
    await ctx.send(f'{ctx.author.mention}, nóis n tem waifu aqui não seu pilantra, os cara cria um bot só pra isso e tu quer q eu faça? VTNC HEIN')

@bot.command()
async def liminha(ctx):
    await ctx.send(random.choice(textos.Falas.LIMALOL))

@bot.command()
async def henrique(ctx):
    await ctx.send(random.choice(textos.Falas.HENRIQUE))

@bot.command()
async def nyx(ctx):
    await ctx.send(random.choice(textos.Falas.NYX))

@bot.command()
async def cozida(ctx):
    await ctx.send(random.choice(textos.Falas.COZIDAS))

@bot.command()
async def report(ctx, *, msg):
    await ctx.send(f'Sua denúncia de {msg} foi enviada. Nossa equipe agradece! A partida vai continuar agora')

@bot.command()
async def yasuo(ctx):
    await ctx.send(random.choice(textos.Falas.YASUO))

@bot.command()
async def pathing(ctx):
    await ctx.send(random.choice(textos.Falas.PATHING))

@bot.command()
async def jeanmago(ctx):
    await ctx.send(file=discord.File('src/images/jeanmagolol.jpg'))

@bot.command()
async def garen(ctx):
    await ctx.send(random.choice(textos.Falas.GAREN))

@bot.command()
async def menessuecos(ctx):
    await ctx.send(f'[mene sueco]({random.choice(textos.Falas.MENES_SUECOS)})')

@bot.command()
async def roletarussa(ctx):
    numero = random.randint(1, 6)

    if numero == 1:
        await ctx.send(f'morreu dog mau XD 💥')
    else:
        await ctx.send(f'ta safe dog ufa 🗣️')

bot.run(token, log_handler=handler, log_level=logging.DEBUG)