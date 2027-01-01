"""Los dibujos deben coincidir con los programas y con las guías.   python3 web/pruebas/probar_circuitos.py"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "web"))
from circuitos import CIRCUITOS, dibujar, patas_chip, punto  # noqa: E402

SKETCH = {"01-alarma": ["01-alarma-ventana/alarma_ventana/alarma_ventana.ino"], "02-robot": ["comun/robot_base/robot_base.ino"],
          "04-varita": ["04-varita-magica/varita/varita.ino", "04-varita-magica/captura/captura.ino"]}
BASE = {"04-varita": "02-robot"}  # se arma encima de otro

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

# NE555 según la hoja de datos de TI: 1 GND, 2 TRIG, 3 OUT, 4 RESET, 6 THRES, 7 DISCH, 8 VCC.
ne = {frozenset(cable[:2]) for _, lista in CIRCUITOS["l9-555"]["pasos"] for cable in lista}
for par in (("u1.8", "vcc"), ("u1.4", "vcc"), ("u1.1", "gnd"), ("r1.b", "u1.7"), ("r2.b", "u1.6"), ("r2.b", "u1.2"), ("u1.2", "c.a"), ("u1.3", "r3.a"), ("u1.5", "c2.a")):
    assert frozenset(par) in ne, f"l9-555: falta {par}"
# El diodo de protección va en paralelo con la bobina.
rl = {frozenset(cable[:2]) for _, lista in CIRCUITOS["l7-rele"]["pasos"] for cable in lista}
assert {frozenset(("d.a", "rele.b1")), frozenset(("d.b", "rele.b2")), frozenset(("rele.b1", "vcc"))} <= rl, "l7-rele: diodo o bobina mal puestos"

# Ningún dibujo une los rieles entre sí, ni pone un LED sin resistencia en el camino.
for nombre, c in CIRCUITOS.items():
    grupo = {}

    def raiz(e):
        while grupo.setdefault(e, e) != e:
            e = grupo[e]
        return e

    for _, lista in c["pasos"]:
        for a, b, *_ in lista:
            grupo[raiz(a)] = raiz(b)
    assert raiz("vcc") != raiz("gnd"), f"{nombre}: corto entre los rieles"
    for clave, p in c["piezas"].items():
        if p["tipo"] == "led":
            assert not (raiz(f"{clave}.mas") == raiz("vcc") and raiz(f"{clave}.menos") == raiz("gnd")), f"{nombre}: {clave} sin resistencia"

# Semáforo sin Arduino: se simulan el 74HC74 y el 74HC08 siguiendo los cables dibujados.
def simular(nombre, pulsos):
    c = CIRCUITOS[nombre]
    grupo = {}

    def red(e):
        while grupo.setdefault(e, e) != e:
            e = grupo[e]
        return e

    for _, lista in c["pasos"]:
        for a, b, *_ in lista:
            grupo[red(a)] = red(b)
    for pata in ("1", "4", "10", "13", "14"):
        assert red(f"u1.{pata}") == red("vcc"), f"{nombre}: la pata {pata} del 74HC74 no va a 5 V"
    assert red("u1.7") == red("gnd") and red("u1.3") == red("reloj.sal"), f"{nombre}: GND o reloj mal puestos"
    q = [0, 0]

    def valores(reloj):
        v = {red("vcc"): 1, red("gnd"): 0, red("reloj.sal"): reloj}
        for i, (directa, negada) in enumerate((("u1.5", "u1.6"), ("u1.9", "u1.8"))):
            v[red(directa)], v[red(negada)] = q[i], 1 - q[i]
        if "u2" in c["piezas"]:
            for x, y, s in (("1", "2", "3"), ("4", "5", "6")):
                v[red(f"u2.{s}")] = v[red(f"u2.{x}")] & v[red(f"u2.{y}")]
        return v

    antes, estados = valores(0), []
    for _ in range(pulsos):
        v = valores(0)
        estados.append({led: v[red(f"{r}.a")] for led, r in (("verde", "rv"), ("amarillo", "ra"), ("rojo", "rr"))} if "u2" in c["piezas"]
                       else {"a": v[red("r1.a")], "b": v[red("r2.a")]})
        for reloj in (1, 0):
            cambio = True
            while cambio:
                v, cambio = valores(reloj), False
                for i, (clk, d) in enumerate((("u1.3", "u1.2"), ("u1.11", "u1.12"))):
                    if antes[red(clk)] == 0 and v[red(clk)] == 1:
                        q[i], cambio = antes[red(d)], True
                antes = v
    return estados


assert [(e["b"], e["a"]) for e in simular("t6-contador", 5)] == [(0, 0), (0, 1), (1, 0), (1, 1), (0, 0)], "t6-contador no cuenta"
luces = [[k for k, x in e.items() if x] for e in simular("t6-semaforo", 8)]
assert luces == [["verde"], ["verde"], ["amarillo"], ["rojo"]] * 2, f"t6-semaforo: {luces}"
for pata in ("9", "10", "12", "13"):
    assert any({f"u2.{pata}", "gnd"} == set(c[:2]) for _, l in CIRCUITOS["t6-semaforo"]["pasos"] for c in l), f"entrada {pata} al aire"

# Cada rótulo de la ESP32-CAM queda a la altura del cable que le toca.
dibujo = dibujar("05-esp32cam")
for rotulo, terminal in (("U0T", "cam.u0t"), ("GND", "cam.gnd")):
    altura = int(re.search(rf'y="(\d+)" class="c-pin">{rotulo}<', dibujo)[1]) - 4
    assert altura == CIRCUITOS["05-esp32cam"]["terminales"][terminal][1], f"05-esp32cam: el rótulo {rotulo} no está junto a su cable"

# Los cables van en ángulo recto: una diagonal hacia una pata de chip delata una altura equivocada.
for nombre in ("t4-compuertas", "l9-555", "t6-contador", "t6-semaforo", "p-flipflop", "p-lm358", "p-compuertas"):
    for trazo in re.findall(r'<path d="M([0-9. L-]+)" class="c-halo"', dibujar(nombre)):
        puntos = [tuple(map(float, q.split())) for q in trazo.split("L")]
        assert all(a[0] == b[0] or a[1] == b[1] for a, b in zip(puntos, puntos[1:])), f"{nombre}: cable en diagonal {trazo}"

# Las patas de un chip se cuentan dando la vuelta: la 1 y la última quedan frente a frente.
assert patas_chip(8)["1"][1] == patas_chip(8)["8"][1] and patas_chip(14)["7"][1] == patas_chip(14)["8"][1]
# LM358 según la hoja de datos de TI: 1 salida, 2 entrada −, 3 entrada +, 4 GND, 8 V+.
lm = {frozenset(cable[:2]) for _, lista in CIRCUITOS["t3-incendio"]["pasos"] for cable in lista}
for par in (("u1.8", "vcc"), ("u1.4", "gnd"), ("r1.a", "u1.3"), ("pot.2", "u1.2"), ("u1.1", "r2.a"), ("u1.1", "rf.a"), ("rf.b", "u1.3")):
    assert frozenset(par) in lm, f"t3-incendio: falta {par}"

for nombre, rutas in SKETCH.items():
    circuitos = [CIRCUITOS[nombre]] + ([CIRCUITOS[BASE[nombre]]] if nombre in BASE else [])
    pines = {k: v for c in circuitos for k, v in c["pines"].items()}
    cables = {(a, b) for c in circuitos for _, lista in c["pasos"] for a, b, *_ in lista}
    for ruta in rutas:
        codigo = dict(re.findall(r"const int (PIN_\w+) = (\w+);", (RAIZ / ruta).read_text(encoding="utf-8")))
        for constante, pin in codigo.items():
            if constante == "PIN_LUZ":  # captura.ino usa el verde del RGB como luz de grabación
                constante = "PIN_VERDE"
            assert constante in pines, f"{nombre}: el programa usa {constante} y no se dibuja"
            assert (f"ard.{pin}", pines[constante]) in cables, f"{nombre}: {constante} no va a {pines[constante]}"
    if len(rutas) == 1:
        assert set(codigo) == set(pines), f"{nombre}: el programa usa {set(codigo)}"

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
