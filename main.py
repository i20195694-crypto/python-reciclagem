import discord
from discord.ext import commands
import random
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh: int = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def meme(ctx):
    lista = os.listdir('images')

    imagem_selecionada = random.choice(lista)

    caminho = f'images/{imagem_selecionada}'

    with open(caminho, 'rb') as f:
        picture = discord.File(f)

    await ctx.send(file=picture)

@bot.command()
async def reciclar(ctx):
    ideias = [
        "Você pode separar o lixo em reciclável, orgânico, papel, metal e outros.",
        "Reutilizar materiais que você jogaria fora. Ex: uma caixa de papelão pode virar um porta-joias."
    ]
    await ctx.send(random.choice(ideias))

@bot.command()
async def meioambiente(ctx):
    ideias = [
        "você pode reaproveitar Ex: usar uma garrafa pet para guar alimentos como feijão arroz e outros.",
        "não ficar jogando lixo sem ser nas lixeiras."
    ]
    await ctx.send(random.choice(ideias))

bot.run("TOKEN")
