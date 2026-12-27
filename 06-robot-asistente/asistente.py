"""PROYECTO 6 - Háblale al robot por escrito.

    uv run python 06-robot-asistente/asistente.py --reglas --simulado   (sin IA)
    uv run python 06-robot-asistente/asistente.py --simulado            (con un LLM local)

El LLM solo PROPONE acciones. validar() decide cuáles están permitidas.
"""

import argparse
import json
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comun"))
import robot as modulo_robot
from robot import ANGULO_MAX, ANGULO_MIN, COLORES

MAX_ACCIONES = 6
GESTOS = ("saludar", "decir_si", "bailar")
SONIDOS = ("feliz", "triste", "alerta")

ESQUEMA = {
    "type": "object",
    "properties": {
        "respuesta": {"type": "string"},
        "acciones": {
            "type": "array",
            "maxItems": MAX_ACCIONES,
            "items": {"anyOf": [
                {"type": "object", "additionalProperties": False, "required": ["tipo", "valor"],
                 "properties": {"tipo": {"const": tipo}, "valor": valor}}
                for tipo, valor in (
                    ("color", {"enum": list(COLORES)}),
                    ("girar", {"type": "integer", "minimum": ANGULO_MIN, "maximum": ANGULO_MAX}),
                    ("gesto", {"enum": list(GESTOS)}),
                    ("sonido", {"enum": list(SONIDOS)}),
                )
            ]},
        },
    },
    "required": ["respuesta", "acciones"],
    "additionalProperties": False,
}

INSTRUCCIONES = f"""Eres un robot de cartón amable que conversa con niños en español.
Responde solo con JSON: {{"respuesta": "frase corta", "acciones": [{{"tipo": ..., "valor": ...}}]}}
Acciones posibles:
- color: {", ".join(COLORES)}
- girar: número de {ANGULO_MIN} a {ANGULO_MAX} (90 es al frente)
- gesto: {", ".join(GESTOS)}
- sonido: {", ".join(SONIDOS)}
Si te piden algo que no está en la lista, usa "acciones": [] y di que no puedes hacerlo.
Ejemplo: "ponte azul y saluda" ->
{{"respuesta": "¡Hola!", "acciones": [{{"tipo": "color", "valor": "AZUL"}}, {{"tipo": "gesto", "valor": "saludar"}}]}}"""


def validar(accion):
    """True solo si la acción está exactamente en la lista permitida."""
    if not isinstance(accion, dict) or set(accion) != {"tipo", "valor"}:
        return False
    tipo, valor = accion["tipo"], accion["valor"]
    if tipo == "girar":
        # type() y no isinstance(): en Python, True también cuenta como entero.
        return type(valor) is int and ANGULO_MIN <= valor <= ANGULO_MAX
    listas = {"color": COLORES, "gesto": GESTOS, "sonido": SONIDOS}
    return isinstance(tipo, str) and tipo in listas and isinstance(valor, str) and valor in listas[tipo]


def interpretar(texto):
    """Texto del LLM -> (respuesta, acciones permitidas, acciones rechazadas)."""
    try:
        datos = json.loads(texto)
    except (json.JSONDecodeError, TypeError):
        return "No entendí. ¿Me lo dices de otra forma?", [], []
    if not isinstance(datos, dict) or not isinstance(datos.get("acciones"), list):
        return "No entendí. ¿Me lo dices de otra forma?", [], []
    buenas = [a for a in datos["acciones"] if validar(a)][:MAX_ACCIONES]
    malas = [a for a in datos["acciones"] if a not in buenas]
    return str(datos.get("respuesta", ""))[:300], buenas, malas


def sin_tildes(texto):
    normal = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in normal if unicodedata.category(c) != "Mn")


def con_reglas(frase):
    """La versión sin IA: busca palabras conocidas. Compárenla con el LLM."""
    palabras = re.findall(r"[a-z]+|\d+", sin_tildes(frase))
    acciones = []
    significados = {
        "saluda": ("gesto", "saludar"), "hola": ("gesto", "saludar"),
        "baila": ("gesto", "bailar"), "asiente": ("gesto", "decir_si"),
        "izquierda": ("girar", 40), "derecha": ("girar", 140), "frente": ("girar", 90),
        "feliz": ("sonido", "feliz"), "triste": ("sonido", "triste"),
        "alerta": ("sonido", "alerta"), "apagate": ("color", "APAGADO"),
    }
    significados.update({c.lower(): ("color", c) for c in COLORES})
    for palabra in palabras:
        if palabra in significados:
            tipo, valor = significados[palabra]
            acciones.append({"tipo": tipo, "valor": valor})
        elif palabra.isdigit():
            acciones.append({"tipo": "girar", "valor": int(palabra)})
    respuesta = "¡Listo!" if acciones else "No conozco esas palabras."
    return json.dumps({"respuesta": respuesta, "acciones": acciones})


def con_llm(frase, url, modelo):
    pedido = {
        "model": modelo,
        "temperature": 0.2,
        "max_tokens": 300,
        "messages": [{"role": "system", "content": INSTRUCCIONES},
                     {"role": "user", "content": frase}],
        "response_format": {"type": "json_schema", "json_schema": {
            "name": "robot", "strict": True, "schema": ESQUEMA}},
    }
    peticion = urllib.request.Request(
        url.rstrip("/") + "/chat/completions", json.dumps(pedido).encode(),
        {"Content-Type": "application/json"})
    with urllib.request.urlopen(peticion, timeout=120) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def hacer(robot, accion, pausa):
    tipo, valor = accion["tipo"], accion["valor"]
    if tipo == "color":
        robot.color(valor)
    elif tipo == "girar":
        robot.servo(valor)
        pausa(0.8)
    elif tipo == "gesto":
        for angulo in {"saludar": (60, 120, 60, 120, 90), "decir_si": (75, 105, 90),
                       "bailar": (40, 140, 60, 120, 40, 140, 90)}[valor]:
            robot.servo(angulo)
            pausa(0.5)
    elif tipo == "sonido":
        for frecuencia, ms in {"feliz": ((523, 120), (659, 120), (784, 200)),
                               "triste": ((392, 250), (330, 250), (262, 400)),
                               "alerta": ((1200, 150), (800, 150), (1200, 150))}[valor]:
            robot.nota(frecuencia, ms)


def main():
    import time

    parser = argparse.ArgumentParser()
    modulo_robot.agregar_opciones(parser)
    parser.add_argument("--reglas", action="store_true", help="sin LLM")
    parser.add_argument("--url", default="http://127.0.0.1:8080/v1", help="servidor del LLM")
    parser.add_argument("--modelo", default="local")
    op = parser.parse_args()
    pausa = (lambda s: None) if op.simulado else time.sleep

    with modulo_robot.Robot(op.puerto, op.simulado) as robot:
        print("Escribe una orden (o 'salir')")
        while True:
            try:
                frase = input("\nTú: ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if frase.lower() == "salir":
                break
            if not frase:
                continue
            try:
                texto = con_reglas(frase) if op.reglas else con_llm(frase, op.url, op.modelo)
            except (urllib.error.URLError, OSError, KeyError, ValueError) as error:
                print(f"El LLM no respondió ({error}). ¿Está encendido? También puedes usar --reglas.")
                continue
            respuesta, buenas, malas = interpretar(texto)
            print("Robot:", respuesta)
            for accion in malas:
                print("  [rechazada]", accion)
            for accion in buenas:
                hacer(robot, accion, pausa)


if __name__ == "__main__":
    main()
