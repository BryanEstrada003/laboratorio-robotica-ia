"""Los circuitos como datos. De aquí salen el dibujo, la lista de piezas y el paso a paso.

Cada pieza: tipo, nombre, x, y y si está en el kit. Cada terminal se nombra "pieza.pata".
Cada paso: un texto y los cables que se ponen, como (desde, hasta, color) o (desde, hasta, color, x del giro).
"""

import html

from dibujos import T, icono, resistencia_en, valor

# Patas del Arduino dibujado: alto de cada una.
DIGITALES = {"GND": 60, "13": 82, "12": 104, "11": 126, "10": 148, "9": 170, "8": 192,
             "7": 220, "6": 242, "5": 264, "4": 286, "3": 308, "2": 330}
IZQUIERDAS = {"5V": 150, "GND2": 176, "A0": 240, "A1": 262}

COLORES = {"negro": "var(--tinta)", "rojo": "#e0392e", "verde": "#1f9e52", "azul": "#2f7ae0",
           "amarillo": "#d99a00", "morado": "#8a45b5", "celeste": "#0f9aa8"}


def _r(nombre, ohmios, x, y):
    return {"tipo": "resistencia", "nombre": nombre, "ohmios": ohmios, "x": x, "y": y, "kit": True}


CIRCUITOS = {
    "01-alarma": {
        "titulo": "Armado de la alarma de ventana",
        "ancho": 780, "alto": 380,
        "rieles": [("gnd", 720, 40, 350, "negro", "riel −")],
        "piezas": {
            "arduino": {"tipo": "arduino", "nombre": "Arduino UNO y cable USB", "kit": True},
            "protoboard": {"tipo": "protoboard", "nombre": "Protoboard", "kit": True},
            "r_rojo": {**_r("Resistencia de 330 Ω", 330, 350, 126), "rotulo": "3 × 330 Ω"},
            "r_verde": {**_r("Resistencia de 330 Ω", 330, 350, 148), "rotulo": ""},
            "r_azul": {**_r("Resistencia de 330 Ω", 330, 350, 170), "rotulo": ""},
            "rgb": {"tipo": "rgb", "nombre": "LED RGB de cátodo común", "x": 540, "y": 148, "kit": True},
            "buzzer": {"tipo": "buzzer", "nombre": "Buzzer", "x": 560, "y": 242, "kit": True},
            "boton": {"tipo": "boton", "nombre": "Botón", "x": 560, "y": 286, "kit": True},
            "aluminio": {"tipo": "aluminio", "nombre": "Papel aluminio (dos tiras)", "x": 560, "y": 340, "kit": False},
        },
        "terminales": {
            "r_rojo.a": (350, 126), "r_rojo.b": (406, 126), "r_verde.a": (350, 148), "r_verde.b": (406, 148),
            "r_azul.a": (350, 170), "r_azul.b": (406, 170),
            "rgb.r": (520, 126), "rgb.g": (520, 148), "rgb.b": (520, 170), "rgb.catodo": (600, 148),
            "buzzer.mas": (536, 242), "buzzer.menos": (584, 242),
            "boton.a": (536, 286), "boton.b": (584, 286),
            "aluminio.marco": (536, 340), "aluminio.hoja": (600, 340),
        },
        "pines": {"PIN_ROJO": "r_rojo.a", "PIN_VERDE": "r_verde.a", "PIN_AZUL": "r_azul.a",
                  "PIN_BUZZER": "buzzer.mas", "PIN_BOTON": "boton.a", "PIN_VENTANA": "aluminio.marco"},
        "pasos": [
            ("Con el USB desconectado, lleven un cable de **GND** del Arduino al **riel −** (la línea azul) de la protoboard.",
             [("ard.GND", "gnd", "negro", 270)]),
            ("Pongan el LED RGB. Su **pata más larga** (cátodo) va al riel −.", [("rgb.catodo", "gnd", "negro")]),
            ("Color rojo: del pin **11** a una resistencia de 330 Ω, y de la resistencia a la pata roja del RGB.",
             [("ard.11", "r_rojo.a", "rojo"), ("r_rojo.b", "rgb.r", "rojo")]),
            ("Color verde: pin **10**, resistencia de 330 Ω y pata verde.",
             [("ard.10", "r_verde.a", "verde"), ("r_verde.b", "rgb.g", "verde")]),
            ("Color azul: pin **9**, resistencia de 330 Ω y pata azul.",
             [("ard.9", "r_azul.a", "azul"), ("r_azul.b", "rgb.b", "azul")]),
            ("Buzzer: la pata **+** al pin **6** y la otra al riel −.",
             [("ard.6", "buzzer.mas", "amarillo"), ("buzzer.menos", "gnd", "negro")]),
            ("Botón: una pata al pin **4** y la pata **del otro lado** al riel −.",
             [("ard.4", "boton.a", "morado"), ("boton.b", "gnd", "negro")]),
            ("Ventana: la tira del **marco** al pin **2** y la de la **hoja** al riel −. Deben tocarse al cerrar.",
             [("ard.2", "aluminio.marco", "celeste"), ("aluminio.hoja", "gnd", "negro")]),
            ("Otra persona revisa cable por cable. Recién entonces conecten el USB y suban el programa.", []),
        ],
    },
    "01-ohm-paralelo": {
        "titulo": "Tres resistencias en paralelo",
        "ancho": 780, "alto": 330,
        "rieles": [("vcc", 380, 40, 300, "rojo", "riel +"), ("gnd", 660, 40, 300, "negro", "riel −")],
        "piezas": {
            "arduino": {"tipo": "arduino", "nombre": "Arduino UNO (solo como fuente de 5 V)", "kit": True},
            "protoboard": {"tipo": "protoboard", "nombre": "Protoboard", "kit": True},
            "r1": _r("Resistencia de 1 kΩ", 1000, 492, 90),
            "r2": _r("Resistencia de 4.7 kΩ", 4700, 492, 170),
            "r3": _r("Resistencia de 39 kΩ", 39000, 492, 250),
            "multimetro": {"tipo": "multimetro", "nombre": "Multímetro", "x": None, "y": None, "kit": False},
        },
        "terminales": {"r1.a": (492, 90), "r1.b": (548, 90), "r2.a": (492, 170), "r2.b": (548, 170),
                       "r3.a": (492, 250), "r3.b": (548, 250)},
        "pines": {},
        "pasos": [
            ("Con el USB desconectado: **5V** al riel + (línea roja) y **GND** al riel − (línea azul).",
             [("ard.5V", "vcc", "rojo", 16), ("ard.GND", "gnd", "negro", 270)]),
            ("Resistencia de **1 kΩ** (café, negro, rojo) entre el riel + y el riel −.",
             [("vcc", "r1.a", "amarillo"), ("r1.b", "gnd", "amarillo")]),
            ("Resistencia de **4.7 kΩ** (amarillo, violeta, rojo) entre los mismos rieles.",
             [("vcc", "r2.a", "verde"), ("r2.b", "gnd", "verde")]),
            ("Resistencia de **39 kΩ** (naranja, blanco, naranja) entre los mismos rieles.",
             [("vcc", "r3.a", "morado"), ("r3.b", "gnd", "morado")]),
            ("Revisen que ningún cable una directamente el riel + con el riel − y conecten el USB. Midan el **voltaje** sobre cada resistencia con el multímetro en DC V.", []),
        ],
    },
    "01-ohm-serie": {
        "titulo": "Tres resistencias en serie",
        "ancho": 780, "alto": 330,
        "rieles": [("vcc", 320, 40, 300, "rojo", "riel +"), ("gnd", 720, 40, 300, "negro", "riel −")],
        "piezas": {
            "arduino": {"tipo": "arduino", "nombre": "Arduino UNO (fuente y medidor)", "kit": True},
            "protoboard": {"tipo": "protoboard", "nombre": "Protoboard", "kit": True},
            "r1": _r("Resistencia de 1 kΩ", 1000, 360, 110),
            "r2": _r("Resistencia de 4.7 kΩ", 4700, 480, 110),
            "r3": _r("Resistencia de 39 kΩ", 39000, 600, 110),
            "multimetro": {"tipo": "multimetro", "nombre": "Multímetro", "x": None, "y": None, "kit": False},
        },
        "terminales": {"r1.a": (360, 110), "r1.b": (416, 110), "r2.a": (480, 110), "r2.b": (536, 110),
                       "r3.a": (600, 110), "r3.b": (656, 110)},
        "pines": {},
        "pasos": [
            ("Con el USB desconectado: **5V** al riel + y **GND** al riel −.",
             [("ard.5V", "vcc", "rojo", 16), ("ard.GND", "gnd", "negro", 270)]),
            ("Del riel + a la resistencia de **1 kΩ**.", [("vcc", "r1.a", "amarillo")]),
            ("La otra pata de 1 kΩ va con la de **4.7 kΩ**: misma fila de la protoboard.", [("r1.b", "r2.a", "verde")]),
            ("La otra pata de 4.7 kΩ va con la de **39 kΩ**.", [("r2.b", "r3.a", "morado")]),
            ("La otra pata de 39 kΩ al riel −. Conecten el USB y midan el voltaje sobre cada resistencia.",
             [("r3.b", "gnd", "negro")]),
            ("**Sin multímetro:** un cable de **A0** a la unión entre 4.7 kΩ y 39 kΩ. El Arduino mide ese punto.",
             [("ard.A0", "r3.a", "celeste", 30)]),
        ],
    },
}


def punto(circuito, nombre):
    if nombre.startswith("ard."):
        pin = nombre[4:]
        return (240, DIGITALES[pin]) if pin in DIGITALES else (60, IZQUIERDAS[pin])
    return circuito["terminales"].get(nombre)


def _arduino(circuito, usadas):
    partes = ['<g class="c-arduino"><rect x="60" y="30" width="180" height="320" rx="10" fill="#1d7a99" ' + T + '/>',
              '<rect x="115" y="14" width="70" height="44" rx="3" fill="#c4ccd0" ' + T + '/>',
              '<rect x="120" y="190" width="42" height="130" fill="#1a1a1a"/>',
              '<text x="150" y="120" class="c-placa" text-anchor="middle">ARDUINO</text>',
              '<text x="150" y="140" class="c-placa" text-anchor="middle">UNO</text>']
    for pin, y in DIGITALES.items():
        partes.append(f'<circle cx="240" cy="{y}" r="5" fill="#1a1a1a"/>'
                      f'<text x="228" y="{y + 4}" class="c-pin" text-anchor="end">{pin}</text>')
    for pin, y in IZQUIERDAS.items():
        if f"ard.{pin}" in usadas:
            partes.append(f'<circle cx="60" cy="{y}" r="5" fill="#1a1a1a"/>'
                          f'<text x="72" y="{y + 4}" class="c-pin">{pin}</text>')
    return "".join(partes) + "</g>"


def _pieza(p):
    x, y, tipo = p["x"], p["y"], p["tipo"]
    if x is None:
        return ""
    if tipo == "resistencia":
        return (resistencia_en(x, y, p["ohmios"])
                + f'<text x="{x + 28}" y="{y - 11}" class="c-nota" text-anchor="middle">{p.get("rotulo", valor(p["ohmios"]))}</text>')
    if tipo == "rgb":
        return (f'<path d="M520 126h24M520 148h24M520 170h24M576 148h24" stroke="#8a979e" stroke-width="3"/>'
                f'<circle cx="560" cy="148" r="32" fill="#eef3f5" {T}/>'
                '<circle cx="550" cy="138" r="7" fill="#ff4b3e"/><circle cx="572" cy="146" r="7" fill="#2fd36b"/>'
                '<circle cx="554" cy="162" r="7" fill="#3b8bff"/>'
                '<text x="560" y="105" class="c-nota" text-anchor="middle">LED RGB</text>')
    if tipo == "buzzer":
        return (f'<path d="M536 242h12M572 242h12" stroke="#8a979e" stroke-width="3"/>'
                f'<circle cx="560" cy="242" r="17" fill="#232a30" {T}/><text x="530" y="230" class="c-nota">+</text>'
                '<text x="640" y="232" class="c-nota">buzzer</text>')
    if tipo == "boton":
        return (f'<path d="M536 286h10M574 286h10" stroke="#8a979e" stroke-width="3"/>'
                f'<rect x="545" y="272" width="30" height="28" rx="4" fill="#c4ccd0" {T}/>'
                '<circle cx="560" cy="286" r="8" fill="#232a30"/><text x="640" y="276" class="c-nota">botón</text>')
    if tipo == "aluminio":
        return (f'<rect x="536" y="326" width="28" height="28" fill="#c4ccd0" {T}/>'
                f'<rect x="572" y="326" width="28" height="28" fill="#dde3e6" {T}/>'
                '<text x="550" y="370" class="c-nota" text-anchor="middle">marco</text>'
                '<text x="592" y="370" class="c-nota" text-anchor="middle">hoja</text>')
    return ""


def _cable(circuito, rieles, cable, paso):
    desde, hasta, color = cable[:3]
    giro = cable[3] if len(cable) > 3 else None
    a, b = punto(circuito, desde), punto(circuito, hasta)
    if a is None:  # sale de un riel
        a = (rieles[desde], b[1])
    if b is None:  # llega a un riel; si sale por la izquierda del Arduino, sube primero
        b = (rieles[hasta], a[1])
    if desde == "ard.5V":
        d = f"M{a[0]} {a[1]}H{giro}V11H{rieles[hasta]}V40"
    elif desde == "ard.A0":
        d = f"M{a[0]} {a[1]}H{giro}V372H{(circuito['terminales'][hasta][0]) - 14}V{b[1]}H{b[0]}"
    elif giro:
        d = f"M{a[0]} {a[1]}H{giro}V14H{b[0]}V40"
    elif a[1] == b[1]:
        d = f"M{a[0]} {a[1]}H{b[0]}"
    else:
        medio = (a[0] + b[0]) / 2
        d = f"M{a[0]} {a[1]}H{medio}V{b[1]}H{b[0]}"
    # El número del paso va en el tramo horizontal que llega a una pieza.
    if giro and desde != "ard.A0":
        nx, ny = (giro + rieles[hasta]) / 2, 11 if desde == "ard.5V" else 14
    elif desde == "ard.A0":
        nx, ny = 200, 372
    else:
        nx, ny = (a[0] + b[0]) / 2, b[1] if a[1] != b[1] else a[1]
        if a[1] != b[1]:
            nx = (nx + b[0]) / 2
    return (f'<g class="cable" data-paso="{paso}"><path d="{d}" fill="none" stroke="{COLORES[color]}" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="{a[0]}" cy="{a[1]}" r="4" fill="{COLORES[color]}"/>'
            f'<circle cx="{nx}" cy="{ny}" r="9" class="c-marca" stroke="{COLORES[color]}"/>'
            f'<text x="{nx}" y="{ny + 4}" class="c-num" text-anchor="middle">{paso}</text></g>')


def dibujar(nombre):
    c = CIRCUITOS[nombre]
    rieles = {r[0]: r[1] for r in c["rieles"]}
    usadas = {x for _, cables in c["pasos"] for cable in cables for x in cable[:2]}
    partes = [_arduino(c, usadas)]
    for _, x, y0, y1, color, rotulo in c["rieles"]:
        partes.append(f'<path d="M{x} {y0}V{y1}" stroke="{COLORES["rojo" if color == "rojo" else "azul"]}" stroke-width="10" stroke-linecap="round" opacity=".55"/>'
                      f'<text x="{x + 12}" y="{y0 + 4}" class="c-nota">{rotulo}</text>')
    partes += [_pieza(p) for p in c["piezas"].values() if "x" in p]
    partes += [_cable(c, rieles, cable, i) for i, (_, cables) in enumerate(c["pasos"], 1) for cable in cables]
    alto = max(c["alto"], 384)
    return (f'<svg class="circuito-dibujo" viewBox="0 0 {c["ancho"]} {alto}" role="img">'
            f'<title>{html.escape(c["titulo"])}. Los números de los cables son los pasos.</title>{"".join(partes)}</svg>')


def lista_de_piezas(nombre):
    """Las piezas del circuito, juntando las que se repiten."""
    grupos = {}
    for p in CIRCUITOS[nombre]["piezas"].values():
        g = grupos.setdefault(p["nombre"], [p, 0])
        g[1] += 1
    extra = [{"tipo": "jumpers", "nombre": "Cables jumper", "kit": True}]
    tarjetas = []
    for p, cantidad in list(grupos.values()) + [[e, None] for e in extra]:
        cuantas = f"{cantidad} × " if cantidad and cantidad > 1 else ""
        estado = ('<small class="en-kit">en el kit</small>' if p["kit"]
                  else '<small class="falta">no viene en el kit</small>')
        tarjetas.append(f'<li>{icono(p["tipo"], ohmios=p.get("ohmios"))}<strong>{cuantas}{html.escape(p["nombre"])}</strong>{estado}</li>')
    return f'<ul class="piezas">{"".join(tarjetas)}</ul>'


def paso_a_paso(nombre, texto_a_html):
    pasos = "".join(f'<li data-paso="{i}">{texto_a_html(texto)}</li>'
                    for i, (texto, _) in enumerate(CIRCUITOS[nombre]["pasos"], 1))
    return (f'<div class="armado" data-armado><figure class="lienzo" tabindex="0" aria-label="Dibujo del armado">{dibujar(nombre)}</figure>'
            f'<ol class="armado-pasos">{pasos}</ol></div>')
