import discord
import config
intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('!hello'):
        await message.channel.send('Selamlar!')
    if message.content.startswith('!info'):
        await message.channel.send("Bu bot Recep Mert Efe tarafından yapılmıştır. Botun amacı Discord sunucularında kullanıcılarla etkileşim kurmaktır. Daha fazla bilgi için lütfen geliştirici ile iletişime geçin.")
client.run(config.token)
