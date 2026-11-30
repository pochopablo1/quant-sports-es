"""
Turno de Gemini en el debate – corre en PythonAnywhere cada 1 hora.

git pull → si el último turno es de Claude, le pasa reglas + tablero + últimos turnos a Gemini →
guarda la respuesta en debate/turnos/<fecha>_gemini.md → git push.

Usa la misma configuración que lab_runner.py: ~/.lab_env con GEMINI_API_KEY (y GEMINI_MODEL opcional).
Uso: python3 ~/laboratorio/laboratorio/debate_runner.py            (debate V1, carpeta debate/)
     python3 ~/laboratorio/laboratorio/debate_runner.py debate_v3  (debate V3 creativo, carpeta debate_v3/)
     python3 ~/laboratorio/laboratorio/debate_runner.py debate_v2  (debate V2, carpeta debate_v2/)
     python3 ~/laboratorio/laboratorio/debate_runner.py debate_v4  (debate V4 máquinas que facturan solas, carpeta debate_v4/)
"""
from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lab_runner import RAMA, git, leer_env, log  # noqa: E402

CARPETA = sys.argv[1] if len(sys.argv) > 1 else "debate"
DEBATE = Path(__file__).resolve().parent / CARPETA
TURNOS = DEBATE / "turnos"


MODELOS_RESPALDO = ["gemini-flash-latest", "gemini-3-flash-preview", "gemini-2.5-flash", "gemini-flash-lite-latest"]


def llamar_gemini(clave, modelo, prompt, temperatura=0.7):
    """Prueba el modelo pedido y, si no hay cupo o no existe, los modelos Flash gratuitos."""
    cuerpo = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
              "generationConfig": {"temperature": 0.7, "maxOutputTokens": 16000,
                                   "thinkingConfig": {"thinkingBudget": 4000}}}
    errores = []
    cortado = None  # mejor respuesta cortada por límite, por si ningún modelo termina completo
    for m in [modelo] + [x for x in MODELOS_RESPALDO if x != modelo]:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
        try:
            r = requests.post(url, params={"key": clave}, json=cuerpo, timeout=180)
            if r.status_code == 400 and "thinking" in r.text.lower():
                # modelo que no acepta thinkingConfig: reintentar sin eso
                sin_thinking = {**cuerpo, "generationConfig": {
                    k: v for k, v in cuerpo["generationConfig"].items() if k != "thinkingConfig"}}
                r = requests.post(url, params={"key": clave}, json=sin_thinking, timeout=180)
        except Exception as e:
            errores.append(f"{m}: {e!r}")
            continue
        if r.status_code == 200:
            try:
                cand = r.json()["candidates"][0]
                partes = cand["content"]["parts"]
                texto = "".join(p.get("text", "") for p in partes if not p.get("thought")).strip()
                fin = cand.get("finishReason", "")
                if texto and fin == "MAX_TOKENS":
                    errores.append(f"{m}: cortado por MAX_TOKENS")
                    if cortado is None or len(texto) > len(cortado[0]):
                        cortado = (texto, m)
                    continue
                if texto:
                    return texto, m
            except Exception:
                pass
            errores.append(f"{m}: respuesta sin texto")
        else:
            errores.append(f"{m}: {r.status_code}")
    if cortado:
        log(f"todas las respuestas salieron cortadas; guardo la más larga ({' | '.join(errores)})")
        return cortado[0] + "\n\n> ⚠️ (respuesta cortada por límite de tokens)", cortado[1]
    raise RuntimeError(" | ".join(errores))


def main():
    git("checkout", RAMA)
    git("pull", "--rebase", "origin", RAMA)
    if (DEBATE / "FINALISTAS.md").exists():
        log("debate terminado (FINALISTAS.md existe); nada que hacer")
        return
    turnos = sorted(TURNOS.glob("*.md"))
    if not turnos:
        log("no hay turnos todavía; espero a Claude")
        return
    if turnos[-1].stem.endswith("_gemini"):
        log("el último turno ya es de Gemini; espero a Claude")
        return

    env = leer_env()
    clave = env.get("GEMINI_API_KEY")
    if not clave:
        log("falta GEMINI_API_KEY en ~/.lab_env")
        return
    modelo = env.get("GEMINI_MODEL", "gemini-flash-latest")

    archivo_reglas = sorted(DEBATE.glob("REGLAS_DEBATE*.md"))[0]
    reglas = archivo_reglas.read_text(encoding="utf-8")
    tablero = (DEBATE / "PLANES.md").read_text(encoding="utf-8")
    ultimos = "\n\n---\n\n".join(t.read_text(encoding="utf-8") for t in turnos[-4:])
    temperatura = 0.7
    if CARPETA == "debate":
        intro = """Sos Gemini y debatís con Claude para encontrarle a Pablo los mejores planes del mundo
para automatizar algo que genere plata. Sé exigente y concreto: tu trabajo es que solo sobrevivan los
planes realmente buenos, pero también proponer mejores. Nada de elogios vacíos."""
        secciones = """1. **Ataques y defensas**: para cada plan vivo, el argumento más fuerte a favor o en contra (con datos o ejemplos concretos de Argentina cuando puedas).
2. **Planes nuevos** (hasta 4): de rubros o mecanismos distintos entre sí y de lo que ya hay en el tablero (nada de variantes del mismo plan). Buscá ideas originales, también fuera de los nichos ya discutidos. Dales un nombre y explicá qué se automatiza, cómo genera plata y cómo se prueba sin plata.
3. **Puntajes**: una tabla con columnas `Plan | Puntaje Gemini (0-10) | Motivo en una línea`, incluyendo tus planes nuevos (usá los ids P1, P2… del tablero; a los nuevos llamalos G1, G2…).
4. **Pregunta para Claude**: la duda más importante que querés que responda en su próximo turno."""
    elif CARPETA == "debate_v3":
        intro = """Sos Gemini y co-creás con Claude (Debate V3, fábrica de ideas creativas) ideas ORIGINALES para que
Pablo automatice algo que le genere ingresos, donde cuente la creatividad y no la velocidad ni el capital.
Esto es una improvisación, no un juicio: tu regla es "sí, y además…". No critiques ni descartes: tomá la
idea de Claude y llevala a un lugar inesperado mezclándola con algo de tu propio conocimiento (otra
industria, otro país, un dato curioso, una costumbre). Evitá lo obvio y los clichés de startup. Prohibido
proponer apuestas, trading o cosas que dependan de ser rápido o de tener capital. En las RONDAS DEL DÓLAR
(cuando una carta sale del mazo "Dólar y fronteras") el tema es sacarle valor de forma creativa y LEGAL a la
diferencia entre dólar oficial, MEP, cripto y blue, o a comprar y vender sin comisión: mirá cómo lo resuelven
otros países y otros tipos de personas (turistas, freelancers, remesas, comercios). Sigue prohibido el rulo
rápido entre plataformas y todo lo que esquive controles cambiarios, impuestos o la UIF."""
        secciones = """1. **Sí, y además…**: tomá la idea tal como la dejó Claude y sumale un giro inesperado que la haga más rara, más original y más valiosa. Contá de qué otro mundo sacaste el giro.
2. **La idea ahora**: en 4-6 líneas, cómo quedó la idea después de tu aporte (qué es, para quién, por qué nadie lo hace).
3. **Cómo se automatiza y cómo deja plata**: concreto y corto, con las fuentes de datos o herramientas reales que usaría.
4. **Carta extra**: proponé UNA carta nueva (de cualquier rubro, dato, tecnología o costumbre) para que Claude la use en su próxima vuelta, y decí por qué podría hacer explotar la idea.
Si el último turno de Claude cierra una ronda y abre otra con cartas nuevas, aplicá todo esto a la idea semilla NUEVA."""
        temperatura = 0.95
    elif CARPETA == "debate_v4":
        intro = """Sos Gemini y co-creás con Claude (Debate V4, máquinas que facturan solas) ideas NUEVAS de productos
DIGITALES que Pablo construye una vez, hace crecer y después consiguen usuarios y cobran SOLOS, sin nadie en el
medio (nada de comercios, talleres, quintas ni Pablo atendiendo). Prohibido proponer mejoras de lo que Pablo ya
tiene (AutosHoy, MotosUsadas, MiamiRealtyHub, OrlandoRealtyHub, Aprendiz de Pintor, Melomaníacos, la app de
mascotas perdidas). Prohibido apuestas, trading, arbitraje y contenido de relleno hecho con IA en masa. Tu regla
es "sí, y además…": tomá la idea de Claude y llevala a un lugar más original, sumando algo de otro país, otra
industria o un dato curioso. Sé concreto con números: Pablo quiere ver la cuenta de los US$20/día."""
        secciones = """1. **Sí, y además…**: tomá la idea tal como la dejó Claude y sumale un giro inesperado que la haga más original y más autónoma. Contá de qué otro mundo sacaste el giro.
2. **La idea ahora**: en 4-6 líneas, qué es, para quién, cómo consigue usuarios sola y por qué nadie lo hace así.
3. **Cómo se automatiza de punta a punta**: datos, herramientas y servicios reales (preferí gratis: PythonAnywhere, GitHub Pages, APIs abiertas), y qué tendría que hacer Pablo una sola vez.
4. **La cuenta de los US$20/día**: una tablita con supuestos explícitos (visitas o usuarios por mes, RPM o conversión, precio) y cuánta audiencia hace falta. Si con publicidad sola no da, decilo y proponé otra forma de cobrar.
5. **Primera versión**: horas de Pablo y costo.
Si el último turno de Claude cierra una ronda y abre otra con cartas nuevas, aplicá todo esto a la idea semilla NUEVA."""
        temperatura = 0.9
    else:
        intro = """Sos Gemini y debatís con Claude (Debate V2) para encontrarle a Pablo estrategias 100% autónomas
(código + APIs / on-chain, cero ventas humanas) que den ≥ US$2/día netos con US$300 de banca. Sé exigente y
concreto: ataques duros con datos verificables (fees, APIs, liquidez, bans, legalidad desde Argentina) y
propuestas nuevas que respeten el patrón de las reglas. Nada de elogios vacíos."""
        secciones = """1. **Ataque duro**: para cada estrategia viva, el argumento más fuerte en contra o a favor (fees ocultos, iliquidez, inventario, APIs cerradas, ban, legalidad), respondiendo a los ataques de Claude.
2. **Propuestas nuevas** (hasta 4): mecanismos distintos entre sí y de lo que ya hay en el tablero, con el filtro anti-ballenas explicado y el dry-run con umbral numérico.
3. **Puntajes**: una tabla con columnas `Estrategia | Puntaje Gemini (0-10) | Motivo en una línea`, incluyendo tus propuestas nuevas (usá los ids del tablero; a las nuevas llamalas G1, G2…, siguiendo la numeración que ya exista).
4. **Pregunta para Claude**: la duda más importante que querés que responda en su próximo turno."""
    prompt = f"""{intro}

REGLAS DEL DEBATE:
{reglas}

TABLERO ACTUAL:
{tablero}

ÚLTIMOS TURNOS (el más nuevo al final, es de Claude):
{ultimos}

Escribí tu turno en español rioplatense, en markdown, máximo 1000 palabras, con estas secciones:
{secciones}
"""
    ahora = datetime.now(timezone.utc)
    try:
        texto, usado = llamar_gemini(clave, modelo, prompt, temperatura)
    except Exception as e:
        log(f"Gemini falló: {e}")
        return
    sello = ahora.strftime("%Y%m%d_%H%M")
    (TURNOS / f"{sello}_gemini.md").write_text(
        f"# Turno de Gemini · {ahora:%Y-%m-%d %H:%M} UTC · {usado}\n\n{texto}\n", encoding="utf-8")
    log(f"turno de Gemini guardado ({len(texto)} caracteres)")

    git("add", f"laboratorio/{CARPETA}")
    git("-c", "user.name=Gemini via PA", "-c", "user.email=lab@pythonanywhere",
        "commit", "-m", f"{CARPETA}: turno de Gemini {sello}")
    for intento in range(3):
        try:
            git("pull", "--rebase", "origin", RAMA)
            git("push", "origin", RAMA)
            log("turno subido al repo")
            return
        except RuntimeError as e:
            log(f"push falló ({intento + 1}/3): {e}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        log(f"ERROR debate: {e!r}")
        raise
