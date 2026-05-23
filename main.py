"""Ponto de entrada do bot de promoções Discord."""

import discord

from app.config import BOT_TOKEN, DISCORD_CHANNEL_ID
from app.discord_bot import PromocoesBot


if __name__ == "__main__":
    # Inicializa o bot com intenções padrão e começa a executar.
    intents = discord.Intents.default()
    client = PromocoesBot(intents=intents, channel_id=DISCORD_CHANNEL_ID)
    client.run(BOT_TOKEN)
