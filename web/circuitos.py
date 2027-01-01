"""Los circuitos como datos. De aquí salen el dibujo, la lista de piezas y el paso a paso.

Cada pieza: tipo, nombre, x, y y si está en el kit. Cada terminal se nombra "pieza.pata".
Cada paso: un texto y los cables que se ponen, como (desde, hasta, color) o (desde, hasta, color, x del giro).

Los circuitos sin Arduino llevan "fuente": "5v". Usan rieles horizontales, sus terminales salen de PATAS y cada
cable puede llevar una lista de esquinas [(x, y), ...] y el lugar de su número: (desde, hasta, color, esquinas, (x, y)).
"""

import html

from componentes import enlace, mini
from dibujos import T, icono, resistencia_en, valor

# Patas del Arduino dibujado: alto de cada una.
DIGITALES = {"GND": 60, "13": 82, "12": 104, "11": 126, "10": 148, "9": 170, "8": 192,
             "7": 220, "6": 242, "5": 264, "4": 286, "3": 308, "2": 330, "0": 346}
IZQUIERDAS = {"3.3V": 128, "5V": 150, "GND2": 176, "A0": 240, "A1": 262, "A4": 304, "A5": 326}

COLORES = {"negro": "var(--tinta)", "rojo": "#e0392e", "verde": "#1f9e52", "azul": "#2f7ae0",
           "amarillo": "#d99a00", "morado": "#8a45b5", "celeste": "#0f9aa8"}

# Dónde queda cada pata respecto al punto (x, y) de la pieza, en los circuitos sin Arduino.
PATAS = {
    "fuente": {"mas": (65, -25), "menos": (65, 25)},
    "resistencia": {"a": (0, 0), "b": (0, 56)},
    "led": {"mas": (0, 0), "menos": (0, 64)},
    "aluminio": {"marco": (0, 0), "hoja": (0, 70)},
    "ldr": {"a": (0, 0), "b": (0, 64)},
    "ntc": {"a": (0, 0), "b": (0, 64)},
    "potenciometro": {"1": (0, -40), "2": (40, 0), "3": (0, 40)},
    "transistor": {"b": (-40, 0), "c": (12, -38), "e": (12, 38)},
    "boton": {"a": (0, 0), "b": (0, 60)},
    "capacitor": {"a": (0, 0), "b": (0, 64)},
    "diodo": {"a": (0, 0), "b": (0, 64)},
    "rele": {"b1": (0, 0), "b2": (0, 90), "com": (140, 0), "no": (140, 90)},
    "rgb": {"r": (-30, 0), "g": (0, 0), "b": (30, 0), "catodo": (0, 90)},
    "buzzer": {"mas": (0, 0), "menos": (0, 70)},
    "motor": {"a": (0, 0), "b": (0, 70)},
    "inclinacion": {"a": (0, 0), "b": (0, 64)},
    "reed": {"a": (0, 0), "b": (0, 64)},
    "multimetro": {"com": (-30, -60), "v": (30, -60)},
    "reloj": {"sal": (40, 0)},
    # 5161AS de frente: 10 a 6 arriba y 1 a 5 abajo.
    "display": {str(10 - i): (30 * i - 60, 0) for i in range(5)} | {str(i + 1): (30 * i - 60, 120) for i in range(5)},
}


def patas_chip(cuantas):
    """Vista desde arriba con la muesca hacia arriba: 1 arriba a la izquierda y se cuenta dando la vuelta."""
    lado = cuantas // 2
    izquierda = {str(i + 1): (-55, 30 * i) for i in range(lado)}
    derecha = {str(cuantas - i): (55, 30 * i) for i in range(lado)}
    return izquierda | derecha


def _r(nombre, ohmios, x, y):
    return {"tipo": "resistencia", "nombre": nombre, "ohmios": ohmios, "x": x, "y": y, "kit": True}


def _fuente():
    return {"tipo": "fuente", "nombre": "Fuente MB102 en 5 V", "x": 85, "y": 215, "kit": True}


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
            ("Botón: una pata al pin **4** y la que está en **diagonal** al riel −.",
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
    "t1-ventana": {
        "titulo": "La ventana enciende un LED, sin Arduino", "probado": False,
        "fuente": "5v", "ancho": 620, "alto": 440,
        "rieles_h": [("vcc", 40, 210, 560, "rojo", "riel +"), ("gnd", 400, 210, 560, "negro", "riel −")],
        "piezas": {
            "fuente": _fuente(),
            "protoboard": {"tipo": "protoboard", "nombre": "Protoboard", "kit": True},
            "aluminio": {"tipo": "aluminio", "nombre": "Papel aluminio (dos tiras)", "x": 380, "y": 85, "kit": False},
            "r1": _r("Resistencia de 330 Ω", 330, 380, 190),
            "led": {"tipo": "led", "nombre": "LED rojo", "x": 380, "y": 290, "kit": True},
        },
        "pines": {},
        "pasos": [
            ("Con la fuente apagada: su **5V** al **riel +** (línea roja) y su **GND** al **riel −** (línea azul).",
             [("fuente.mas", "vcc", "rojo", [(180, 190), (180, 40)]), ("fuente.menos", "gnd", "negro", [(180, 240), (180, 400)])]),
            ("Del riel + a la tira de aluminio del **marco**.", [("vcc", "aluminio.marco", "rojo")]),
            ("De la tira de la **hoja** a una pata de la resistencia de **330 Ω** (naranja, naranja, café).",
             [("aluminio.hoja", "r1.a", "amarillo")]),
            ("De la otra pata de la resistencia a la **pata larga** del LED.", [("r1.b", "led.mas", "verde")]),
            ("De la **pata corta** del LED al riel −.", [("led.menos", "gnd", "negro")]),
            ("Otra persona sigue el camino con el dedo, del + al −. Recién entonces enciendan la fuente.", []),
        ],
    },
    "t2-luz-noche": {
        "titulo": "Luz de noche con LDR y transistor", "probado": False,
        "fuente": "5v", "ancho": 780, "alto": 440,
        "rieles_h": [("vcc", 40, 210, 720, "rojo", "riel +"), ("gnd", 400, 210, 720, "negro", "riel −")],
        "piezas": {
            "fuente": _fuente(),
            "protoboard": {"tipo": "protoboard", "nombre": "Protoboard", "kit": True},
            "r1": _r("Resistencia de 22 kΩ", 22000, 270, 75),
            "pot": {"tipo": "potenciometro", "nombre": "Potenciómetro de 10 kΩ", "x": 270, "y": 200, "kit": True},
            "ldr": {"tipo": "ldr", "nombre": "LDR (sensor de luz)", "x": 420, "y": 270, "kit": True},
            "r2": _r("Resistencia de 330 Ω", 330, 612, 65),
            "led": {"tipo": "led", "nombre": "LED rojo", "x": 612, "y": 140, "kit": True},
            "q": {"tipo": "transistor", "nombre": "Transistor 2N2222", "x": 600, "y": 285, "kit": False},
        },
        "pines": {},
        "pasos": [
            ("Con la fuente apagada: su **5V** al riel + y su **GND** al riel −.",
             [("fuente.mas", "vcc", "rojo", [(180, 190), (180, 40)]), ("fuente.menos", "gnd", "negro", [(180, 240), (180, 400)])]),
            ("Pongan el transistor y ubiquen **C**, **B** y **E** en la hoja de datos de *su* modelo. El **emisor (E)** va al riel −.",
             [("q.e", "gnd", "negro")]),
            ("Del riel + a la resistencia de **330 Ω**, de ahí a la pata larga del LED, y la pata corta al **colector (C)**.",
             [("vcc", "r2.a", "rojo"), ("r2.b", "led.mas", "amarillo"), ("led.menos", "q.c", "amarillo")]),
            ("Del riel + a la resistencia de **22 kΩ** (rojo, rojo, naranja) y de ahí a una pata de la **orilla** del potenciómetro.",
             [("vcc", "r1.a", "rojo"), ("r1.b", "pot.1", "verde")]),
            ("De la pata del **centro** del potenciómetro a la LDR. La otra pata de la LDR, al riel −. La tercera pata del potenciómetro queda libre.",
             [("pot.2", "ldr.a", "verde", [(420, 200)]), ("ldr.b", "gnd", "negro")]),
            ("De la unión entre potenciómetro y LDR a la **base (B)**. Revisen y enciendan la fuente.",
             [("ldr.a", "q.b", "morado", [(500, 270), (500, 285)])]),
        ],
    },
    "t3-incendio": {
        "titulo": "Alarma de calor con NTC y comparador LM358", "probado": False,
        "fuente": "5v", "ancho": 800, "alto": 440,
        "rieles_h": [("vcc", 40, 210, 740, "rojo", "riel +"), ("gnd", 400, 210, 740, "negro", "riel −")],
        "piezas": {
            "fuente": _fuente(),
            "protoboard": {"tipo": "protoboard", "nombre": "Protoboard", "kit": True},
            "u1": {"tipo": "chip", "ficha": "lm358", "nombre": "Chip LM358", "rotulo": "LM358", "cuantas": 8, "vcc": "8", "gnd": "4",
                   "x": 540, "y": 190, "kit": False},
            "ntc": {"tipo": "ntc", "nombre": "NTC de 10 kΩ (sensor de calor)", "x": 350, "y": 110, "kit": True},
            "r1": _r("Resistencia de 4.7 kΩ", 4700, 350, 250),
            "pot": {"tipo": "potenciometro", "nombre": "Potenciómetro de 10 kΩ", "x": 245, "y": 220, "kit": True},
            "r2": _r("Resistencia de 330 Ω", 330, 690, 150),
            "led": {"tipo": "led", "nombre": "LED rojo", "x": 690, "y": 245, "kit": True},
            "rf": {**_r("Resistencia de 100 kΩ", 100000, 425, 110), "lado": "izquierda"},
        },
        "pines": {},
        "pasos": [
            ("Con la fuente apagada: su **5V** al riel + y su **GND** al riel −.",
             [("fuente.mas", "vcc", "rojo", [(180, 190), (180, 40)]), ("fuente.menos", "gnd", "negro", [(180, 240), (180, 400)])]),
            ("Pongan el LM358 a caballo sobre la zanja, con la **muesca** hacia arriba. Pata **8** al riel + y pata **4** al riel −.",
             [("u1.8", "vcc", "rojo", [(625, 190), (625, 40)], (625, 75)), ("u1.4", "gnd", "negro", [(465, 280), (465, 400)])]),
            ("Sensor: riel +, **NTC**, resistencia de **4.7 kΩ** y riel −. La unión entre las dos va a la pata **3**.",
             [("vcc", "ntc.a", "rojo"), ("ntc.b", "r1.a", "verde", [], (350, 192)), ("r1.b", "gnd", "negro"),
              ("r1.a", "u1.3", "verde", [], (395, 250))]),
            ("Límite: las patas de las **orillas** del potenciómetro a los rieles + y −. La del **centro**, a la pata **2**.",
             [("vcc", "pot.1", "rojo"), ("pot.3", "gnd", "negro"), ("pot.2", "u1.2", "azul", [], (318, 220))]),
            ("Salida: de la pata **1** a la resistencia de **330 Ω**, luego a la pata larga del LED, y la corta al riel −. Revisen y enciendan.",
             [("u1.1", "r2.a", "amarillo", [(465, 190), (465, 90), (690, 90)], (560, 90)), ("r2.b", "led.mas", "amarillo"),
              ("led.menos", "gnd", "negro")]),
            ("**Después de probarla:** apaguen y pongan la de **100 kΩ** entre la pata **1** y la pata **3**. Es la que quita el parpadeo.",
             [("u1.1", "rf.a", "morado", [(465, 190), (465, 90), (425, 90)], (444, 90)),
              ("rf.b", "u1.3", "morado", [(425, 250)], (425, 190))]),
        ],
    },
}


def _ard(piezas):
    return {"arduino": {"tipo": "arduino", "nombre": "Arduino UNO y cable USB", "kit": True},
            "protoboard": {"tipo": "protoboard", "nombre": "Protoboard", "kit": True}, **piezas}


def _p(tipo, nombre, x, y, kit=True, **extra):
    return {"tipo": tipo, "nombre": nombre, "x": x, "y": y, "kit": kit, **extra}


_REVISEN = "Otra persona revisa cable por cable. Recién entonces conecten el USB y suban el programa."
_GND = ("Con el USB desconectado: **GND** del Arduino al **riel −** (línea azul).", [("ard.GND", "gnd", "negro", 270)])
_ALIMENTAR = ("Con el USB desconectado: **5V** al **riel +** (línea roja) y **GND** al **riel −** (línea azul).",
              [("ard.5V", "vcc", "rojo", 16), ("ard.GND", "gnd", "negro", 270)])

CIRCUITOS |= {
    "l2-boton": {
        "titulo": "Un botón y un LED", "probado": False, "ancho": 780, "alto": 360,
        "rieles": [("gnd", 720, 40, 320, "negro", "riel −")],
        "piezas": _ard({"r": _r("Resistencia de 330 Ω", 330, 390, 126), "led": _p("led", "LED rojo", 520, 126),
                        "boton": _p("boton", "Botón", 500, 220)}),
        "terminales": {"r.a": (390, 126), "r.b": (446, 126), "led.mas": (520, 126), "led.menos": (576, 126),
                       "boton.a": (500, 220), "boton.b": (556, 220)},
        "pines": {"PIN_LED": "r.a", "PIN_BOTON": "boton.a"},
        "pasos": [_GND,
                  ("Del pin **11** a la resistencia de **330 Ω**.", [("ard.11", "r.a", "rojo")]),
                  ("De la resistencia a la **pata larga** del LED, y la corta al riel −.",
                   [("r.b", "led.mas", "amarillo"), ("led.menos", "gnd", "negro")]),
                  ("Botón: una pata al pin **7** y la que está en **diagonal** al riel −. No lleva resistencia.",
                   [("ard.7", "boton.a", "morado"), ("boton.b", "gnd", "negro")]),
                  (_REVISEN, [])],
    },
    "l3-servo": {
        "titulo": "Una perilla que manda un LED y un servo", "probado": False, "ancho": 780, "alto": 400,
        "rieles": [("vcc", 340, 40, 340, "rojo", "riel +"), ("gnd", 720, 40, 340, "negro", "riel −")],
        "piezas": _ard({"r": _r("Resistencia de 330 Ω", 330, 390, 126), "led": _p("led", "LED rojo", 520, 126),
                        "servo": _p("servo", "Servomotor SG90", 500, 196),
                        "pot": _p("potenciometro", "Potenciómetro de 10 kΩ", 440, 318)}),
        "terminales": {"r.a": (390, 126), "r.b": (446, 126), "led.mas": (520, 126), "led.menos": (576, 126),
                       "servo.orden": (500, 196), "servo.vcc": (500, 228), "servo.gnd": (500, 268),
                       "pot.1": (440, 318), "pot.3": (552, 318), "pot.2": (496, 368)},
        "pines": {"PIN_LED": "r.a", "PIN_SERVO": "servo.orden", "PIN_PERILLA": "pot.2"},
        "pasos": [_ALIMENTAR,
                  ("Potenciómetro: una **orilla** al riel +, la otra al riel − y la pata del **centro** a **A0**.",
                   [("vcc", "pot.1", "rojo"), ("pot.3", "gnd", "negro"), ("ard.A0", "pot.2", "celeste", 30)]),
                  ("LED: pin **11**, resistencia de **330 Ω**, pata larga; la corta al riel −.",
                   [("ard.11", "r.a", "amarillo"), ("r.b", "led.mas", "amarillo"), ("led.menos", "gnd", "negro")]),
                  ("Servo: naranja al pin **7**, rojo al riel + y café al riel −.",
                   [("ard.7", "servo.orden", "morado"), ("vcc", "servo.vcc", "rojo"), ("servo.gnd", "gnd", "negro")]),
                  (_REVISEN, [])],
    },
    "l4-sensores": {
        "titulo": "Dos sensores que hablan en voltaje", "probado": False, "ancho": 780, "alto": 390,
        "rieles": [("vcc", 320, 40, 320, "rojo", "riel +"), ("gnd", 720, 40, 320, "negro", "riel −")],
        "piezas": _ard({"ldr": _p("ldr", "LDR (sensor de luz)", 390, 110), "r1": _r("Resistencia de 10 kΩ", 10000, 530, 110),
                        "ntc": _p("ntc", "NTC de 10 kΩ (sensor de calor)", 390, 240),
                        "r2": _r("Resistencia de 4.7 kΩ", 4700, 530, 240)}),
        "terminales": {"ldr.a": (390, 110), "ldr.b": (446, 110), "r1.a": (530, 110), "r1.b": (586, 110),
                       "ntc.a": (390, 240), "ntc.b": (446, 240), "r2.a": (530, 240), "r2.b": (586, 240)},
        "pines": {"PIN_LUZ": "r1.a", "PIN_CALOR": "r2.a"},
        "pasos": [_ALIMENTAR,
                  ("Luz: riel +, **LDR**, resistencia de **10 kΩ** y riel −.",
                   [("vcc", "ldr.a", "rojo"), ("ldr.b", "r1.a", "verde"), ("r1.b", "gnd", "negro")]),
                  ("Un cable de **A0** a la unión entre la LDR y la de 10 kΩ.", [("ard.A0", "r1.a", "celeste", 30)]),
                  ("Calor: riel +, **NTC**, resistencia de **4.7 kΩ** y riel −.",
                   [("vcc", "ntc.a", "rojo"), ("ntc.b", "r2.a", "amarillo"), ("r2.b", "gnd", "negro")]),
                  ("Un cable de **A1** a la unión entre la NTC y la de 4.7 kΩ.", [("ard.A1", "r2.a", "morado", 44)]),
                  (_REVISEN, [])],
    },
    "l5-memoria": {
        "titulo": "Marcha y paro", "probado": False, "ancho": 780, "alto": 360,
        "rieles": [("gnd", 720, 40, 320, "negro", "riel −")],
        "piezas": _ard({"r": _r("Resistencia de 330 Ω", 330, 390, 126), "led": _p("led", "LED rojo", 520, 126),
                        "marcha": _p("boton", "Botón", 500, 220, rotulo="marcha"),
                        "paro": _p("boton", "Botón", 500, 308, rotulo="paro")}),
        "terminales": {"r.a": (390, 126), "r.b": (446, 126), "led.mas": (520, 126), "led.menos": (576, 126),
                       "marcha.a": (500, 220), "marcha.b": (556, 220), "paro.a": (500, 308), "paro.b": (556, 308)},
        "pines": {"PIN_LED": "r.a", "PIN_MARCHA": "marcha.a", "PIN_PARO": "paro.a"},
        "pasos": [_GND,
                  ("Del pin **11** a la resistencia de **330 Ω**, de ahí a la pata larga del LED, y la corta al riel −.",
                   [("ard.11", "r.a", "rojo"), ("r.b", "led.mas", "amarillo"), ("led.menos", "gnd", "negro")]),
                  ("Botón de **marcha**: pin **7** y, en diagonal, riel −.",
                   [("ard.7", "marcha.a", "verde"), ("marcha.b", "gnd", "negro")]),
                  ("Botón de **paro**: pin **4** y, en diagonal, riel −.",
                   [("ard.4", "paro.a", "morado"), ("paro.b", "gnd", "negro")]),
                  (_REVISEN, [])],
    },
    "t4-compuertas": {
        "titulo": "Alarma que junta condiciones, con compuertas", "probado": False,
        "fuente": "5v", "ancho": 980, "alto": 520,
        "rieles_h": [("vcc", 40, 210, 930, "rojo", "riel +"), ("gnd", 480, 210, 930, "negro", "riel −")],
        "piezas": {
            "fuente": {**_fuente(), "y": 260},
            "protoboard": {"tipo": "protoboard", "nombre": "Protoboard", "kit": True},
            "armada": _p("boton", "Botón", 250, 100, rotulo="armada"),
            "calor": _p("boton", "Botón", 340, 70, rotulo="calor"),
            "prueba": _p("boton", "Botón", 615, 70, rotulo="prueba", derecha=True),
            "ra": _r("Resistencia de 10 kΩ", 10000, 250, 380),
            "rc": _r("Resistencia de 10 kΩ", 10000, 340, 380),
            "rp": _r("Resistencia de 10 kΩ", 10000, 615, 380),
            "u1": _p("chip", "Chip 74HC08 (compuertas Y)", 480, 130, False, ficha="compuertas", rotulo="74HC08", cuantas=14, vcc="14", gnd="7"),
            "u2": _p("chip", "Chip 74HC32 (compuertas O)", 720, 130, False, ficha="compuertas", rotulo="74HC32", cuantas=14, vcc="14", gnd="7"),
            "c1": _p("capacitor", "Capacitor de 100 nF", 570, 50, False),
            "c2": _p("capacitor", "Capacitor de 100 nF", 840, 50, False),
            "rl": _r("Resistencia de 1 kΩ", 1000, 895, 170),
            "led": _p("led", "LED rojo", 895, 270),
        },
        "pines": {},
        "pasos": [
            ("Con la fuente apagada: su **5V** al riel + y su **GND** al riel −.",
             [("fuente.mas", "vcc", "rojo", [(180, 235), (180, 40)]), ("fuente.menos", "gnd", "negro", [(180, 285), (180, 480)])]),
            ("Los dos chips a caballo sobre la zanja, **muesca** hacia arriba. En cada uno: pata **14** al riel +, pata **7** al riel − y un capacitor de **100 nF** entre los dos rieles, cerca.",
             [("u1.14", "vcc", "rojo", [(545, 130), (545, 40)]), ("u1.7", "gnd", "negro", [(425, 310), (425, 480)]),
              ("u2.14", "vcc", "rojo", [(785, 130), (785, 40)]), ("u2.7", "gnd", "negro", [(665, 310), (665, 480)]),
              ("vcc", "c1.a", "rojo"), ("c1.b", "gnd", "negro"), ("vcc", "c2.a", "rojo"), ("c2.b", "gnd", "negro")]),
            ("Botones **armada** y **calor**: del riel + al botón; su otra pata va a una resistencia de **10 kΩ** al riel −. De esa unión, armada a la pata **1** y calor a la **2** del 74HC08.",
             [("vcc", "armada.a", "rojo"), ("armada.b", "ra.a", "verde"), ("ra.b", "gnd", "negro"),
              ("vcc", "calor.a", "rojo"), ("calor.b", "rc.a", "amarillo"), ("rc.b", "gnd", "negro"),
              ("armada.b", "u1.2", "verde", [], (300, 160)), ("calor.b", "u1.1", "amarillo", [], (390, 130))]),
            ("De la pata **3** del 74HC08 a la pata **1** del 74HC32. El botón **prueba**, igual que los otros, va a la pata **2** del 74HC32.",
             [("u1.3", "u2.1", "morado", [(400, 190), (400, 345), (595, 345), (595, 130)], (500, 345)),
              ("vcc", "prueba.a", "rojo"), ("prueba.b", "rp.a", "celeste"), ("rp.b", "gnd", "negro"),
              ("prueba.b", "u2.2", "celeste", [(615, 160)], (640, 160))]),
            ("Salida: pata **3** del 74HC32, resistencia de **1 kΩ**, pata larga del LED; la corta al riel −.",
             [("u2.3", "rl.a", "azul", [(640, 190), (640, 362), (868, 362), (868, 170)], (735, 362)),
              ("rl.b", "led.mas", "azul"), ("led.menos", "gnd", "negro")]),
            ("Las entradas que sobran (patas **4, 5, 9, 10, 12 y 13** de los dos chips) van al riel −. Revisen y enciendan.",
             [(f"u1.{p}", "gnd", "negro", [(410, y), (410, 480)], (410, 450)) for p, y in (("4", 220), ("5", 250))]
             + [(f"u1.{p}", "gnd", "negro", [(550, y), (550, 480)], (550, 450)) for p, y in (("13", 160), ("12", 190), ("10", 250), ("9", 280))]
             + [(f"u2.{p}", "gnd", "negro", [(650, y), (650, 480)], (650, 450)) for p, y in (("4", 220), ("5", 250))]
             + [(f"u2.{p}", "gnd", "negro", [(795, y), (795, 480)], (795, 450)) for p, y in (("13", 160), ("12", 190), ("10", 250), ("9", 280))]),
        ],
    },
}


CIRCUITOS |= {
    "02-robot": {
        "titulo": "Armado del robot", "probado": False, "ancho": 780, "alto": 420,
        "rieles": [("vcc", 320, 40, 390, "rojo", "riel +"), ("gnd", 720, 40, 390, "negro", "riel −")],
        "piezas": _ard({"r_rojo": {**_r("Resistencia de 330 Ω", 330, 390, 126), "rotulo": "3 × 330 Ω"},
                        "r_verde": {**_r("Resistencia de 330 Ω", 330, 390, 148), "rotulo": ""},
                        "r_azul": {**_r("Resistencia de 330 Ω", 330, 390, 170), "rotulo": ""},
                        "rgb": _p("rgb", "LED RGB de cátodo común", 540, 148), "buzzer": _p("buzzer", "Buzzer", 560, 242),
                        "servo": _p("servo", "Servomotor SG90", 500, 296)}),
        "terminales": {"r_rojo.a": (390, 126), "r_rojo.b": (446, 126), "r_verde.a": (390, 148), "r_verde.b": (446, 148),
                       "r_azul.a": (390, 170), "r_azul.b": (446, 170),
                       "rgb.r": (520, 126), "rgb.g": (520, 148), "rgb.b": (520, 170), "rgb.catodo": (600, 148),
                       "buzzer.mas": (536, 242), "buzzer.menos": (584, 242),
                       "servo.orden": (500, 296), "servo.vcc": (500, 328), "servo.gnd": (500, 368)},
        "pines": {"PIN_ROJO": "r_rojo.a", "PIN_VERDE": "r_verde.a", "PIN_AZUL": "r_azul.a",
                  "PIN_BUZZER": "buzzer.mas", "PIN_SERVO": "servo.orden"},
        "pasos": [_ALIMENTAR,
                  ("LED RGB: su **pata más larga** al riel −.", [("rgb.catodo", "gnd", "negro")]),
                  ("Colores: pines **11** (rojo), **10** (verde) y **9** (azul), cada uno con su resistencia de **330 Ω** antes de la pata del RGB.",
                   [("ard.11", "r_rojo.a", "rojo"), ("r_rojo.b", "rgb.r", "rojo"), ("ard.10", "r_verde.a", "verde"),
                    ("r_verde.b", "rgb.g", "verde"), ("ard.9", "r_azul.a", "azul"), ("r_azul.b", "rgb.b", "azul")]),
                  ("Buzzer: la pata **+** al pin **6** y la otra al riel −.",
                   [("ard.6", "buzzer.mas", "amarillo"), ("buzzer.menos", "gnd", "negro")]),
                  ("Servo: naranja al pin **7**, rojo al riel + y café al riel −.",
                   [("ard.7", "servo.orden", "morado"), ("vcc", "servo.vcc", "rojo"), ("servo.gnd", "gnd", "negro")]),
                  (_REVISEN, [])],
    },
    "04-varita": {
        "titulo": "El joystick que se agrega al robot", "probado": False, "ancho": 780, "alto": 390,
        "rieles": [("vcc", 340, 40, 340, "rojo", "riel +"), ("gnd", 720, 40, 340, "negro", "riel −")],
        "piezas": _ard({"joy": _p("joystick", "Joystick", 500, 150)}),
        "terminales": {"joy.gnd": (500, 150), "joy.vcc": (500, 200), "joy.x": (500, 250), "joy.y": (500, 290), "joy.sw": (500, 330)},
        "pines": {"PIN_X": "joy.x", "PIN_Y": "joy.y", "PIN_BOTON": "joy.sw"},
        "pasos": [("Dejen armado el robot del proyecto 2: **5V** sigue en el riel + y **GND** en el riel −.",
                   [("ard.5V", "vcc", "rojo", 16), ("ard.GND", "gnd", "negro", 270)]),
                  ("Joystick: **GND** al riel − y **+5V** al riel +.", [("joy.gnd", "gnd", "negro"), ("vcc", "joy.vcc", "rojo")]),
                  ("**VRx** a **A0** y **VRy** a **A1**.", [("ard.A0", "joy.x", "celeste", 30), ("ard.A1", "joy.y", "morado", 44)]),
                  ("**SW**, el botón de la palanca, al pin **2**.", [("ard.2", "joy.sw", "verde")]),
                  (_REVISEN, [])],
    },
    "05-esp32cam": {
        "titulo": "La ESP32-CAM le habla al Arduino", "probado": False, "ancho": 780, "alto": 390,
        "rieles": [],
        "piezas": _ard({"cam": _p("esp32cam", "ESP32-CAM", 490, 130),
                        "fuente": _p("fuente", "Fuente de 5 V estable (ideal, 2 A)", 520, 300)}),
        "terminales": {"cam.u0t": (490, 200), "cam.gnd": (490, 130), "cam.v5": (520, 230), "cam.gnd2": (580, 230),
                       "fuente.mas": (520, 300), "fuente.menos": (580, 300)},
        "pines": {},
        "pasos": [("Con **todo desconectado**: el **GND** de la ESP32-CAM con un **GND** del Arduino.", [("ard.GND", "cam.gnd", "negro")]),
                  ("La fuente de 5 V alimenta solo a la cámara: **+** a su pata **5V** y **−** a otro **GND** de la cámara.",
                   [("cam.v5", "fuente.mas", "rojo"), ("cam.gnd2", "fuente.menos", "negro")]),
                  ("**U0T** (GPIO1) de la cámara al pin **0** del Arduino. Desconéctenlo cada vez que suban un programa al Arduino.",
                   [("ard.0", "cam.u0t", "verde")]),
                  ("**Nunca** unan el pin 1 del Arduino con la cámara: da 5 V y ella trabaja a 3.3 V. Revisen y enciendan.", [])],
    },
}


def _5v(piezas):
    return {"fuente": _fuente(), "protoboard": {"tipo": "protoboard", "nombre": "Protoboard", "kit": True}, **piezas}


def _fuente_a_rieles(bajo=400):
    return ("Con la fuente apagada: su **5V** al riel + y su **GND** al riel −.",
            [("fuente.mas", "vcc", "rojo", [(180, 190), (180, 40)]), ("fuente.menos", "gnd", "negro", [(180, 240), (180, bajo)])])


CIRCUITOS |= {
    "l6-diodo": {
        "titulo": "Un diodo deja pasar en un solo sentido", "probado": False, "fuente": "5v", "ancho": 620, "alto": 440,
        "rieles_h": [("vcc", 40, 210, 560, "rojo", "riel +"), ("gnd", 400, 210, 560, "negro", "riel −")],
        "piezas": _5v({"r": _r("Resistencia de 330 Ω", 330, 380, 70), "led": _p("led", "LED rojo", 380, 170),
                       "d": _p("diodo", "Diodo 1N4007", 380, 280)}),
        "pines": {},
        "pasos": [_fuente_a_rieles(),
                  ("Del riel + a la resistencia de **330 Ω**, y de ahí a la pata larga del LED.",
                   [("vcc", "r.a", "rojo"), ("r.b", "led.mas", "amarillo")]),
                  ("De la pata corta del LED al diodo, por el lado **sin franja**.", [("led.menos", "d.a", "verde")]),
                  ("Del lado **con franja** del diodo al riel −. Enciendan.", [("d.b", "gnd", "negro")]),
                  ("Apaguen, **den vuelta al diodo** y enciendan otra vez.", [])],
    },
    "l7-rele": {
        "titulo": "Un botón mueve un relé a través de un transistor", "probado": False, "fuente": "5v", "ancho": 800, "alto": 480,
        "rieles_h": [("vcc", 40, 210, 740, "rojo", "riel +"), ("gnd", 440, 210, 740, "negro", "riel −")],
        "piezas": _5v({"boton": _p("boton", "Botón", 300, 70), "rb": _r("Resistencia de 1 kΩ", 1000, 300, 180),
                       "q": _p("transistor", "Transistor 2N2222", 420, 330, False),
                       "d": _p("diodo", "Diodo 1N4007", 450, 143, invertido=True),
                       "rele": _p("rele", "Relé SRD-05VDC (suelto)", 500, 130),
                       "r2": _r("Resistencia de 330 Ω", 330, 700, 250), "led": _p("led", "LED rojo", 700, 330)}),
        "pines": {},
        "pasos": [_fuente_a_rieles(440),
                  ("Transistor: **emisor** al riel −. Del riel + al botón, del botón a **1 kΩ** y de ahí a la **base**.",
                   [("q.e", "gnd", "negro"), ("vcc", "boton.a", "rojo"), ("boton.b", "rb.a", "verde"),
                    ("rb.b", "q.b", "verde", [(300, 330)])]),
                  ("Bobina del relé: una pata al riel + y la otra al **colector**.",
                   [("rele.b1", "vcc", "rojo", [(500, 40)], (500, 70)), ("q.c", "rele.b2", "amarillo", [(432, 258), (482, 258), (482, 220)], (432, 275))]),
                  ("**Antes de encender:** el diodo entre las dos patas de la bobina, con la **franja hacia el +**.",
                   [("d.a", "rele.b1", "morado", [(450, 130)]), ("d.b", "rele.b2", "morado", [(450, 220)], (465, 220))]),
                  ("Contacto: **COM** al riel +. **NO** a 330 Ω, LED y riel −.",
                   [("rele.com", "vcc", "rojo", [(640, 40)], (640, 75)), ("rele.no", "r2.a", "azul", [(700, 220)]),
                    ("r2.b", "led.mas", "azul"), ("led.menos", "gnd", "negro")]),
                  ("Otra persona revisa el diodo y el transistor. Enciendan y aprieten el botón.", [])],
    },
    "l8-carga": {
        "titulo": "Cargar y descargar un capacitor", "probado": False, "ancho": 780, "alto": 390,
        "rieles": [("gnd", 720, 40, 320, "negro", "riel −")],
        "piezas": _ard({"r": _r("Resistencia de 10 kΩ", 10000, 390, 192),
                        "c": _p("capacitor", "Capacitor de 100 µF", 520, 192, False, rotulo="100 µF")}),
        "terminales": {"r.a": (390, 192), "r.b": (446, 192), "c.a": (520, 192), "c.b": (576, 192)},
        "pines": {"PIN_CARGA": "r.a", "PIN_MEDIR": "c.a"},
        "pasos": [_GND,
                  ("Del pin **8** a la resistencia de **10 kΩ**.", [("ard.8", "r.a", "amarillo")]),
                  ("De la resistencia a la **pata larga** del capacitor; el lado de la **franja** va al riel −.",
                   [("r.b", "c.a", "verde"), ("c.b", "gnd", "negro")]),
                  ("Un cable de **A0** a la unión entre la resistencia y el capacitor.", [("ard.A0", "c.a", "celeste", 30)]),
                  (_REVISEN, [])],
    },
    "l9-555": {
        "titulo": "Un LED que parpadea solo, con el 555", "probado": False, "fuente": "5v", "ancho": 800, "alto": 480,
        "rieles_h": [("vcc", 40, 210, 740, "rojo", "riel +"), ("gnd", 440, 210, 740, "negro", "riel −")],
        "piezas": _5v({"u1": _p("chip", "Temporizador NE555", 520, 150, False, ficha="ne555", rotulo="NE555", cuantas=8, vcc="8", gnd="1"),
                       "r1": _r("Resistencia de 10 kΩ", 10000, 690, 80), "r2": _r("Resistencia de 47 kΩ", 47000, 690, 215),
                       "c": _p("capacitor", "Capacitor de 10 µF", 380, 345, False, rotulo="10 µF"),
                       "c2": _p("capacitor", "Capacitor de 100 nF", 540, 345, False),
                       "r3": _r("Resistencia de 330 Ω", 330, 290, 210), "led": _p("led", "LED rojo", 290, 320)}),
        "pines": {},
        "pasos": [_fuente_a_rieles(440),
                  ("El 555 a caballo sobre la zanja, **muesca** arriba. Patas **8** y **4** al riel +; pata **1** al riel −.",
                   [("u1.8", "vcc", "rojo", [(592, 150), (592, 40)], (592, 75)), ("u1.4", "vcc", "rojo", [(445, 240), (445, 40)], (445, 75)),
                    ("u1.1", "gnd", "negro", [(455, 150), (455, 440)], (455, 410))]),
                  ("**10 kΩ** del riel + a la pata **7**. **47 kΩ** de la pata **7** a la pata **6**.",
                   [("vcc", "r1.a", "rojo"), ("r1.b", "u1.7", "amarillo", [(690, 180)], (640, 180)), ("r1.b", "r2.a", "amarillo"),
                    ("r2.b", "u1.6", "verde", [(690, 295), (640, 295), (640, 210)], (665, 295))]),
                  ("La pata **2** va unida a la **6**: un cable hasta la pata de abajo de la de 47 kΩ, que ya está en la 6. De la **2**, el capacitor de **10 µF** al riel − (franja al −).",
                   [("r2.b", "u1.2", "azul", [(725, 271), (725, 320), (430, 320), (430, 180)], (520, 320)),
                    ("u1.2", "c.a", "azul", [(380, 180)]), ("c.b", "gnd", "negro")]),
                  ("Salida: pata **3**, resistencia de **330 Ω**, LED y riel −.",
                   [("u1.3", "r3.a", "morado", [], (335, 210)), ("r3.b", "led.mas", "morado"), ("led.menos", "gnd", "negro")]),
                  ("Capacitor de **100 nF** de la pata **5** al riel −. Revisen y enciendan.",
                   [("u1.5", "c2.a", "celeste", [(600, 240), (600, 345)]), ("c2.b", "gnd", "negro")])],
    },
}


# ---------- Pruebas de cada pieza (fichas de componentes) ----------
def _prueba(titulo, piezas, pasos, alto=440, ancho=660):
    return {"titulo": titulo, "probado": False, "fuente": "5v", "ancho": ancho, "alto": alto,
            "rieles_h": [("vcc", 40, 210, 620, "rojo", "riel +"), ("gnd", alto - 40, 210, 620, "negro", "riel −")],
            "piezas": _5v(piezas), "pines": {}, "pasos": [_fuente_a_rieles(alto - 40), *pasos]}


def _con_led(titulo, clave, nombre, al_final, kit=True):
    """La pieza deja pasar la corriente hacia un LED, con su resistencia."""
    return _prueba(titulo, {"x": _p(clave, nombre, 380, 60, kit), "r": _r("Resistencia de 330 Ω", 330, 380, 150),
                            "led": _p("led", "LED rojo", 380, 240)},
                   [(f"En serie: riel +, **{nombre.lower()}**, resistencia de **330 Ω** y la pata larga del LED.",
                     [("vcc", "x.a", "rojo"), ("x.b", "r.a", "amarillo"), ("r.b", "led.mas", "verde")]),
                    ("Pata corta del LED al riel −. Enciendan.", [("led.menos", "gnd", "negro")]),
                    (al_final, [])])


CIRCUITOS |= {
    "p-led": _prueba("Probar un LED", {"r": _r("Resistencia de 330 Ω", 330, 380, 70), "led": _p("led", "LED rojo", 380, 170)},
                     [("Del riel + a la resistencia de **330 Ω**, y de ahí a la **pata larga** del LED.",
                       [("vcc", "r.a", "rojo"), ("r.b", "led.mas", "amarillo")]),
                      ("**Pata corta** al riel −. Enciendan.", [("led.menos", "gnd", "negro")])]),
    "p-rgb": _prueba("Probar un LED RGB", {"r": _r("Resistencia de 330 Ω", 330, 300, 70), "rgb": _p("rgb", "LED RGB", 420, 190)},
                     [("La pata **más larga** al riel −.", [("rgb.catodo", "gnd", "negro")]),
                      ("Del riel + a la resistencia de **330 Ω**. Con su otra punta, toquen una pata corta.",
                       [("vcc", "r.a", "rojo"), ("r.b", "rgb.r", "amarillo", [(300, 160), (390, 160)])]),
                      ("Pasen ese cable a las otras dos patas, **una a la vez**.", [])]),
    "p-diodo": CIRCUITOS["l6-diodo"],
    "p-buzzer": _prueba("Saber si un buzzer es activo o pasivo",
                        {"r": _r("Resistencia de 100 Ω", 100, 300, 70), "z": _p("buzzer", "Buzzer", 440, 200)},
                        [("La pata **−** del buzzer al riel −.", [("z.menos", "gnd", "negro")]),
                         ("Del riel + a la resistencia de **100 Ω**. Con su otra punta toquen la pata **+**, **solo un segundo**.",
                          [("vcc", "r.a", "rojo"), ("r.b", "z.mas", "amarillo", [(300, 165), (440, 165)])])]),
    "p-boton": _con_led("Probar un botón", "boton", "Botón", "Aprieten y suelten. Si queda siempre encendido, usen las patas en **diagonal**."),
    "p-ldr": _con_led("Probar una LDR", "ldr", "LDR", "Alúmbrenla de cerca con la linterna del celular y después tápenla."),
    "p-inclinacion": _con_led("Probar el sensor de inclinación", "inclinacion", "Sensor de inclinación", "Déjenlo derecho y luego vuélquenlo."),
    "p-potenciometro": _prueba("Probar un potenciómetro",
                               {"pot": _p("potenciometro", "Potenciómetro de 10 kΩ", 340, 110),
                                "r": _r("Resistencia de 330 Ω", 330, 440, 140), "led": _p("led", "LED rojo", 440, 240)},
                               [("Un **extremo** del potenciómetro al riel +. El otro queda libre.", [("vcc", "pot.1", "rojo")]),
                                ("Del **centro** a la resistencia de **330 Ω**, LED y riel −.",
                                 [("pot.2", "r.a", "amarillo", [(440, 110)]), ("r.b", "led.mas", "verde"), ("led.menos", "gnd", "negro")]),
                                ("Enciendan y giren la perilla despacio de un extremo al otro.", [])]),
    "p-motor": _prueba("Probar un motor DC", {"m": _p("motor", "Motor DC", 380, 170)},
                       [("Con la fuente apagada: un cable del motor al riel + y el otro al riel −.",
                         [("vcc", "m.a", "rojo"), ("m.b", "gnd", "negro")]),
                        ("Enciendan **unos segundos**, sin frenar el eje. Después crucen los dos cables.", [])]),
    "p-rele": _prueba("Probar el relé", {"rele": _p("rele", "Relé SRD-05VDC (suelto)", 420, 130),
                                         "r": _r("Resistencia de 330 Ω", 330, 620, 260), "led": _p("led", "LED rojo", 620, 340)},
                      [("Bobina: una pata al riel + y la otra al riel −. Al encender debe sonar **clic**.",
                        [("vcc", "rele.b1", "rojo", [(420, 40)], (420, 80)),
                         ("rele.b2", "gnd", "negro", [(360, 220), (360, 440)], (360, 320))]),
                       ("**COM** al riel +. **NO** a 330 Ω, LED y riel −.",
                        [("rele.com", "vcc", "rojo", [(560, 40)], (560, 80)), ("rele.no", "r.a", "azul", [(620, 220)]),
                         ("r.b", "led.mas", "azul"), ("led.menos", "gnd", "negro")]),
                       ("Quiten y pongan el cable de la bobina: el LED debe seguir al clic.", [])], alto=480, ancho=720),
    "p-display": _prueba("Probar un display de una cifra",
                         {"r": _r("Resistencia de 330 Ω", 330, 280, 70),
                          "d": _p("display", "Display de 7 segmentos (5161AS)", 400, 170)},
                         [("La pata **3** (común) al riel −.", [("d.3", "gnd", "negro")]),
                          ("Del riel + a la resistencia de **330 Ω**, y con su otra punta toquen la pata **7**.",
                           [("vcc", "r.a", "rojo"), ("r.b", "d.7", "amarillo", [(280, 148), (430, 148)])]),
                          ("Pasen a las patas **6, 4, 2, 1, 9, 10 y 5**, una a la vez.", [])]),
    "p-ntc": {
        "titulo": "Probar una NTC", "probado": False, "ancho": 780, "alto": 390,
        "rieles": [("vcc", 320, 40, 320, "rojo", "riel +"), ("gnd", 720, 40, 320, "negro", "riel −")],
        "piezas": _ard({"ntc": _p("ntc", "NTC de 10 kΩ", 390, 192), "r": _r("Resistencia de 4.7 kΩ", 4700, 530, 192)}),
        "terminales": {"ntc.a": (390, 192), "ntc.b": (446, 192), "r.a": (530, 192), "r.b": (586, 192)},
        "pines": {},
        "pasos": [_ALIMENTAR,
                  ("Riel + a la **NTC**, y de la NTC a la resistencia de **4.7 kΩ**, que va al riel −.",
                   [("vcc", "ntc.a", "rojo"), ("ntc.b", "r.a", "verde"), ("r.b", "gnd", "negro")]),
                  ("**A0** a la unión entre la NTC y la resistencia.", [("ard.A0", "r.a", "celeste", 30)]),
                  (_REVISEN, [])],
    },
    "p-agua": {
        "titulo": "Probar el sensor de agua", "probado": False, "ancho": 780, "alto": 390,
        "rieles": [("vcc", 320, 40, 320, "rojo", "riel +"), ("gnd", 720, 40, 320, "negro", "riel −")],
        "piezas": _ard({"m": _p("modulo", "Sensor de agua", 520, 150, ficha="agua", rotulo="sensor de agua", patas=["S", "+", "−"])}),
        "terminales": {"m.s": (520, 150), "m.mas": (520, 190), "m.menos": (520, 230)},
        "pines": {},
        "pasos": [_ALIMENTAR,
                  ("**+** al riel + y **−** al riel −.", [("vcc", "m.mas", "rojo"), ("m.menos", "gnd", "negro", [(500, 230), (500, 290)], (660, 290))]),
                  ("**S** a **A0**.", [("ard.A0", "m.s", "celeste", 30)]),
                  (_REVISEN, [])],
    },
}


def _modulo(titulo, clave, nombre, patas, kit=True, ultimo=_REVISEN, antes=()):
    """Prueba de un módulo con Arduino. patas: (rótulo, adónde): "vcc", "gnd", un pin del Arduino o None."""
    y0, x = 70 if len(patas) > 6 else 130, 560
    fondo = max(y0 + 40 * len(patas) + 34, 390)
    terminales, energia, senales, libres = {}, [], [], 0
    gnds = 0
    for i, (_, destino) in enumerate(patas):
        t, y = f"m.{i}", y0 + 40 * i
        terminales[t] = (x, y)
        if destino == "vcc":
            energia.append(("vcc", t, "rojo"))
        elif destino == "gnd":
            gx, abajo = x - 14 - 10 * gnds, fondo + 14 * gnds
            energia.append((t, "gnd", "negro", [(gx, y), (gx, abajo)], (700 - 30 * gnds, abajo)))
            gnds += 1
        elif destino:
            n = len(senales)
            vx, color = 352 + 15 * n, ("amarillo", "verde", "azul", "morado", "celeste")[n % 5]
            ax, ay = (240, DIGITALES[destino]) if destino in DIGITALES else (60, IZQUIERDAS[destino])
            if destino in DIGITALES:
                via = [(vx, ay), (vx, y)]
            else:  # los pines de la izquierda rodean la placa por debajo
                izq, abajo = 44 - 8 * libres, fondo + 14 * (libres + 3)
                via, libres = [(izq, ay), (izq, abajo), (vx, abajo), (vx, y)], libres + 1
            senales.append((f"ard.{destino}", t, color, via, (500, y)))
    pines = ", ".join(f"**{r}** a **{d}**" for r, d in patas if d and d not in ("vcc", "gnd"))
    pasos = [_ALIMENTAR, *antes]
    if energia:
        pasos.append(("Energía del módulo: sus patas de **+** al riel + y las de **GND** al riel −.", energia))
    if senales:
        pasos.append((f"Señales: {pines}.", senales))
    pasos.append((ultimo, []))
    alto = fondo + 14 * (libres + 3) + 20
    return {"titulo": titulo, "probado": False, "ancho": 820, "alto": alto,
            "rieles": [("vcc", 320, 40, fondo - 20, "rojo", "riel +"), ("gnd", 760, 40, fondo + 40, "negro", "riel −")],
            "piezas": _ard({"m": _p("modulo", nombre, x, y0, kit, ficha=clave, rotulo=nombre, patas=[r for r, _ in patas])}),
            "terminales": terminales, "pines": {}, "pasos": pasos}


def _como(nombre, titulo, piezas=()):
    """El mismo circuito de otra prueba, para otra ficha."""
    c = CIRCUITOS[nombre]
    return {**c, "titulo": titulo, "piezas": {**c["piezas"], **dict(piezas)}}


CIRCUITOS |= {
    # Lote B: con Arduino.
    "p-servo": _modulo("Probar un servo", "servo", "Servomotor SG90", [("Naranja", "7"), ("Rojo", "vcc"), ("Café", "gnd")]),
    "p-pasoapaso": _modulo("Probar el motor paso a paso", "pasoapaso", "Placa ULN2003 con su motor",
                           [("IN1", "8"), ("IN2", "9"), ("IN3", "10"), ("IN4", "11"), ("+", "vcc"), ("−", "gnd")]),
    "p-dht11": _modulo("Probar el DHT11", "dht11", "DHT11", [("S", "2"), ("VCC +", "vcc"), ("GND −", "gnd")]),
    "p-lm35": _modulo("Probar el LM35", "lm35", "LM35", [("5 V", "vcc"), ("Salida", "A0"), ("GND", "gnd")]),
    "p-sonido": _modulo("Probar el sensor de sonido", "sonido", "Sensor KY-038", [("AO", None), ("G", "gnd"), ("+", "vcc"), ("DO", "2")]),
    "p-infrarrojo": _modulo("Probar el receptor infrarrojo", "infrarrojo", "Receptor infrarrojo", [("S", "2"), ("+", "vcc"), ("−", "gnd")]),
    "p-joystick": _modulo("Probar el joystick", "joystick", "Joystick",
                          [("GND", "gnd"), ("+5V", "vcc"), ("VRx", "A0"), ("VRy", "A1"), ("SW", "2")]),
    "p-teclado": _modulo("Probar el teclado", "teclado", "Teclado 4x4", [(str(i), str(10 - i)) for i in range(1, 9)]),
    "p-rfid": _modulo("Probar el lector RFID", "rfid", "Lector RC522",
                      [("3.3V", "3.3V"), ("RST", "9"), ("GND", "gnd"), ("IRQ", None), ("MISO", "12"), ("MOSI", "11"), ("SCK", "13"), ("SDA", "10")]),
    "p-lcd": _modulo("Probar la pantalla", "lcd", "Pantalla LCD 16x2",
                     [("VSS", "gnd"), ("VDD", "vcc"), ("V0", "gnd"), ("RS", "12"), ("RW", "gnd"), ("E", "11"),
                      ("D4", "5"), ("D5", "4"), ("D6", "3"), ("D7", "2"), ("A", None), ("K", "gnd")]),
    "p-ultrasonido": _modulo("Probar el ultrasonido", "ultrasonido", "Ultrasonido HC-SR04",
                             [("VCC", "vcc"), ("Trig", "9"), ("Echo", "10"), ("GND", "gnd")]),
    "p-arduino": {"titulo": "Probar el Arduino", "probado": False, "ancho": 780, "alto": 390, "rieles": [],
                  "piezas": {"arduino": {"tipo": "arduino", "nombre": "Arduino UNO y cable USB", "kit": True}},
                  "terminales": {}, "pines": {},
                  "pasos": [("Sin nada conectado a sus pines, enchufen el **cable USB** a la computadora.", []),
                            ("Suban el ejemplo **Blink**.", [])]},
    "p-esp32cam": _como("05-esp32cam", "Conectar la ESP32-CAM"),
    # Lote C: por comprar y herramientas.
    "p-pir": _modulo("Probar el sensor PIR", "pir", "Sensor PIR", [("VCC", "vcc"), ("OUT", "2"), ("GND", "gnd")], kit=False),
    "p-acelerometro": _modulo("Probar el acelerómetro", "acelerometro", "MPU6050",
                              [("VCC", "vcc"), ("GND", "gnd"), ("SCL", "A5"), ("SDA", "A4")], kit=False),
    "p-reed": _con_led("Probar un sensor magnético", "reed", "Sensor magnético", "Acerquen y alejen el imán.", kit=False),
    "p-transistor": _prueba("Probar un transistor",
                            {"boton": _p("boton", "Botón", 300, 70), "rb": _r("Resistencia de 1 kΩ", 1000, 300, 180),
                             "q": _p("transistor", "Transistor 2N2222", 420, 330, False),
                             "r": _r("Resistencia de 330 Ω", 330, 432, 70), "led": _p("led", "LED rojo", 432, 170)},
                            [("**Emisor** al riel −. Del riel + al botón, **1 kΩ** y la **base**.",
                              [("q.e", "gnd", "negro"), ("vcc", "boton.a", "rojo"), ("boton.b", "rb.a", "verde"), ("rb.b", "q.b", "verde", [(300, 330)])]),
                             ("Del riel + a **330 Ω**, LED y **colector**.",
                              [("vcc", "r.a", "rojo"), ("r.b", "led.mas", "amarillo"), ("led.menos", "q.c", "amarillo")]),
                             ("Aprieten el botón.", [])]),
    "p-lm358": _prueba("Probar el LM358",
                       {"u1": _p("chip", "Chip LM358", 440, 150, False, ficha="lm358", rotulo="LM358", cuantas=8, vcc="8", gnd="4"),
                        "ra": _r("Resistencia de 10 kΩ", 10000, 310, 70),
                        "r": _r("Resistencia de 330 Ω", 330, 220, 200), "led": _p("led", "LED rojo", 220, 300)},
                       [("Pata **8** al riel + y pata **4** al riel −.",
                         [("u1.8", "vcc", "rojo", [(520, 150), (520, 40)], (520, 90)), ("u1.4", "gnd", "negro", [(370, 240), (370, 400)], (370, 370))]),
                        ("Pata **3** al riel + a través de **10 kΩ**, y pata **2** al riel −.",
                         [("vcc", "ra.a", "rojo"), ("ra.b", "u1.3", "verde", [(310, 210)], (310, 160)),
                          ("u1.2", "gnd", "morado", [(355, 180), (355, 400)], (355, 340))]),
                        ("Pata **1** a **330 Ω**, LED y riel −.",
                         [("u1.1", "r.a", "amarillo", [(220, 150)], (260, 150)), ("r.b", "led.mas", "amarillo"), ("led.menos", "gnd", "negro")]),
                        ("Enciendan. Después **intercambien** las conexiones de las patas 2 y 3.", [])]),
    "p-compuertas": _prueba("Probar una compuerta Y",
                            {"u1": _p("chip", "Compuertas 74HC08", 420, 150, False, ficha="compuertas", rotulo="74HC08", cuantas=14, vcc="14", gnd="7"),
                             "r": _r("Resistencia de 330 Ω", 330, 250, 240), "led": _p("led", "LED rojo", 250, 320)},
                            [("Pata **14** al riel + y pata **7** al riel −.",
                              [("u1.14", "vcc", "rojo", [(505, 150), (505, 40)], (505, 90)), ("u1.7", "gnd", "negro", [(350, 330), (350, 440)], (350, 420))]),
                             ("Las entradas que no usan, **4, 5, 9, 10, 12 y 13**, al riel −.",
                              [("u1.4", "gnd", "negro", [(340, 240), (340, 440)], (340, 400)), ("u1.5", "gnd", "negro", [(330, 270), (330, 440)], (330, 380)),
                               *[(f"u1.{p}", "gnd", "negro", [(vx, y), (vx, 440)], (vx, n)) for p, y, vx, n in
                                 (("13", 180, 520, 420), ("12", 210, 535, 390), ("10", 270, 550, 360), ("9", 300, 565, 330))]]),
                             ("Entradas **1 y 2**: al riel + con dos cables que van a mover.",
                              [("u1.1", "vcc", "morado", [(365, 150), (365, 40)], (365, 90)), ("u1.2", "vcc", "celeste", [(380, 180), (380, 40)], (380, 70))]),
                             ("Salida, pata **3**: **330 Ω**, LED y riel −.",
                              [("u1.3", "r.a", "amarillo", [(250, 210)]), ("r.b", "led.mas", "amarillo"), ("led.menos", "gnd", "negro")]),
                             ("Enciendan y pasen las entradas 1 y 2 entre el riel + y el riel −.", [])], alto=480),
    "p-capacitor": _prueba("Probar un capacitor",
                           {"c": _p("capacitor", "Capacitor de 100 µF", 300, 150, False, rotulo="100 µF"),
                            "r": _r("Resistencia de 4.7 kΩ", 4700, 440, 150), "led": _p("led", "LED rojo", 440, 250)},
                           [("Pata **−** (franja) del capacitor al riel −.", [("c.b", "gnd", "negro")]),
                            ("De su pata **+** a **4.7 kΩ**, LED y riel −.",
                             [("c.a", "r.a", "amarillo", [(300, 120), (440, 120)]), ("r.b", "led.mas", "verde"), ("led.menos", "gnd", "negro")]),
                            ("Toquen con un cable del riel + la pata **+** un momento, y quítenlo.", [("vcc", "c.a", "rojo")])]),
}
CIRCUITOS |= {
    "p-ne555": _como("l9-555", "Probar el 555"),
    "p-resistencia": _como("p-led", "Probar una resistencia"),
    "p-protoboard": _como("p-led", "Probar la protoboard"),
    "p-jumpers": _como("p-led", "Probar un cable jumper"),
    "p-fuente": _como("p-led", "Probar la fuente"),
    "p-multimetro": _prueba("Probar el multímetro", {"multimetro": _p("multimetro", "Multímetro", 420, 220, False)}, [("Con la perilla en voltaje continuo (V⎓, 20): punta **negra** en el riel − y **roja** en el riel +.",
                            [("multimetro.com", "gnd", "negro", [(390, 130), (320, 130), (320, 400)], (320, 320)), ("multimetro.v", "vcc", "rojo")])]),
}


# ---------- Taller 6: semáforo ----------
VERDE, AMARILLO = "#2fd36b", "#ffd43b"


def _luz(nombre, x, y, color=None):
    return _p("led", nombre, x, y, **({"color": color} if color else {}), rotulo=nombre.split()[1])


def _reloj():
    return _p("reloj", "Reloj con el 555 (etapa 1)", 300, 200, False, ficha="ne555")


def _chip74(clave, nombre, rotulo, x):
    return _p("chip", nombre, x, 140, False, ficha=clave, rotulo=rotulo, cuantas=14, vcc="14", gnd="7")


_u1 = lambda: _chip74("flipflop", "Chip 74HC74", "74HC74", 520)
_CIEN = lambda x: _p("capacitor", "Capacitor de 100 nF", x, 150, False)
# El contador: igual en las etapas 2 y 3.
_CONTAR_DETALLE = [
    ("74HC74 a caballo sobre la zanja, **muesca** arriba. Pata **14** al riel +, pata **7** al riel − y **100 nF** entre los rieles.",
     [("u1.14", "vcc", "rojo", [(600, 140), (600, 40)], (600, 90)), ("u1.7", "gnd", "negro", [(440, 320), (440, 500)], (440, 470))]),
    ("Patas **1, 4, 10 y 13** al riel + (así no se borran ni se fijan solas).",
     [("u1.1", "vcc", "rojo", [(440, 140), (440, 40)], (440, 90)), ("u1.4", "vcc", "rojo", [(420, 230), (420, 40)], (420, 110)),
      ("u1.10", "vcc", "rojo", [(625, 260), (625, 40)], (625, 130)), ("u1.13", "vcc", "rojo", [(612, 170), (612, 40)], (612, 70))]),
    ("La pata **3** recibe el reloj: la pata 3 del 555.", [("reloj.sal", "u1.3", "amarillo")]),
    ("Pata **2** con la **6**, y pata **12** con la **8**: así cada mitad cambia de 0 a 1 y de 1 a 0.",
     [("u1.2", "u1.6", "verde", [(395, 170), (395, 290)], (395, 250)), ("u1.12", "u1.8", "verde", [(640, 200), (640, 320)], (640, 240))]),
    ("Pata **11** con la **6**: la primera mitad le da el paso a la segunda.",
     [("u1.6", "u1.11", "morado", [(452, 290), (452, 352), (590, 352), (590, 230)], (520, 352))]),
]



def _junto(texto, *cuales):
    return (texto, [cable for i in cuales for cable in _CONTAR_DETALLE[i][1]])


_CONTAR = [
    _junto("74HC74 a caballo sobre la zanja, **muesca** arriba. Patas **14, 1, 4, 10 y 13** al riel + y pata **7** al riel −.", 0, 1),
    _junto("La pata **3** recibe el reloj: la pata 3 del 555.", 2),
    _junto("Pata **2** con la **6**, pata **12** con la **8**, y pata **11** con la **6**.", 3, 4),
]


def _sin_cambios(pasos, fondo):
    """Baja el riel − hasta `fondo` en las esquinas que lo usan."""
    return [(t, [tuple([*c[:3], *([[(x, fondo if y == 500 else y) for x, y in c[3]]] if len(c) > 3 else []),
                        *([(c[4][0], c[4][1] - 500 + fondo if c[4][1] == 470 else c[4][1])] if len(c) > 4 else [])]) for c in cables])
            for t, cables in pasos]


_reloj555 = CIRCUITOS["l9-555"]
CIRCUITOS |= {
    "t6-arduino": {
        "titulo": "El semáforo con Arduino", "probado": False, "ancho": 780, "alto": 390,
        "rieles": [("gnd", 720, 40, 350, "negro", "riel −")],
        "piezas": _ard({"rr": _r("Resistencia de 330 Ω", 330, 420, 90), "ra": _r("Resistencia de 330 Ω", 330, 420, 180),
                        "rv": _r("Resistencia de 330 Ω", 330, 420, 270), "rojo": _luz("LED rojo", 560, 90),
                        "amarillo": _luz("LED amarillo", 560, 180, AMARILLO), "verde": _luz("LED verde", 560, 270, VERDE)}),
        "terminales": {f"{n}.{pata}": (x + dx, y) for n, x, y in (("rr", 420, 90), ("ra", 420, 180), ("rv", 420, 270))
                       for pata, dx in (("a", 0), ("b", 56)) for x, y in ((x, y),)}
                      | {f"{n}.{pata}": (560 + dx, y) for n, y in (("rojo", 90), ("amarillo", 180), ("verde", 270))
                         for pata, dx in (("mas", 0), ("menos", 56))},
        "pines": {},
        "pasos": [_GND,
                  ("Pin **11** a una **330 Ω**, de ahí a la pata larga del LED **rojo**, y la corta al riel −.",
                   [("ard.11", "rr.a", "rojo", [(320, 126), (320, 90)], (370, 90)), ("rr.b", "rojo.mas", "rojo"), ("rojo.menos", "gnd", "negro")]),
                  ("Igual con el pin **10** y el LED **amarillo**.",
                   [("ard.10", "ra.a", "amarillo", [(340, 148), (340, 180)], (390, 180)), ("ra.b", "amarillo.mas", "amarillo"), ("amarillo.menos", "gnd", "negro")]),
                  ("Igual con el pin **9** y el LED **verde**.",
                   [("ard.9", "rv.a", "verde", [(300, 170), (300, 270)], (370, 270)), ("rv.b", "verde.mas", "verde"), ("verde.menos", "gnd", "negro")]),
                  (_REVISEN, [])],
    },
    "t6-reloj": {
        **_reloj555, "titulo": "Etapa 1: el reloj",
        "piezas": {**_reloj555["piezas"], "r2": _r("Resistencia de 10 kΩ", 10000, 690, 215),
                   "c": _p("capacitor", "Capacitor de 100 µF", 380, 345, False, rotulo="100 µF")},
        "pasos": [(t.replace("47 kΩ", "10 kΩ").replace("10 µF", "100 µF"), cables) for t, cables in _reloj555["pasos"]],
    },
    "t6-contador": {
        "titulo": "Etapa 2: contar de 0 a 3", "probado": False, "fuente": "5v", "ancho": 860, "alto": 540,
        "rieles_h": [("vcc", 40, 210, 820, "rojo", "riel +"), ("gnd", 500, 210, 820, "negro", "riel −")],
        "piezas": _5v({"reloj": _reloj(), "u1": _u1(), "c1": _CIEN(780),
                       "r1": _r("Resistencia de 330 Ω", 330, 360, 365), "a": _luz("LED A", 360, 425),
                       "r2": _r("Resistencia de 330 Ω", 330, 700, 330), "b": _luz("LED B", 700, 400)}),
        "pines": {},
        "pasos": [_fuente_a_rieles(500), *_sin_cambios(_CONTAR, 500),
                  ("LED **A** en la pata **5** y LED **B** en la pata **9**, cada uno con **330 Ω**.",
                   [("u1.5", "r1.a", "celeste", [(360, 260)], (385, 260)), ("r1.b", "a.mas", "celeste"), ("a.menos", "gnd", "negro"),
                    ("u1.9", "r2.a", "azul", [(700, 290)], (665, 290)), ("r2.b", "b.mas", "azul"), ("b.menos", "gnd", "negro")]),
                  ("Capacitor de 100 nF entre los rieles. Enciendan y miren los dos LED.", [("vcc", "c1.a", "rojo"), ("c1.b", "gnd", "negro")])],
    },
    "t6-semaforo": {
        "titulo": "Etapa 3: el semáforo sin Arduino", "probado": False, "fuente": "5v", "ancho": 1260, "alto": 580,
        "rieles_h": [("vcc", 40, 210, 1220, "rojo", "riel +"), ("gnd", 540, 210, 1220, "negro", "riel −")],
        "piezas": _5v({"reloj": _reloj(), "u1": _u1(), "u2": _chip74("compuertas", "Compuertas 74HC08", "74HC08", 980),
                       "c1": _CIEN(1150), "c2": {**_CIEN(1200), "rotulo": ""},
                       "rv": _r("Resistencia de 330 Ω", 330, 640, 390), "verde": _luz("LED verde", 640, 450, VERDE),
                       "ra": _r("Resistencia de 330 Ω", 330, 750, 390), "amarillo": _luz("LED amarillo", 750, 450, AMARILLO),
                       "rr": _r("Resistencia de 330 Ω", 330, 850, 390), "rojo": _luz("LED rojo", 850, 450)}),
        "pines": {},
        "pasos": [_fuente_a_rieles(540),
                  ("El contador de la etapa 2, sin los LED A y B.", [cable for _, lista in _sin_cambios(_CONTAR, 540) for cable in lista]),
                  ("74HC08: **14** al riel +; **7** y las entradas que sobran (**9, 10, 12 y 13**) al riel −. Un **100 nF** junto a cada chip.",
                   [("u2.14", "vcc", "rojo", [(1050, 140), (1050, 40)], (1050, 90)), ("u2.7", "gnd", "negro", [(925, 540)], (925, 520)),
                    *[(f"u2.{p}", "gnd", "negro", [(x, y), (x, 540)], (x, n)) for p, x, y, n in
                      (("13", 1065, 170, 500), ("12", 1080, 200, 470), ("10", 1095, 260, 440), ("9", 1110, 290, 410))],
                    ("vcc", "c1.a", "rojo"), ("c1.b", "gnd", "negro"), ("vcc", "c2.a", "rojo"), ("c2.b", "gnd", "negro")]),
                  ("**Verde**: pata **8** del 74HC74, 330 Ω, pata **larga** del LED verde, y la corta al riel −. Igual con los otros dos.",
                   [("u1.8", "rv.a", "verde", [(640, 320)], (640, 355)), ("rv.b", "verde.mas", "verde"), ("verde.menos", "gnd", "negro")]),
                  ("**Amarillo** = B **y** no A: patas **1** y **2** del 74HC08 a las patas **9** y **6** del 74HC74. La salida **3** va al LED amarillo.",
                   [("u1.9", "u2.1", "azul", [(690, 290), (690, 100), (865, 100), (865, 140)], (785, 100)),
                    ("u1.6", "u2.2", "morado", [(430, 290), (430, 80), (882, 80), (882, 170)], (530, 80)),
                    ("u2.3", "ra.a", "amarillo", [(750, 200)], (750, 250)), ("ra.b", "amarillo.mas", "amarillo"), ("amarillo.menos", "gnd", "negro")]),
                  ("**Rojo** = B **y** A: pata **4** junto a la **1**, y pata **5** a la pata **5** del 74HC74. La salida **6** va al LED rojo. Revisen y enciendan.",
                   [("u2.1", "u2.4", "azul", [(916, 140), (916, 230)], (916, 210)),
                    ("u1.5", "u2.5", "celeste", [(405, 260), (405, 60), (899, 60), (899, 260)], (580, 60)),
                    ("u2.6", "rr.a", "rojo", [(850, 290)], (850, 345)), ("rr.b", "rojo.mas", "rojo"), ("rojo.menos", "gnd", "negro")]),
                  ],
    },
    "p-flipflop": _prueba("Probar una mitad del 74HC74", {
        "u1": _p("chip", "Chip 74HC74", 520, 140, False, ficha="flipflop", rotulo="74HC74", cuantas=14, vcc="14", gnd="7"),
        "boton": _p("boton", "Botón", 300, 90), "rb": _r("Resistencia de 10 kΩ", 10000, 300, 300),
        "r": _r("Resistencia de 330 Ω", 330, 390, 300), "led": _p("led", "LED rojo", 390, 370)},
        [("Pata **14** al riel + y pata **7** al riel −. Patas **1, 4, 10 y 13** al riel +; **11 y 12** al riel −.",
          [("u1.14", "vcc", "rojo", [(600, 140), (600, 40)], (600, 90)), ("u1.7", "gnd", "negro", [(440, 320), (440, 500)], (440, 470)),
           ("u1.1", "vcc", "rojo", [(440, 140), (440, 40)], (440, 90)), ("u1.4", "vcc", "rojo", [(425, 230), (425, 40)], (425, 110)),
           ("u1.10", "vcc", "rojo", [(625, 260), (625, 40)], (625, 130)), ("u1.13", "vcc", "rojo", [(612, 170), (612, 40)], (612, 70)),
           ("u1.11", "gnd", "negro", [(598, 230), (598, 500)], (598, 440)), ("u1.12", "gnd", "negro", [(586, 200), (586, 500)], (586, 400))]),
         ("Botón del riel + a la pata **3**, y **10 kΩ** de la pata 3 al riel −.",
          [("vcc", "boton.a", "rojo"), ("boton.b", "u1.3", "amarillo", [(300, 200)], (360, 200)),
           ("boton.b", "rb.a", "amarillo"), ("rb.b", "gnd", "negro")]),
         ("Pata **5**: 330 Ω, LED y riel −.",
          [("u1.5", "r.a", "celeste", [(390, 260)], (405, 260)), ("r.b", "led.mas", "celeste"), ("led.menos", "gnd", "negro")]),
         ("Pata **2** (el dato): con un cable al riel +. Aprieten. Pásenlo al riel − y aprieten otra vez.",
          [("u1.2", "vcc", "morado", [(455, 170), (455, 40)], (455, 140))])], alto=540, ancho=700),
}


def punto(circuito, nombre):
    if nombre.startswith("ard."):
        pin = nombre[4:]
        return (240, DIGITALES[pin]) if pin in DIGITALES else (60, IZQUIERDAS[pin])
    if "fuente" not in circuito:
        return circuito["terminales"].get(nombre)
    pieza, _, pata = nombre.partition(".")
    p = circuito["piezas"].get(pieza)
    if not p:
        return None
    patas = patas_chip(p["cuantas"]) if p["tipo"] == "chip" else PATAS[p["tipo"]]
    return (p["x"] + patas[pata][0], p["y"] + patas[pata][1]) if pata in patas else None


def _arduino(circuito, usadas):
    partes = ['<g class="c-arduino"><rect x="60" y="30" width="180" height="320" rx="10" fill="#1d7a99" ' + T + '/>',
              '<rect x="115" y="14" width="70" height="44" rx="3" fill="#c4ccd0" ' + T + '/>',
              '<rect x="120" y="190" width="42" height="130" fill="#1a1a1a"/>',
              '<text x="150" y="120" class="c-placa" text-anchor="middle">ARDUINO</text>',
              '<text x="150" y="140" class="c-placa" text-anchor="middle">UNO</text>']
    for pin, y in DIGITALES.items():
        if pin == "0" and "ard.0" not in usadas:
            continue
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
    if tipo == "boton" and (x, y) == (560, 286):
        return (f'<path d="M536 286h10M574 286h10" stroke="#8a979e" stroke-width="3"/>'
                f'<rect x="545" y="272" width="30" height="28" rx="4" fill="#c4ccd0" {T}/>'
                '<circle cx="560" cy="286" r="8" fill="#232a30"/><text x="640" y="276" class="c-nota">botón</text>')
    if tipo == "aluminio":
        return (f'<rect x="536" y="326" width="28" height="28" fill="#c4ccd0" {T}/>'
                f'<rect x="572" y="326" width="28" height="28" fill="#dde3e6" {T}/>'
                '<text x="550" y="370" class="c-nota" text-anchor="middle">marco</text>'
                '<text x="592" y="370" class="c-nota" text-anchor="middle">hoja</text>')
    patas = '<path d="M{0} {1}h56" stroke="#8a979e" stroke-width="3"/>'.format(x, y)

    def nombre(texto, dx=28, dy=-18):
        return f'<text x="{x + dx}" y="{y + dy}" class="c-nota" text-anchor="middle">{texto}</text>'

    if tipo == "led":
        return (patas + f'<circle cx="{x + 28}" cy="{y}" r="14" fill="{p.get("color", "#ff5a4d")}" {T}/>'
                + nombre(p.get("rotulo", "LED")) + nombre("+ larga", -4, 26))
    if tipo in ("ldr", "ntc"):
        cuerpo = (f'<circle cx="{x + 28}" cy="{y}" r="15" fill="#f3e2c2" {T}/>'
                  f'<path d="M{x + 20} {y - 7}h16q4 4 0 4h-14q-4 4 0 4h14q4 4 0 4h-16" fill="none" stroke="#d3342a" stroke-width="2"/>'
                  if tipo == "ldr" else f'<ellipse cx="{x + 28}" cy="{y}" rx="15" ry="13" fill="#232a30" {T}/>')
        return patas + cuerpo + nombre(tipo.upper(), 28, -22)
    if tipo == "boton":
        return (patas + f'<rect x="{x + 13}" y="{y - 14}" width="30" height="28" rx="4" fill="#c4ccd0" {T}/>'
                f'<circle cx="{x + 28}" cy="{y}" r="8" fill="#232a30"/>' + nombre(p.get("rotulo", "botón"), 28, -20))
    if tipo == "potenciometro":  # orillas en (x, y) y (x+112, y); centro 50 más abajo
        return (f'<path d="M{x} {y}h112M{x + 56} {y}v50" stroke="#8a979e" stroke-width="3"/>'
                f'<circle cx="{x + 56}" cy="{y}" r="25" fill="#4a555c" {T}/><circle cx="{x + 56}" cy="{y}" r="11" fill="#c4ccd0"/>'
                + nombre("potenciómetro", 56, -32))
    if tipo == "capacitor":
        return (patas + f'<rect x="{x + 12}" y="{y - 13}" width="32" height="26" rx="5" fill="#2463c2" {T}/><rect x="{x + 34}" y="{y - 12}" width="7" height="24" fill="#c4ccd0"/>'
                + nombre(p.get("rotulo", "capacitor")) + nombre("+", -4, 22) + nombre("− franja", 60, 26))
    if tipo == "modulo":  # patas a la izquierda, en (x, y), +40, +80…
        cuantas = len(p["patas"])
        return ("".join(f'<path d="M{x} {y + 40 * i}h30" stroke="#8a979e" stroke-width="3"/>' for i in range(cuantas))
                + f'<rect x="{x + 30}" y="{y - 24}" width="100" height="{40 * cuantas + 8}" rx="8" fill="#b5362c" {T}/>'
                + "".join(f'<text x="{x + 38}" y="{y + 40 * i + 4}" class="c-pin" style="fill:#fff">{t}</text>' for i, t in enumerate(p["patas"]))
                + f'<text x="{x + 80}" y="{y + 40 * cuantas + 2}" class="c-nota" text-anchor="middle">{p["rotulo"]}</text>')
    if tipo == "joystick":  # patas a la izquierda, en (x, y), +50, +100, +140 y +180
        patas_j = "".join(f"M{x} {y + dy}L{x + 30} {y + max(dy, 30)}" for dy in (0, 50, 100, 140, 180))
        letras = "".join(f'<text x="{x + 36}" y="{y + max(dy, 30) + 4}" class="c-pin">{t}</text>'
                         for dy, t in ((0, "GND"), (50, "+5V"), (100, "VRx"), (140, "VRy"), (180, "SW")))
        return (f'<path d="{patas_j}" stroke="#8a979e" stroke-width="3" fill="none"/>'
                f'<rect x="{x + 30}" y="{y + 20}" width="110" height="180" rx="10" fill="#232a30" {T}/>'
                f'<circle cx="{x + 102}" cy="{y + 105}" r="30" fill="#4a555c"/><circle cx="{x + 102}" cy="{y + 105}" r="16" fill="#10161a"/>'
                + letras + f'<text x="{x + 85}" y="{y + 218}" class="c-nota" text-anchor="middle">joystick</text>')
    if tipo == "esp32cam":  # GND arriba y U0T abajo a la izquierda; 5V y GND por debajo
        return (f'<path d="M{x} {y}h20M{x} {y + 70}h20M{x + 30} {y + 80}v20M{x + 90} {y + 80}v20" stroke="#8a979e" stroke-width="3" fill="none"/>'
                f'<rect x="{x + 20}" y="{y - 40}" width="100" height="120" rx="6" fill="#1a1a1a" {T}/>'
                f'<rect x="{x + 45}" y="{y - 20}" width="50" height="50" rx="5" fill="#4a555c"/><circle cx="{x + 70}" cy="{y + 5}" r="15" fill="#10161a"/>'
                f'<text x="{x + 27}" y="{y + 4}" class="c-pin">GND</text><text x="{x + 27}" y="{y + 74}" class="c-pin">U0T</text>'
                f'<text x="{x + 30}" y="{y + 52}" class="c-pin" text-anchor="middle">5V</text><text x="{x + 90}" y="{y + 52}" class="c-pin" text-anchor="middle">GND</text>'
                + nombre("ESP32-CAM", 70, -48))
    if tipo == "fuente":  # + en (x, y) y − en (x+60, y)
        return (f'<rect x="{x - 25}" y="{y}" width="110" height="56" rx="8" fill="#2b3a44" {T}/>'
                f'<text x="{x}" y="{y + 20}" class="c-placa" text-anchor="middle">+</text><text x="{x + 60}" y="{y + 20}" class="c-placa" text-anchor="middle">−</text>'
                f'<text x="{x + 30}" y="{y + 44}" class="c-pin" text-anchor="middle">fuente 5 V</text>')
    if tipo == "servo":  # cables en (x, y) orden, (x, y+32) rojo y (x, y+72) café
        return (f'<path d="M{x} {y}h30M{x} {y + 32}h30M{x} {y + 72}l30-18" stroke="#8a979e" stroke-width="3" fill="none"/>'
                f'<rect x="{x + 30}" y="{y - 14}" width="66" height="72" rx="6" fill="#2463c2" {T}/>'
                f'<circle cx="{x + 63}" cy="{y + 8}" r="12" fill="#eef3f5" {T}/><path d="M{x + 63} {y + 8}h38" stroke="#eef3f5" stroke-width="8" stroke-linecap="round"/>'
                + nombre("servo", 63, -22))
    return ""


# Pin analógico: altura por la que pasa su cable, dónde va el número y a qué distancia de la pieza sube.
BAJADAS = {"ard.A0": (372, 200, 14), "ard.A1": (358, 160, 40)}


def _cable(circuito, rieles, cable, paso):
    desde, hasta, color = cable[:3]
    giro = cable[3] if len(cable) > 3 else None
    a, b = punto(circuito, desde), punto(circuito, hasta)
    if a is None:  # sale de un riel
        a = (rieles[desde], b[1])
    if b is None:  # llega a un riel; si sale por la izquierda del Arduino, sube primero
        b = (rieles[hasta], giro[-1][1] if isinstance(giro, list) else a[1])
    if isinstance(giro, list):  # recorrido a mano, para rodear una pieza; el 5.º dato es el sitio del número
        d = "M" + "L".join(f"{x} {y}" for x, y in [a, *giro, b])
    elif desde == "ard.5V":
        d = f"M{a[0]} {a[1]}H{giro}V11H{rieles[hasta]}V40"
    elif desde in BAJADAS:
        d = f"M{a[0]} {a[1]}H{giro}V{BAJADAS[desde][0]}H{b[0] - BAJADAS[desde][2]}V{b[1]}H{b[0]}"
    elif giro:
        d = f"M{a[0]} {a[1]}H{giro}V14H{b[0]}V40"
    elif a[1] == b[1]:
        d = f"M{a[0]} {a[1]}H{b[0]}"
    else:
        medio = (a[0] + b[0]) / 2
        d = f"M{a[0]} {a[1]}H{medio}V{b[1]}H{b[0]}"
    # El número del paso va en el tramo horizontal que llega a una pieza.
    if isinstance(giro, list):
        nx, ny = cable[4]
    elif giro and desde not in BAJADAS:
        nx, ny = (giro + rieles[hasta]) / 2, 11 if desde == "ard.5V" else 14
    elif desde in BAJADAS:
        ny, nx, _ = BAJADAS[desde]
    else:
        nx, ny = (a[0] + b[0]) / 2, b[1] if a[1] != b[1] else a[1]
        if a[1] != b[1]:
            nx = (nx + b[0]) / 2
    return (f'<g class="cable" data-paso="{paso}"><path d="{d}" fill="none" stroke="{COLORES[color]}" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="{a[0]}" cy="{a[1]}" r="4" fill="{COLORES[color]}"/>'
            f'<circle cx="{nx}" cy="{ny}" r="9" class="c-marca" stroke="{COLORES[color]}"/>'
            f'<text x="{nx}" y="{ny + 4}" class="c-num" text-anchor="middle">{paso}</text></g>')


def _pieza_5v(p):
    """Piezas de los circuitos sin Arduino. Van en vertical, de arriba (+) hacia abajo (−)."""
    tipo = p["tipo"]
    if "x" not in p:
        return ""
    x, y = p["x"], p["y"]

    def nota(dx, dy, texto, ancla="start"):
        return f'<text x="{x + dx}" y="{y + dy}" class="c-nota" text-anchor="{ancla}">{texto}</text>'

    if tipo == "fuente":
        return (f'<rect x="{x - 65}" y="{y - 60}" width="130" height="120" rx="8" fill="#2b3a44" {T}/>'
                f'<rect x="{x - 65}" y="{y - 15}" width="34" height="34" fill="#c4ccd0" {T}/>'
                f'<text x="{x + 5}" y="{y - 38}" class="c-placa" text-anchor="middle">MB102</text>'
                f'<text x="{x + 54}" y="{y - 21}" class="c-pin" text-anchor="end">5V</text>'
                f'<text x="{x + 54}" y="{y + 29}" class="c-pin" text-anchor="end">GND</text>' + nota(0, 80, "fuente de 5 V", "middle"))
    if tipo == "resistencia":
        texto = nota(-14, 33, valor(p["ohmios"]), "end") if p.get("lado") == "izquierda" else nota(14, 33, valor(p["ohmios"]))
        return f'<g transform="rotate(90 {x} {y})">{resistencia_en(x, y, p["ohmios"])}</g>{texto}'
    if tipo == "led":
        return (f'<path d="M{x} {y}V{y + 64}" stroke="#8a979e" stroke-width="3"/>'
                f'<path d="M{x - 17} {y + 46}V{y + 30}a17 17 0 0 1 34 0v16z" fill="{p.get("color", "#ff5a4d")}" {T}/><path d="M{x - 21} {y + 46}h42" {T}/>'
                + (nota(-26, 36, p["rotulo"], "end") if "rotulo" in p else nota(24, 14, "+ larga") + nota(24, 62, "− corta")))
    if tipo == "aluminio":
        return (f'<path d="M{x} {y}v70" stroke="#8a979e" stroke-width="3" stroke-dasharray="20 30 20"/>'
                f'<rect x="{x - 30}" y="{y + 10}" width="60" height="20" fill="#c4ccd0" {T}/>'
                f'<rect x="{x - 30}" y="{y + 40}" width="60" height="20" fill="#dde3e6" {T}/>'
                + nota(38, 25, "marco") + nota(38, 55, "hoja"))
    if tipo in ("ldr", "ntc"):
        cuerpo = (f'<circle cx="{x}" cy="{y + 32}" r="19" fill="#f3e2c2" {T}/>'
                  f'<path d="M{x - 10} {y + 23}h20q4 4 0 4h-18q-4 5 0 5h18q4 5 0 5h-20" fill="none" stroke="#d3342a" stroke-width="2"/>'
                  if tipo == "ldr" else f'<ellipse cx="{x}" cy="{y + 32}" rx="14" ry="16" fill="#232a30" {T}/>')
        return f'<path d="M{x} {y}v64" stroke="#8a979e" stroke-width="3"/>{cuerpo}' + nota(-26, 37, tipo.upper(), "end")
    if tipo == "potenciometro":
        return (f'<path d="M{x} {y - 40}v80M{x} {y}h40" stroke="#8a979e" stroke-width="3"/>'
                f'<circle cx="{x}" cy="{y}" r="25" fill="#4a555c" {T}/><circle cx="{x}" cy="{y}" r="11" fill="#c4ccd0"/>'
                f'<path d="M{x} {y}l6-9" {T}/>' + nota(30, -14, "centro") + nota(-30, 5, "10 kΩ", "end"))
    if tipo == "transistor":
        return (f'<path d="M{x - 40} {y}h28M{x + 12} {y - 38}v24M{x + 12} {y + 14}v24" stroke="#8a979e" stroke-width="3"/>'
                f'<path d="M{x - 14} {y - 22}h22a22 22 0 0 1 0 44h-22z" fill="#232a30" {T}/>'
                + nota(-26, -8, "B", "middle") + nota(22, -26, "C") + nota(22, 36, "E") + nota(38, 5, "2N2222"))
    if tipo == "boton":
        return (f'<path d="M{x} {y}v60" stroke="#8a979e" stroke-width="3"/>'
                f'<rect x="{x - 15}" y="{y + 15}" width="30" height="30" rx="4" fill="#c4ccd0" {T}/>'
                f'<circle cx="{x}" cy="{y + 30}" r="8" fill="#232a30"/>' + (nota(20, 34, p["rotulo"]) if p.get("derecha") else nota(-20, 34, p.get("rotulo", "botón"), "end")))
    if tipo == "capacitor":
        rotulo = p.get("rotulo", "100 nF")
        cuerpo = (f'<rect x="{x - 13}" y="{y + 14}" width="26" height="36" rx="5" fill="#2463c2" {T}/><rect x="{x + 4}" y="{y + 15}" width="6" height="34" fill="#c4ccd0"/>'
                  if "µF" in rotulo else f'<ellipse cx="{x}" cy="{y + 32}" rx="14" ry="11" fill="#e8a33d" {T}/>')
        return f'<path d="M{x} {y}v64" stroke="#8a979e" stroke-width="3"/>{cuerpo}' + nota(18, 22, rotulo)
    if tipo == "diodo":
        franja = y + (18 if p.get("invertido") else 40)
        return (f'<path d="M{x} {y}v64" stroke="#8a979e" stroke-width="3"/><rect x="{x - 10}" y="{y + 14}" width="20" height="36" rx="3" fill="#232a30" {T}/>'
                f'<rect x="{x - 10}" y="{franja}" width="20" height="6" fill="#c4ccd0"/>' + nota(-16, 36, "1N4007", "end"))
    if tipo == "rele":
        return (f'<path d="M{x} {y}h18M{x} {y + 90}h18M{x + 140} {y}h-18M{x + 140} {y + 90}h-18" stroke="#8a979e" stroke-width="5"/>'
                f'<rect x="{x + 18}" y="{y - 18}" width="104" height="126" rx="6" fill="#2463c2" {T}/>'
                f'<text x="{x + 70}" y="{y + 50}" class="c-placa" text-anchor="middle">RELÉ</text>'
                + "".join(f'<text x="{x + dx}" y="{y + dy}" class="c-pin" text-anchor="{a}" style="fill:#fff">{t}</text>'
                          for dx, dy, t, a in ((24, 4, "bobina", "start"), (24, 94, "bobina", "start"), (116, 4, "COM", "end"), (116, 94, "NO", "end"))))
    if tipo == "rgb":
        return (f'<path d="M{x - 30} {y}v30M{x} {y}v30M{x + 30} {y}v30M{x} {y + 60}v30" stroke="#8a979e" stroke-width="3"/>'
                f'<rect x="{x - 40}" y="{y + 25}" width="80" height="42" rx="18" fill="#eef3f5" {T}/>'
                f'<circle cx="{x - 20}" cy="{y + 46}" r="7" fill="#ff4b3e"/><circle cx="{x}" cy="{y + 46}" r="7" fill="#2fd36b"/><circle cx="{x + 20}" cy="{y + 46}" r="7" fill="#3b8bff"/>'
                + nota(-24, 14, "R") + nota(6, 14, "G") + nota(36, 14, "B") + nota(10, 84, "la más larga"))
    if tipo == "buzzer":
        return (f'<path d="M{x} {y}v70" stroke="#8a979e" stroke-width="3"/><circle cx="{x}" cy="{y + 35}" r="22" fill="#232a30" {T}/>'
                f'<circle cx="{x}" cy="{y + 35}" r="5" fill="#8a979e"/>' + nota(14, 10, "+") + nota(30, 40, "buzzer"))
    if tipo == "motor":
        return (f'<path d="M{x} {y}v70" stroke="#8a979e" stroke-width="3"/><circle cx="{x}" cy="{y + 35}" r="24" fill="#c4ccd0" {T}/>'
                f'<text x="{x}" y="{y + 41}" class="c-nota" text-anchor="middle" style="fill:#232a30">M</text>' + nota(32, 40, "motor DC"))
    if tipo == "inclinacion":
        return (f'<path d="M{x} {y}v64" stroke="#8a979e" stroke-width="3"/><rect x="{x - 11}" y="{y + 12}" width="22" height="40" rx="10" fill="#c99a3b" {T}/>'
                + nota(18, 36, "SW-520D"))
    if tipo == "reloj":  # lo armado en la etapa 1, resumido
        return (f'<path d="M{x + 20} {y}h20" stroke="#8a979e" stroke-width="5"/><rect x="{x - 62}" y="{y - 30}" width="82" height="60" rx="6" fill="#232a30" {T}/>'
                f'<text x="{x - 21}" y="{y - 4}" class="c-pin" text-anchor="middle">555</text>'
                f'<text x="{x - 21}" y="{y + 14}" class="c-pin" text-anchor="middle">pata 3</text>' + nota(-21, 46, "el reloj", "middle"))
    if tipo == "multimetro":
        return (f'<path d="M{x - 30} {y - 60}v20M{x + 30} {y - 60}v20" stroke="#8a979e" stroke-width="5"/>'
                f'<rect x="{x - 55}" y="{y - 40}" width="110" height="130" rx="10" fill="#d99a00" {T}/>'
                f'<rect x="{x - 42}" y="{y - 28}" width="84" height="34" rx="4" fill="#d7ecf2"/><text x="{x}" y="{y - 5}" class="c-pin" text-anchor="middle" style="fill:#232a30">5.00 V</text>'
                f'<circle cx="{x}" cy="{y + 45}" r="22" fill="#232a30"/>' + nota(-40, -46, "COM", "end") + nota(40, -46, "VΩmA"))
    if tipo == "reed":
        return (f'<path d="M{x} {y}v64" stroke="#8a979e" stroke-width="3"/><rect x="{x - 9}" y="{y + 10}" width="18" height="44" rx="9" fill="#d7ecf2" {T}/>'
                f'<path d="M{x} {y + 14}v16M{x + 3} {y + 50}v-22" {T}/>' + nota(16, 36, "imán cerca: cierra"))
    if tipo == "display":
        patas = "".join(f'<path d="M{x + dx} {y + dy}V{y + (15 if dy == 0 else 105)}" stroke="#8a979e" stroke-width="3"/>'
                        f'<text x="{x + dx + 5}" y="{y + (11 if dy == 0 else 117)}" class="c-nota" style="font-size:11px">{pata}</text>'
                        for pata, (dx, dy) in PATAS["display"].items())
        segmentos = f"M{x - 14} {y + 32}h28v28h-28zM{x - 14} {y + 60}v28h28v-28"
        return (patas + f'<rect x="{x - 72}" y="{y + 15}" width="144" height="90" rx="6" fill="#232a30" {T}/>'
                f'<path d="{segmentos}" fill="none" stroke="#ff5a4d" stroke-width="6"/>')
    if tipo == "chip":
        alto = 30 * (p["cuantas"] // 2)
        partes = [f'<rect x="{x - 38}" y="{y - 15}" width="76" height="{alto}" rx="4" fill="#232a30" {T}/>',
                  f'<path d="M{x - 9} {y - 15}a9 9 0 0 0 18 0" fill="#8a979e"/>',
                  f'<text x="{x}" y="{y + alto / 2 - 10}" class="c-pin" text-anchor="middle">{html.escape(p["rotulo"])}</text>']
        for pata, (dx, dy) in patas_chip(p["cuantas"]).items():
            lado = -1 if dx < 0 else 1
            partes.append(f'<path d="M{x + 38 * lado} {y + dy}H{x + dx}" stroke="#8a979e" stroke-width="5"/>'
                          f'<text x="{x + 30 * lado}" y="{y + dy + 4}" class="c-pin" text-anchor="middle">{pata}</text>')
        return "".join(partes)
    return ""


def _cable_5v(circuito, rieles, cable, paso):
    desde, hasta, color = cable[:3]
    esquinas = list(cable[3]) if len(cable) > 3 else []
    a, b = punto(circuito, desde), punto(circuito, hasta)
    # Un riel recibe el cable justo encima o debajo de lo que tenga al lado.
    a = a or ((esquinas + [b])[0][0], rieles[desde])
    b = b or (max((esquinas or [a])[-1][0], 210), rieles[hasta])
    puntos = [a, *esquinas, b]
    if len(cable) > 4:
        nx, ny = cable[4]
    else:  # en el centro del tramo más largo
        (x0, y0), (x1, y1) = max(zip(puntos, puntos[1:]), key=lambda t: abs(t[0][0] - t[1][0]) + abs(t[0][1] - t[1][1]))
        nx, ny = (x0 + x1) / 2, (y0 + y1) / 2
    d = "M" + "L".join(f"{x} {y}" for x, y in puntos)
    return (f'<g class="cable" data-paso="{paso}"><path d="{d}" class="c-halo"/>'
            f'<path d="{d}" fill="none" stroke="{COLORES[color]}" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="{a[0]}" cy="{a[1]}" r="4" fill="{COLORES[color]}"/><circle cx="{b[0]}" cy="{b[1]}" r="4" fill="{COLORES[color]}"/>'
            f'<circle cx="{nx}" cy="{ny}" r="9" class="c-marca" stroke="{COLORES[color]}"/>'
            f'<text x="{nx}" y="{ny + 4}" class="c-num" text-anchor="middle">{paso}</text></g>')


def _tocable(p, dibujo):
    """La pieza dentro del dibujo también abre su ficha. Fuera del teclado: ahí están las tarjetas de arriba."""
    return enlace(p.get("ficha", p["tipo"]), dibujo, f' tabindex="-1" aria-label="Ficha: {html.escape(p["nombre"])}"') if dibujo else ""


def _dibujar_5v(c):
    rieles = {r[0]: r[1] for r in c["rieles_h"]}
    partes = []
    for _, y, x0, x1, color, rotulo in c["rieles_h"]:
        partes.append(f'<path d="M{x0} {y}H{x1}" stroke="{COLORES["rojo" if color == "rojo" else "azul"]}" stroke-width="10" stroke-linecap="round" opacity=".55"/>'
                      f'<text x="{x1}" y="{y - 12 if y < 100 else y + 24}" class="c-nota" text-anchor="end">{rotulo}</text>')
    # Los últimos pasos van debajo: así un cable que se une a otro ya puesto no lo corta.
    partes += [_cable_5v(c, rieles, cable, i) for i, (_, cables) in reversed(list(enumerate(c["pasos"], 1))) for cable in cables]
    partes += [_tocable(p, _pieza_5v(p)) for p in c["piezas"].values()]
    return "".join(partes)


def dibujar(nombre):
    c = CIRCUITOS[nombre]
    if "fuente" in c:
        clase = "circuito-dibujo" + (" ancho" if c["ancho"] > 1000 else "")
        return (f'<svg class="{clase}" viewBox="0 0 {c["ancho"]} {c["alto"]}" role="group">'
                f'<title>{html.escape(c["titulo"])}. Los números de los cables son los pasos.</title>{_dibujar_5v(c)}</svg>')
    rieles = {r[0]: r[1] for r in c["rieles"]}
    usadas = {x for _, cables in c["pasos"] for cable in cables for x in cable[:2]}
    partes = [_tocable(c["piezas"]["arduino"], _arduino(c, usadas))]
    for _, x, y0, y1, color, rotulo in c["rieles"]:
        partes.append(f'<path d="M{x} {y0}V{y1}" stroke="{COLORES["rojo" if color == "rojo" else "azul"]}" stroke-width="10" stroke-linecap="round" opacity=".55"/>'
                      f'<text x="{x + 12}" y="{y0 + 4}" class="c-nota">{rotulo}</text>')
    partes += [_tocable(p, _pieza(p)) for p in c["piezas"].values() if "x" in p]
    partes += [_cable(c, rieles, cable, i) for i, (_, cables) in enumerate(c["pasos"], 1) for cable in cables]
    alto = max(c["alto"], 384)
    return (f'<svg class="circuito-dibujo" viewBox="0 0 {c["ancho"]} {alto}" role="group">'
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
        clave = p.get("ficha", p["tipo"])
        dibujo = icono(p["tipo"], ohmios=p.get("ohmios")) if "ficha" not in p else mini(clave)
        contenido = f'{dibujo}<strong>{cuantas}{html.escape(p["nombre"])}</strong>'
        tarjetas.append(f"<li>{enlace(clave, contenido)}{estado}</li>")
    return f'<ul class="piezas">{"".join(tarjetas)}</ul>'


def paso_a_paso(nombre, texto_a_html):
    pasos = "".join(f'<li data-paso="{i}">{texto_a_html(texto)}</li>'
                    for i, (texto, _) in enumerate(CIRCUITOS[nombre]["pasos"], 1))
    # "probado": False hasta que alguien lo arme de verdad y funcione.
    aviso = "" if CIRCUITOS[nombre].get("probado", True) else (
        "<blockquote><p><strong>Circuito aún sin probar en la mesa.</strong> Pasó nuestras revisiones, pero todavía no lo armamos "
        "con piezas reales. Si algo no coincide, desconecten la fuente y revisen.</p></blockquote>")
    return (f'{aviso}<div class="armado" data-armado><figure class="lienzo" tabindex="0" aria-label="Dibujo del armado">{dibujar(nombre)}</figure>'
            f'<ol class="armado-pasos">{pasos}</ol></div>')
