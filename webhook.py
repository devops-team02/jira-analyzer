import discord

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


def _split_message(message):
    start = 0
    while start < len(message):
        end = min(start + 2000, len(message))
        if end < len(message):
            for index in range(end - 1, start, -1):
                if message[index].isspace():
                    end = index + 1
                    break
        yield message[start:end]
        start = end


def send_webhook_message(message, webhook_url):
    webhook = discord.SyncWebhook.from_url(
        webhook_url
    )
    for chunk in _split_message(message):
        webhook.send(chunk)