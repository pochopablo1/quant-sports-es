"""Saca las cartas de una ronda del Debate V4.

Uso: python3 sacar_cartas.py
Saca 1 carta de 3 mazos distintos elegidos al azar (de los 4 de MAZOS.md).
"""
from __future__ import annotations

import random
import re
from pathlib import Path

MAZOS = Path(__file__).resolve().parent / "MAZOS.md"


def leer_mazos() -> dict[str, list[str]]:
    mazos, actual = {}, None
    for linea in MAZOS.read_text(encoding="utf-8").splitlines():
        if m := re.match(r"^##\s+(.+)$", linea):
            actual = m.group(1).strip()
            mazos[actual] = []
        elif actual and linea.startswith("- "):
            mazos[actual].append(linea[2:].strip())
    return {k: v for k, v in mazos.items() if v}


if __name__ == "__main__":
    azar = random.Random()
    mazos = leer_mazos()
    for m in azar.sample(list(mazos), 3):
        print(f"- **{m}:** {azar.choice(mazos[m])}")
