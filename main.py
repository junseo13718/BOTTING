import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
import random
from PIL import Image, ImageDraw, ImageFont

load_dotenv()

echo_users = {}
updown_games = {}

TOKEN = os.getenv("DISCORD_TOKEN")
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

ASCII_CHARS = "@%#*+=-:."

def text_to_ascii(text, font_path, font_size=50, output_width=80, scale=0.45):
   font = ImageFont.truetype(font_path, font_size)




   temp_img = Image.new("L", (1, 1), 255)
   temp_draw = ImageDraw.Draw(temp_img)




   bbox = temp_draw.textbbox((0, 0), text, font=font)




   text_width = bbox[2] - bbox[0]
   text_height = bbox[3] - bbox[1]

   img = Image.new("L", (text_width + 30, text_height + 30), 255)
   draw = ImageDraw.Draw(img)

   draw.text((15, 15), text, font=font, fill=0)

   new_width = output_width
   new_height = int(img.height / img.width * new_width * scale)

   if new_height < 1:
       new_height = 1

   img = img.resize((new_width, new_height))

   pixels = img.getdata()
   ascii_text = ""


   for i, pixel in enumerate(pixels):
       index = pixel * (len(ASCII_CHARS) - 1) // 255
       ascii_text += ASCII_CHARS[index]


       if (i + 1) % new_width == 0:
           ascii_text += "\n"
   return ascii_text

@bot.event
async def on_ready():
    print("봇이 로그인했습니다")



@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.startswith("!"):
        await bot.process_commands(message)
        return

    if message.content == "안녕":
        await message.channel.send("ㅎㅇ")

    if message.author.id in echo_users:
        await message.channel.send(message.content)
        return

    if message.author.id in updown_games:
        if not message.content.isdigit():
            await message.channel.send("숫자만 입력해주세요")
            return

        guess = int(message.content)
        answer = updown_games[message.author.id]["answer"]

        updown_games[message.author.id]["count"] += 1
        count = updown_games[message.author.id]["count"]

        if guess < answer:
            await message.channel.send("UP!")
        elif guess > answer:
            await message.channel.send("DOWN!")
        else:
            await message.channel.send(f"정답입니다! 총 시도 횟수 : {count}")
            del updown_games[message.author.id]

        return







    await bot.process_commands(message)


@bot.command()
async def ping(ctx):
    await ctx.send("pong")

@bot.command()

async def logo(ctx, *, text):
    if len(text) > 6:
        await ctx.send("6글자 이하로 작성해주세요.")
        return

    font_path = "C/Windows/fonts/malgun.ttf"

    ascii_logo = text_to_ascii(text, font_path)
    await ctx.send(f"'''{ascii_logo}'''")
@bot.command()
async def hello(ctx):
    await ctx.send("hello")

@bot.command()
async def game1(ctx):
    answer = random.randint(1, 100)

    updown_games[ctx.author.id] = {
        "answer" : answer,
        "count" : 0
    }

    await ctx.send(
        "업다운 게임을 시작합니다!\n"
        "1부터 100사이의 숫자를 맞혀보세요.\n"
        "채팅창에 숫자만 입력해주세요."
    )

@bot.command()
async def endgame1(ctx):
    if ctx.author.id in updown_games:
        del updown_games[ctx.author.id]
        await ctx.send("업다운 게임을 종료합니다.")
    else:
        await ctx.send("현재 진행중인 게임이 없습니다.")

@bot.command()
async def echo_on(ctx, *, nickname=None):
    if nickname is None:
        target = ctx.author
    else:
        target = None

    for member in ctx.guild.members:
        if member.display_name == nickname or member.name == nickname:
            target = member
            break
    if target is None:
        await ctx.send("해당 닉네임을 가진 사용자가 없습니다.")
        return
    echo_users[target.id] = True
    await ctx.send(f"{target.id}님을 따라합니다.")

@bot.command()
async def echo_off(ctx, *, nickname=None):
    if nickname is None:
        target = ctx.author
    else:
        target = None

    for member in ctx.guild.members:
        if member.display_name == nickname or member.name == nickname:
            target = member
            break
    if target is None:
        await ctx.send("해당 닉네임을 가진 사용자가 없습니다.")
        return
    echo_users[target.id] = True
    await ctx.send(f"{target.id}님을 따라합니다.")

    if ctx.author.id in echo_users:
        del echo_users[target.id]
        await ctx.send(f"{target.didplay_name}님을 따라 말하기를 종료합니다.")
    else:
        await ctx.send("따라 말하기가 켜져 있기 않습니다.")


bot.run(TOKEN)