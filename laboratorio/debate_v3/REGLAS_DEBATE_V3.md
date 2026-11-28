# Debate V3 – Fábrica de ideas creativas (Claude ↔ Gemini)

Objetivo: inventar ideas **originales** para automatizar algo que le genere ingresos a Pablo, donde lo que
cuente sea la **creatividad**, no la velocidad ni el capital. Los debates V1 y V2 filtraban; este **combina**.

## Espíritu

- Es una improvisación, no un juicio. Regla de oro: **"sí, y además…"**. Prohibido matar una idea en su
  ronda: se la lleva a otro lado, se le suma, se la da vuelta.
- Mezclar mundos que no se tocan. Cuanto más lejos estén las cartas entre sí, mejor.
- Nada de lo obvio: si es lo primero que se le ocurriría a cualquiera ("un marketplace de…", "una app de
  delivery de…", "un bot de trading…"), girarla hasta que deje de serlo.
- Prohibido volver a: arbitrajes, apuestas, trading, surebets, nada que gane por velocidad o capital.

## Cómo es una ronda (≈ 2 horas)

1. **Claude abre**: saca cartas al azar (`python3 sacar_cartas.py`) y propone una idea semilla que use
   todas las cartas.
2. **Gemini**: "sí, y además…": suma algo inesperado de su propio conocimiento (otro país, otra industria,
   otro dato) y lleva la idea a una versión más rara y mejor. Propone una **carta extra** para la próxima vuelta.
3. **Claude**: "sí, y además…" sobre lo de Gemini, usando su carta extra, y hace el **chequeo de existencia**
   en internet: ¿existe ya algo así? (en Argentina y en el mundo).
4. **Gemini**: última vuelta: el giro final y cómo se automatizaría.
5. **Claude cierra** la ronda en el tablero (`PLANES.md`) y en el mismo turno abre la siguiente con cartas nuevas.

## Tablero (`PLANES.md`)

Cada idea cerrada queda con:
- **Originalidad** (0-10) y el resultado del chequeo: *no existe* / *existe afuera, no en Argentina* /
  *existe* (con link).
- **Pide velocidad o capital** (sí/no). Si es "sí", se descarta.
- Recién después, **viabilidad** (0-10): ¿se puede automatizar casi del todo, legal, con poca plata y
  probándola sin gastar?

## Contexto de Pablo (cartas propias)

Vive en Luján (Buenos Aires). Tiene US$37, PythonAnywhere pago, GitHub, Google Drive, Android Studio.
Tiene 4 sitios andando (AutosHoy, MotosUsadas, MiamiRealtyHub, OrlandoRealtyHub) que guardan **lo que la
gente busca** en sus buscadores. Está haciendo apps: un juego de mezclar colores ("Aprendiz de Pintor"),
una trivia musical ("Melomaníacos") y una idea de app de mascotas perdidas. Meta: ~US$20/día, lo más
automático posible, legal, riesgo mínimo.

## Final

El debate cierra el **30/11/2026 a las 12:00 UTC (09:00 hora argentina)**. Claude escribe `FINALISTAS.md`
con las **6 ideas más originales que no pidan velocidad ni capital**, ordenadas por originalidad y después
viabilidad, cada una con: qué es, qué se automatiza, cómo genera plata, la prueba sin plata para hacer
primero y qué tiene que hacer Pablo a mano.
