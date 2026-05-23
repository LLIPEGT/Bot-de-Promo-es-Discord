from dataclasses import dataclass
from typing import Optional


@dataclass
class Promocao:
    """Representa uma promoção extraída do site."""

    nome: str
    antigo: str
    novo: str
    percent: int
    link: str
    image: Optional[str]
