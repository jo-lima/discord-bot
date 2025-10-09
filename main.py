# Imports
import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
from ascii import Ascii
import random

load_dotenv()

token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='#', intents=intents)

souza_soul_falas = ['BARBECUE AND CHILI😋 toda vez que eu🙋‍♂️ engancho😈🗡um survivor🙄 eu vejo👀 quem está a pelo menos 40 metros🧐de mim por 4 segundos🤓 e ganho 25% de stack😜 a cada survivor diferente🤘😒 que engancho🧛‍♂️🩸com o total de 100%😌🤑então eu consigo o dobro de bloodpoints😎🔝 e uma vantagem muito boa na gameplay😏',
'Ok bora lá... bora lá!', 'MEIBE TUMOROU NOTUDEI', 'PIUUUU!', 'AAAAAAAAAAAAAAAAA TOMA!', '🔦👀']

lol_falas = ['*bate na mesa* tsk', 'o meu jungle tá tooop... meu suporte tá no miiiid... e eu vou perder mais uma wave...', 'Olha o grompe de novo mano, CARA A RIOT TA DE SACANAGEM',
'VAI EXPLODIIIIIIIIIIIIIIR!', 'Alguém ai tem um isqueiro?!!!', 'BARÃO MÁGICO PARA BARÃO VERMELHO, RESPONDA!', 'INIMIGO À DOZE HORAS!', 'FICA FLINTONS👋', 'SURSKITYYYYYYY NÃO TEPA SURSKITY!',
'OLHA O FLANK MICÃO!! O FLANK! OLHAAAAAAAAAAAAAAAAAAAA O FLAAAAAAAAAAAANK MICAAAAAAAAAAAAAAAAAAAAAAAAAAAAAO!!!!!!!!', 'OLHA A LANÇA!', 'Tem um gosto meio roxo', 'TU TA AQUI DE NOVO MENÓ',
'YODÃO! MATA O KHAZIX PELO MENOS YODA!', 'DOINB RYZE HACK？英雄联盟 400 CS 24 MIN DOINB RYZE HACK？英雄联盟 400 CS 24 MIN', 'É o guiven que bizarro']

lima_falas = ['PEGUEI O PIOR PATHING', 'to com fomo', 'O QUE QUE EU BUILDO??!!', 'ROUBARAM MEU GAREM OQ EU FAÇO?', 'vo faze um miojão', 'XDDDDDDDDDD', 'FLASH+R+XDXDXDXDXD', 'BORA TOMA UMA',
'BARRA FF', 'QUE PORRA DE PAU GAMES? AI TU SE PERDEU', 'jogos?', 'relaxa que eu sou o terror dos springtraps!', 'VO PRO SAVE', 'VO DE BUILD LATE GAME', ':/']
henrique_falas = ['esse mapa é uma bosta!..', 'ESPERA EU FECHAR TRÊS ITENS QUE TEM JOGO!', 'eu dei não, confia que tem game', 'JOGADOR CARO!🏃🔦']
nyx_falas = ['PAU GAMES?!!', 'Aqui é 15', '/ff', 'games hoje?', 'tomei gap da gata, mb', 'to cozinhando uma build guys, rlx', 'TEM ANGULO PRA NASUS SUP AQUI TA!']

cozidas = ['essa cozida vai dar bom!', 'puta que pariu pior que jarvan sup', 'po, n fede nem cheira essa cozida']
yasuo_arr = ['vai ficar 0/10', 'vai carregar solo esse jogo', 'vai só farmar essa partida XD', 'VAI FARMAR MTA AURA']
pathing_arr = ['liminha vai pegar o pior dos pathings', 'PATHING DUVIDOSO HEIN', 'SLK O HOMEM FEZ O MELHOR PATHING DA HISTÓRIA DO DEBEDÊ']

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
    
@bot.command()
async def pintogames(ctx):
    await ctx.send(f'{ctx.author.mention} adora muito um grande \n {Ascii.PINTO}')

@bot.command()
async def chupetao(ctx):
    await ctx.send(file=discord.File('imgs/cachorro-chupetao.jpg'))

@bot.command()
async def ggmarlon(ctx):
    await ctx.send(f'NÃO MORRA MAIS NO COMEÇO DE NASUS \n({ctx.author.mention}): gg marion \n(Irelia): quem é marlon poha')
    
@bot.command()
async def souzasoul(ctx):
    await ctx.send(random.choice(souza_soul_falas))
    
@bot.command()
async def lol(ctx):
    await ctx.send(random.choice(lol_falas))

@bot.command()
async def olioemnois(ctx):
    await ctx.author.send(file=discord.File('imgs/olioemnois.jpg'))
    
@bot.command()
async def wx(ctx):
    await ctx.send(f'{ctx.author.mention}, nóis n tem waifu aqui não seu pilantra, os cara cria um bot só pra isso e tu quer q eu faça? VTNC HEIN')

@bot.command()
async def liminha(ctx):
    await ctx.send(random.choice(lima_falas))

@bot.command()
async def henrique(ctx):
    await ctx.send(random.choice(henrique_falas))

@bot.command()
async def nyx(ctx):
    await ctx.send(random.choice(nyx_falas))
    
@bot.command()
async def cozida(ctx):
    await ctx.send(random.choice(cozidas))
    
@bot.command()
async def report(ctx, *, msg):
    await ctx.send(f' Sua denúncia de {msg} foi enviada. Nossa equipe agradece! A partida vai continuar agora')
    
@bot.command()
async def yasuo(ctx):
    await ctx.send(random.choice(yasuo_arr))

@bot.command()
async def pathing(ctx):
    await ctx.send(random.choice(pathing_arr))

bot.run(token, log_handler=handler, log_level=logging.DEBUG)