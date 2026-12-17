import discord
from discord.ext import commands
from logic import clasificador
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def prueba(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./Pictures/{file_name}")
            await ctx.send("Se ha guardado el archivo")
    else:
        await ctx.send("No se ha enviado ningun archivo")


@bot.command()
async def detect_IA(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./Pictures/{file_name}")
            await ctx.send(clasificador(f"./Pictures/{file_name}"))
    else:
        await ctx.send("No se ha enviado ningun archivo")

bot.run("TOKEN")
