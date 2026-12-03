from dataclasses import dataclass


@dataclass
class MarketCandle:

    # Posizione nel grafico
    x: int = 0
    y: int = 0

    # Dimensioni
    width: int = 0
    height: int = 0

    # Corpo della candela
    body_width: int = 0
    body_height: int = 0

    # Ombre
    upper_wick: int = 0
    lower_wick: int = 0

    # Prezzi (saranno calcolati più avanti)
    open: float = 0.0
    close: float = 0.0
    high: float = 0.0
    low: float = 0.0

    # Colore
    color: str = ""

    # Direzione
    bullish: bool = False
    bearish: bool = False

    # Forza della candela
    strength: float = 0.0

    # Indice nel grafico
    index: int = 0