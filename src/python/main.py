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
intents.presences       = True

# Criando bot
bot = commands.Bot(command_prefix='#', intents=intents)

# Criando o dementado e a lista de comandos
bot.dementado = ''
bot.comandos = ''

# Eventos
@bot.event
async def on_ready():
    for command in bot.commands:
        bot.comandos += f'- {command} - {command.brief}\n'
    print(f'O pai, {bot.user.name}, tá on!')

@bot.event
async def on_member_join(member):
    await member.send(f'Bem vindo {member.name}, você é um viadão! <3')

@bot.event
async def on_message(message):
    channel = bot.get_channel(1420531838845194312)
    if message.author == bot.user:
        return
    elif message.author.id == bot.dementado:
        await channel.send(f'{message.author.name} está sendo dementado!')
        for i in range(15):
            await message.author.send(f'HAHAHAHAHAH {message.author.name}, você adora um bom: \n {textos.Ascii.PINTO} \n')

    await bot.process_commands(message)

@bot.event
async def on_member_join(member):
    channel = bot.get_channel(1420531838845194312)
    bot.dementado = member.id
    await channel.send(f'O destino de {member.name} foi selado, eu trarei sua ruína!')

# Comandos
@bot.command(
    brief="Manda pinto games",
    description="Comando que envia um pinto games no canal que for chamado"
)
async def pintogames(ctx):
    await ctx.send(f'{ctx.author.mention} adora muito um grande \n {textos.Ascii.PINTO}')

@bot.command(
    brief="Manda foto do cachorro chupetão",
    description="Comando que envia a imagem do cachorro chupetão no canal que for chamado"
)
async def chupetao(ctx, *, msg):
    if int(msg) > 10: msg = 10
    for i in range(int(msg)):
        await ctx.send(file=discord.File('src/images/cachorro-chupetao.jpg'))

@bot.command(
    brief="GGMARLON",
    description="Comando que coloca o usuário na icônica situação do GGMARLON"
)
async def ggmarlon(ctx):
    await ctx.send(f'NÃO MORRA MAIS NO COMEÇO DE NASUS \n({ctx.author.mention}): gg marlon \n(Irelia): quem é marlon poha')

@bot.command(
    brief="Manda frase do SouzaSoul",
    description="Comando que envia uma das frases icônicas do SouzaSoul no canal que for chamado"
)
async def souzasoul(ctx):
    await ctx.send(random.choice(textos.Falas.SOUZA_SOUL))

@bot.command(
    brief="Manda frase do LOL",
    description="Comando que envia uma das frases icônicas de personagens/pessoas influentes de League of Legends no canal que for chamado"
)
async def lol(ctx):
    await ctx.send(random.choice(textos.Falas.LEAGUE_OF_LEGENDS))

@bot.command(
    brief="ESTÃO DE OLHO EM NÓIS DA SILVA",
    description="Comando que envia um ESTÃO DE OLHO EM NÓIS DA SILVA no privado de quem chamar"
)
async def olioemnois(ctx):
    await ctx.author.send(file=discord.File('src/images/olioemnois.jpg'))

@bot.command(
    brief="Roleta waifus",
    description="Comando para roletar waifus no canal que for chamado"
)
async def wx(ctx):
    await ctx.send(f'{ctx.author.mention}, nóis n tem waifu aqui não seu pilantra, os cara cria um bot só pra isso e tu quer q eu faça? VTNC HEIN')
    bot.dementado = ctx.author.id

@bot.command(
    brief="Manda frase do Lima",
    description="Comando que envia um frase icônica do Liminha no canal que for chamado"
)
async def liminha(ctx):
    await ctx.send(random.choice(textos.Falas.LIMALOL))

@bot.command(
    brief="Manda frase do Henrique",
    description="Comando que envia um frase icônica do Henrique no canal que for chamado"
)
async def henrique(ctx):
    await ctx.send(random.choice(textos.Falas.HENRIQUE))

@bot.command(
    brief="Manda frase da Nyx",
    description="Comando que envia um frase icônica da Nyx no canal que for chamado"
)
async def nyx(ctx):
    await ctx.send(random.choice(textos.Falas.NYX))

@bot.command(
    brief="Avalia sua cozida",
    description="Comando que avalia o quão boa será sua próxima cozida no canal que for chamado"
)
async def cozida(ctx):
    await ctx.send(random.choice(textos.Falas.COZIDAS))

@bot.command(
    brief="Denuncia um usuário",
    description="Comando que denuncia o usuário chamado a seguir no canal que for chamado"
)
async def report(ctx, *, msg):
    await ctx.send(f'Sua denúncia de {msg} foi enviada. Nossa equipe agradece! A partida vai continuar agora')

@bot.command(
    brief="Avalia sua gameplay de Yasuo",
    description="Comando que avalia o quão boa será sua próxima partida de Yasuo no canal que for chamado"
)
async def yasuo(ctx):
    await ctx.send(random.choice(textos.Falas.YASUO))

@bot.command(
    brief="Avalia pathing do lima",
    description="Comando que avalia o quão bom será o próximo pathing do Liminha no canal que for chamado"
)
async def pathing(ctx):
    await ctx.send(random.choice(textos.Falas.PATHING))

@bot.command(
    brief="Manda foto do Jean Mago",
    description="Comando que envia a imagem do Jean Mago, mito do mid no canal que for chamado"
)
async def jeanmago(ctx):
    await ctx.send(file=discord.File('src/images/jeanmagolol.jpg'))

@bot.command(
    brief="Manda frase do Garen",
    description="Comando que envia uma das frases do Garen League of Legends no canal que for chamado"
)
async def garen(ctx):
    await ctx.send(random.choice(textos.Falas.GAREN))

@bot.command(
    brief="Manda um mene sueco",
    description="Comando que envia o link de um vídeo icônico de MENES SUECOS no canal que for chamado"
)
async def menessuecos(ctx):
    await ctx.send(f'[mene sueco](<{random.choice(textos.Falas.MENES_SUECOS)}>)')

@bot.command(
    brief="DEMENTE ALGUÉM (O BOT CLAMA PELA AGONIA)",
    description="Comando que prepara o usuário listado a seguir para ser dementado em suas mensagens privadas quando enviar qualquer mensagem no servidor"
)
async def dementar(ctx, member: discord.Member):
    bot.dementado = member.id;
    await ctx.send(f'O destino de {member.name} foi selado, eu trarei sua ruína!')

@bot.command(
    brief="Lista todos comandos",
    description="Comando que lista todos os comandos disponibilizados pelo bot no canal que for chamado"
)
async def comandos(ctx):
    await ctx.send(bot.comandos)

@bot.command(
    brief="Dispara um bala aleatório do tambor contra você",
    description="Comando que utiliza de parâmetro o número de balas a ser colocadas no tambor, e então escolhe um câmara aleatória e à dispara"
)
async def roletarussa2(ctx, *, msg):
    tambor = [0,0,0,0,0,0]
    for i in range(int(msg)):
        tambor[i] = 1
        await ctx.send(f'carrengando...')
    camara = random.randint(0,5)

    if tambor[camara] != 0:
        await ctx.send(f'{ctx.author.mention} foi baleado(a)')
    else:
        await ctx.send(f'{ctx.author.mention} se safou dessa, tente mais uma vez!')

@bot.command(
    brief="Dementa uma pessoa aleatória entre as mencionadas",
    description="Comando que utiliza de parâmetro a menção de usuários, então escolhe um aleatório e o define como o dementado da vez. O BOT CLAMA PELA DOR!"
)
async def dementarrandom(ctx, users: commands.Greedy[discord.Member]):
    ids = []
    for user in users:
        ids.append(user.id)
    if len(ids) < 2:
        await ctx.send(f'{ctx.author.mention} você está tentando me burlar...')
        bot.dementado = ctx.author.id
    else:
        bot.dementado = ids[random.randint(0,len(ids)-1)]
        await ctx.send('Um de vocês será dementado, e só há uma maneira de descobrir \n Mande uma mensagem, eu sei que você quer...')

@bot.command(
    brief="brinca de roleta russa ",
    description="1 em 6 de morrer dog, cuida...."
)
async def roletarussa(ctx):
    numero = random.randint(1, 6)

    if numero == 1:
        await ctx.send(f'morreu dog mau XD 💥')
    else:
        await ctx.send(f'ta safe dog ufa 🗣️')

@bot.command(
    brief="gera um build foda e roubada no dbd",
    description="coloca s, surv, sobrevivente ou survivor para build de surv e 'killer', 'k', 'assasino' ou 'a' pra build de killer"
)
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

        path_name = perk['name'].lower().replace(':', '').replace("'", '').replace(' ', '-')

        await ctx.send(file=discord.File(f'src/images/{path}-perks/{path_name}.png'))

    await ctx.send('boas partidas....')
    await ctx.send(random.choice(textos.Falas.SOUZA_SOUL))

@bot.command(
    brief="amogus",
    description="amogus e o @da pessoa"
)
async def amogus(ctx, member: discord.Member):
    if member == '':
        await ctx.send(textos.Ascii.AMOGUS.replace('nome', ctx.author.name))
    else:
        await ctx.send(textos.Ascii.AMOGUS.replace('nome', member.name))

bot.run(token, log_handler=handler, log_level=logging.DEBUG)