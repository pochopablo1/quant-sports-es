"""Saca las cartas de una ronda del Debate V3.

Uso: python3 sacar_cartas.py [numero_de_ronda]
Saca 1 carta de 3 mazos distintos elegidos al azar. Cada 3 rondas, una de las cartas sale de "Cartas de Pablo". En las rondas impares desde la 3, una sale de "Dólar y fronteras".
"""
from __future__ import annotations

import random
import re
import sys
from pathlib import Path

MAZOS = Path(__file__).resolve().parent / "MAZOS.md"
PABLO = "Cartas de Pablo"
DOLAR = "Dólar y fronteras"


def leer_mazos() -> dict[str, list[str]]:
    mazos, actual = {}, None
    for linea in MAZOS.read_text(encoding="utf-8").splitlines():
        if m := re.match(r"^##\s+(.+)$", linea):
            actual = m.group(1).strip()
            mazos[actual] = []
        elif actual and linea.startswith("- "):
            mazos[actual].append(linea[2:].strip())
    return {k: v for k, v in mazos.items() if v}


def sacar(ronda: int, azar: random.Random) -> list[tuple[str, str]]:
    mazos = leer_mazos()
    comunes = [k for k in mazos if k not in (PABLO, DOLAR)]
    elegidos = azar.sample(comunes, 3)
    if ronda >= 3 and ronda % 2 == 1 and DOLAR in mazos:  # rondas del dólar
        elegidos[0] = DOLAR
    if ronda % 3 == 0 and PABLO in mazos:
        elegidos[-1] = PABLO
    return [(m, azar.choice(mazos[m])) for m in elegidos]


if __name__ == "__main__":
    ronda = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    for mazo, carta in sacar(ronda, random.Random()):
        print(f"- **{mazo}:** {carta}")
