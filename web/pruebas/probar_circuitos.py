"""Los dibujos deben coincidir con los programas y con las guías.   python3 web/pruebas/probar_circuitos.py"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "web"))
from circuitos import CIRCUITOS, dibujar, punto  # noqa: E402

SKETCH = {"01-alarma": "01-alarma-ventana/alarma_ventana/alarma_ventana.ino"}

for nombre, c in CIRCUITOS.items():
    cables = [cable for _, lista in c["pasos"] for cable in lista]
    rieles = {r[0] for r in c["rieles"]}
    for cable in cables:
        for extremo in cable[:2]:
            if extremo in rieles:
                continue
            assert punto(c, extremo), f"{nombre}: no existe {extremo}"
            if not extremo.startswith("ard."):
                assert extremo.split(".")[0] in c["piezas"], f"{nombre}: pieza sin declarar en {extremo}"
    usadas = {e.split(".")[0] for cable in cables for e in cable[:2]}
    for pieza in c["piezas"]:
        # La protoboard son los rieles, el Arduino son los pines y el multímetro no lleva cables fijos.
        if pieza not in ("arduino", "protoboard", "multimetro"):
            assert pieza in usadas, f"{nombre}: la pieza {pieza} no se conecta en ningún paso"
    dibujar(nombre)

for nombre, ruta in SKETCH.items():
    codigo = dict(re.findall(r"const int (PIN_\w+) = (\w+);", (RAIZ / ruta).read_text(encoding="utf-8")))
    c = CIRCUITOS[nombre]
    assert set(codigo) == set(c["pines"]), f"{nombre}: el programa usa {set(codigo)}"
    cables = {(a, b) for _, lista in c["pasos"] for a, b, *_ in lista}
    for constante, terminal in c["pines"].items():
        assert (f"ard.{codigo[constante]}", terminal) in cables, f"{nombre}: {constante} no va a {terminal}"

# La tabla de la guía 1 dice lo mismo.
guia = (RAIZ / "01-alarma-ventana/guia.md").read_text(encoding="utf-8")
for fila in ("Aluminio del marco | Pin 2 ", "Botón, una pata | Pin 4 ", "Buzzer (+) | Pin 6 ",
             "| Pin 11 |", "| Pin 10 |", "| Pin 9 |"):
    assert fila in guia, f"la guía ya no dice: {fila}"
print("Circuitos correctos:", ", ".join(CIRCUITOS))
