# Imports
import discord
from   discord.ext import commands
import logging
from   dotenv import load_dotenv
import os
import random
import time

# Etc
import db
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

@bot.command()
async def builddbd(ctx, *, msg):
    msg = msg.lower()

    # Possíveis nomes para as roles
    nomes_survivor = ['surv', 'survivor', 's', 'sobrevivente']
    nomes_killer   = ['killer', 'k', 'assasino', 'a']

    # Retornando erro em role inexistent
    if msg.strip() not in [*nomes_survivor, *nomes_killer]:
        await ctx.send('a build tem que ser de killer ou survivor dog....')
        return

    # Selecionando role correta
    if msg.strip() in nomes_survivor:
        path  = 'survivor'
        perks = db.DeadByDaylight.PERKS['survivor']

    else:
        path  = 'killer'
        perks = db.DeadByDaylight.PERKS['killer']

    # Selecionando perks
    tamanho_maximo  = len(perks)
    numeros_gerados = []

    while len(numeros_gerados) != 4:
        numero_aleatorio = random.randint(1, tamanho_maximo - 1)

        if numero_aleatorio not in numeros_gerados:
            numeros_gerados.append(numero_aleatorio)

    # Exibindo nome e imagem
    await ctx.send('olá amigo debedeber, essa é sua build agora:')

    for i in range(4):
        perk = perks[numeros_gerados[i]]

        await ctx.send(f'perk {i + 1}: {perk['name']}')

        if perk['name'] == 'Barbecue & Chilli':
            await ctx.send('SUA BUILD TEM BARBECUE E CHILE!!!!!')

            for i in range(random.randint(1,6)):
                await ctx.send(random.choice(textos.Falas.SOUZA_SOUL))

        await ctx.send(file=discord.File(f'src/images/{path}-perks/{perk['name']}.png'))

    await ctx.send('boas partidas....')
    await ctx.send(random.choice(textos.Falas.SOUZA_SOUL))

bot.run(token, log_handler=handler, log_level=logging.DEBUG)