"""Los dibujos deben coincidir con los programas y con las guías.   python3 web/pruebas/probar_circuitos.py"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "web"))
from circuitos import CIRCUITOS, dibujar, patas_chip, punto  # noqa: E402

SKETCH = {"01-alarma": "01-alarma-ventana/alarma_ventana/alarma_ventana.ino"}

for nombre, c in CIRCUITOS.items():
    cables = [cable for _, lista in c["pasos"] for cable in lista]
    pares = {frozenset(cable[:2]) for cable in cables}
    rieles = {r[0] for r in c.get("rieles", []) + c.get("rieles_h", [])}
    for cable in cables:
        for extremo in cable[:2]:
            if extremo in rieles:
                continue
            assert punto(c, extremo), f"{nombre}: no existe {extremo}"
            if not extremo.startswith("ard."):
                assert extremo.split(".")[0] in c["piezas"], f"{nombre}: pieza sin declarar en {extremo}"
    extremos = {e for cable in cables for e in cable[:2]}
    usadas = {e.split(".")[0] for e in extremos}
    for pieza in c["piezas"]:
        # La protoboard son los rieles, el Arduino son los pines y el multímetro no lleva cables fijos.
        if pieza not in ("arduino", "protoboard", "multimetro"):
            assert pieza in usadas, f"{nombre}: la pieza {pieza} no se conecta en ningún paso"
    if "fuente" in c:
        assert "ard" not in usadas and "arduino" not in c["piezas"], f"{nombre}: es sin Arduino"
        assert {frozenset(("fuente.mas", "vcc")), frozenset(("fuente.menos", "gnd"))} <= pares, f"{nombre}: falta la fuente"
        assert len(c["pasos"]) <= 6, f"{nombre}: más de 6 pasos"
    for clave, p in c["piezas"].items():
        if p["tipo"] == "led":
            vecinos = {e.split(".")[0] for par in pares for e in par if any(x.startswith(clave + ".") for x in par)}
            assert any(c["piezas"].get(v, {}).get("tipo") == "resistencia" for v in vecinos), f"{nombre}: {clave} sin resistencia"
        if p["tipo"] == "chip":
            for riel in ("vcc", "gnd"):
                assert frozenset((f"{clave}.{p[riel]}", riel)) in pares, f"{nombre}: {clave} sin {riel}"
    # Nada une directamente el riel + con el riel −.
    assert frozenset(("vcc", "gnd")) not in pares, f"{nombre}: cortocircuito"
    dibujar(nombre)

# Compuertas: ninguna entrada al aire (hojas de datos de TI: entradas 1, 2, 4, 5, 9, 10, 12 y 13).
extremos = {e for _, lista in CIRCUITOS["t4-compuertas"]["pasos"] for cable in lista for e in cable[:2]}
for chip in ("u1", "u2"):
    for pata in (1, 2, 4, 5, 9, 10, 12, 13):
        assert f"{chip}.{pata}" in extremos, f"t4-compuertas: {chip}.{pata} al aire"

# Las patas de un chip se cuentan dando la vuelta: la 1 y la última quedan frente a frente.
assert patas_chip(8)["1"][1] == patas_chip(8)["8"][1] and patas_chip(14)["7"][1] == patas_chip(14)["8"][1]
# LM358 según la hoja de datos de TI: 1 salida, 2 entrada −, 3 entrada +, 4 GND, 8 V+.
lm = {frozenset(cable[:2]) for _, lista in CIRCUITOS["t3-incendio"]["pasos"] for cable in lista}
for par in (("u1.8", "vcc"), ("u1.4", "gnd"), ("r1.a", "u1.3"), ("pot.2", "u1.2"), ("u1.1", "r2.a"), ("u1.1", "rf.a"), ("rf.b", "u1.3")):
    assert frozenset(par) in lm, f"t3-incendio: falta {par}"

for nombre, ruta in SKETCH.items():
    codigo = dict(re.findall(r"const int (PIN_\w+) = (\w+);", (RAIZ / ruta).read_text(encoding="utf-8")))
    c = CIRCUITOS[nombre]
    assert set(codigo) == set(c["pines"]), f"{nombre}: el programa usa {set(codigo)}"
    cables = {(a, b) for _, lista in c["pasos"] for a, b, *_ in lista}
    for constante, terminal in c["pines"].items():
        assert (f"ard.{codigo[constante]}", terminal) in cables, f"{nombre}: {constante} no va a {terminal}"

# La tabla de la guía 1 dice lo mismo.
guia = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", (RAIZ / "01-alarma-ventana/guia.md").read_text(encoding="utf-8"))  # sin los enlaces
for fila in ("Aluminio del marco | Pin 2 ", "Botón, una pata | Pin 4 ", "Botón, pata en diagonal | GND ", "Buzzer (+) | Pin 6 ",
             "| Pin 11 |", "| Pin 10 |", "| Pin 9 |"):
    assert fila in guia, f"la guía ya no dice: {fila}"

# La escalera de la página y la de los cálculos piden lo mismo.
pagina = (RAIZ / "web/construir.py").read_text(encoding="utf-8").split("REQUISITOS = [")[1].split("]\n")[0]
cuentas = (RAIZ / "web/estatico/circuitos-calculo.js").read_text(encoding="utf-8").split("REQUISITOS = {")[1].split("\n};")[0]
assert re.findall(r'\("(\w+)",', pagina) == re.findall(r"^  (\w+): \[", cuentas, re.M), "REQUISITOS distintos en construir.py y circuitos-calculo.js"
print("Circuitos correctos:", ", ".join(CIRCUITOS))
