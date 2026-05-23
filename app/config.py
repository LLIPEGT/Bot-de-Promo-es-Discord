"""Configuration values used by the Discord promotion bot."""

import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

root_dir = Path(__file__).resolve().parent.parent
possible_env_paths = [
    Path(__file__).resolve().parent / ".env",
    root_dir / ".env",
]

for env_path in possible_env_paths:
    if load_dotenv is not None and env_path.exists():
        load_dotenv(env_path)
        break

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
if not BOT_TOKEN:
    raise RuntimeError(
        "BOT_TOKEN não encontrado. Crie um arquivo .env na raiz ou em app/ com BOT_TOKEN=<seu token>"
    )

DISCORD_CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID", "0"))
PROMO_URL = "https://www.terabyteshop.com.br/promocoes"
MIN_DISCOUNT_PERCENT = 50
SCRAPE_WAIT_SECONDS = 5
