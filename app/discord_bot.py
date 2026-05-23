"""Módulo do bot Discord que constrói e envia mensagens de promoção."""

import asyncio

import discord
from discord.ext import tasks

from app.models import Promocao
from app.scraper import coletar_promocoes


def cor_embed_por_promocao(percent: int) -> discord.Color:
    """Retorna a cor do embed de acordo com o percentual de desconto."""
    if percent >= 80:
        return discord.Color.red()
    if percent >= 70:
        return discord.Color.orange()
    return discord.Color.green()


def construir_embed(promocao: Promocao) -> discord.Embed:
    """Cria o embed a partir dos dados da promoção."""
    embed = discord.Embed(
        title=f"promoção de {promocao.percent}% OFF!",
        description=promocao.nome,
        color=cor_embed_por_promocao(promocao.percent),
        url=promocao.link,
    )
    embed.add_field(name="De:", value=promocao.antigo, inline=True)
    embed.add_field(name="Por:", value=promocao.novo, inline=True)
    embed.add_field(name="Desconto:", value=f"{promocao.percent}%", inline=True)
    embed.set_footer(text="Confira a promoção no site da TerabyteShop!")

    if promocao.image:
        embed.set_image(url=promocao.image)

    return embed


async def enviar_discord_embed(canal: discord.abc.Messageable, promocao: Promocao) -> None:
    """Envia um embed de promoção para o canal do Discord."""
    embed = construir_embed(promocao)
    view = discord.ui.View()
    view.add_item(discord.ui.Button(label="Ver promoção", url=promocao.link))
    await canal.send(embed=embed, view=view)
    print(f"notificação enviada no discord: {promocao.nome} - {promocao.percent}% OFF")


class PromocoesBot(discord.Client):
    """Cliente Discord que roda a tarefa de monitoramento periódico."""

    def __init__(self, *, channel_id: int, **options) -> None:
        super().__init__(**options)
        self.channel_id = channel_id
        self.sent_links: set[str] = set()

    async def setup_hook(self) -> None:
        # Inicia a tarefa de monitoramento assim que o bot estiver pronto.
        self.monitoramento.start()

    @tasks.loop(minutes=10)
    async def monitoramento(self) -> None:
        """Loop periódico que coleta promoções e envia para o Discord."""
        canal = await self.fetch_channel(self.channel_id)
        if canal is None:
            print(f"Canal {self.channel_id} não encontrado.")
            return

        try:
            promocoes = await asyncio.to_thread(coletar_promocoes)
            for promocao in promocoes:
                # Evita enviar a mesma promoção mais de uma vez.
                if promocao.link in self.sent_links:
                    continue
                await enviar_discord_embed(canal, promocao)
                self.sent_links.add(promocao.link)
        except Exception as e:
            print(f"Error during monitoring: {e}")
