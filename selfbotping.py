import discord
from discord.ext import commands
import time
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='.', self_bot=True, help_command=None, intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')

@bot.command(name='명령어')
async def help_cmd(ctx):
    help_text = (
        "**[사용 가능한 명령어 목록]**\n"
        "```"
        "• .핑: 응답 속도 측정하는거임\n"
        "• .메시지보내기 <내용>: 메시지 전송하는거임\n"
        "• .상태변경 <내용>: 상태 표시 변경\n"
        "• .찬양: 찬양해주는 클라스다 임마\n"
        "• .서버정보: 현재 서버 정보 확인하는거임\n"
        "• .내정보: 내 계정 정보 확인하는거임\n"
        "• .명령어: 도움말 확인하는거임"
        "```"
    )
    await ctx.send(help_text)

@bot.command()
async def 핑(ctx):
    start = time.time()
    msg = await ctx.send("측정중...")
    end = time.time()
    await msg.edit(content=f"퐁! {round((end - start) * 1000)}ms")

@bot.command(name='메시지보내기')
async def send_msg(ctx, *, content: str):
    await ctx.send(content)

@bot.command(name='상태변경')
async def set_game_status(ctx, *, content: str):
    activity = discord.CustomActivity(name=content)
    await bot.change_presence(activity=activity)
    await ctx.send(f"상태가 '{content}'(으)로 변경되었습니다.")

@bot.command(name='찬양')
async def praise(ctx):
    await ctx.send("느금마 찬양!!")

@bot.command(name='서버정보')
async def server_info(ctx):
    server = ctx.guild
    info = f"**[서버 정보]**\n• 이름: {server.name}\n• 멤버 수: {server.member_count}명"
    await ctx.send(info)

@bot.command(name='내정보')
async def my_info(ctx):
    user = bot.user
    info = f"**[내 계정 정보]**\n• 이름: {user.name}\n• ID: {user.id}"
    await ctx.send(info)

bot.run(os.environ["TOKEN"])
