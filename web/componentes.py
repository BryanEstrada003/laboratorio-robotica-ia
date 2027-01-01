"""Fichas de los componentes: dibujo con sus patas, símbolo, características y libros.

El texto de cada una está en estudio/componentes/<clave>.md. Para agregar una pieza:
un dibujo en ICONOS (dibujos.py), una entrada aquí y su .md.
"""

import html

from dibujos import ICONOS, PATA, T, icono

FAMILIAS = {"basicos": "Básicos", "sensores": "Sensores: sienten", "actuadores": "Los que actúan: luz, sonido y movimiento",
            "chips": "Chips", "placas": "Placas y energía", "herramientas": "Herramientas"}

# clave: (nombre corto, cita completa, aviso)
LIBROS = {
    "hermosa": ("Hermosa", "Hermosa Donate, A. (2013). <em>Electrónica aplicada</em>. Alfaomega / Marcombo.", ""),
    "torrente": ("Torrente", "Torrente Artero, Ó. (2013). <em>Arduino. Curso práctico de formación</em>. Alfaomega / RC Libros.", ""),
    "platt": ("Platt", "Platt, C. (2021). <em>Make: Electronics</em> (3.ª ed.). Make Community.",
              "En inglés, para Mentor. Usa 9 V: adapten todo a 5 V antes de armarlo, y no hagan sus pruebas con la lengua."),
    "encyclopedia": ("Encyclopedia 3", "Platt, C. y Jansson, F. <em>Encyclopedia of Electronic Components</em>, vol. 3. Make Community.",
                     "En inglés, para Mentor."),
    "tinyml": ("TinyML", "Warden, P. y Situnayake, D. (2020). <em>TinyML</em>. O'Reilly.", "En inglés, para Mentor. Usa otra placa, no el UNO."),
}


def citar(lecturas):
    """[("torrente", "42-44"), ...] -> texto con el libro y sus páginas."""
    partes = []
    for libro, paginas in lecturas:
        nota = " (en inglés, Mentor)" if LIBROS[libro][2] else ""
        partes.append(f"<strong>{LIBROS[libro][0]}</strong>, p. {paginas}{nota}")
    return "<br>".join(partes) or "No lo cubren nuestros libros"


# --- Símbolos eléctricos, en un cuadro de 120 x 60 ---
_L = 'class="e-cable"'
_ZIGZAG = f'<path d="M5 30h25l5-10 10 20 10-20 10 20 10-20 5 10h35" {_L}/>'
_FLECHA = '<path d="M-7-3L0 0l-7 3z" transform="translate({x} {y}) rotate({a})" fill="var(--tinta)"/>'
_DIODO = f'<path d="M5 34h40M75 34h40M45 20v28l30-14zM75 20v28" {_L}/>'
SIMBOLOS = {
    "resistencia": _ZIGZAG,
    "led": _DIODO + f'<path d="M58 16l10-11M70 18l10-11" {_L}/>' + _FLECHA.format(x=69, y=4, a=-48) + _FLECHA.format(x=81, y=6, a=-48),
    "diodo": _DIODO,
    "boton": f'<path d="M5 38h35M80 38h35M38 24h44M60 24V10" {_L}/><circle cx="42" cy="38" r="3" class="e-r"/><circle cx="78" cy="38" r="3" class="e-r"/>',
    "buzzer": f'<path d="M42 12v36a24 18 0 0 0 0-36zM42 22H8M42 38H8" {_L}/>',
    "potenciometro": _ZIGZAG + f'<path d="M57 58V44" {_L}/>' + _FLECHA.format(x=57, y=38, a=-90),
    "ldr": _ZIGZAG + f'<circle cx="55" cy="30" r="26" {_L}/><path d="M14 2l14 11M24-4l14 11" {_L}/>' + _FLECHA.format(x=30, y=15, a=38) + _FLECHA.format(x=40, y=9, a=38),
    "ntc": _ZIGZAG + f'<path d="M36 50h8L74 8" {_L}/><text x="78" y="56" font-size="13">−t°</text>',
    "transistor": f'<circle cx="62" cy="30" r="25" {_L}/><path d="M10 30h42M52 14v32M52 24l22-14V0M52 36l22 14v10" {_L}/>'
                  + _FLECHA.format(x=72, y=49, a=32) + '<text x="12" y="25" font-size="13">B</text><text x="80" y="10" font-size="13">C</text><text x="80" y="60" font-size="13">E</text>',
    "lm358": f'<path d="M36 4v52l48-26zM8 18h28M8 42h28M84 30h28" {_L}/><text x="40" y="23" font-size="14">+</text><text x="40" y="47" font-size="14">−</text>',
    "interruptor": f'<path d="M5 38h35M80 38h35M42 36L76 18" {_L}/><circle cx="42" cy="38" r="3" class="e-r"/><circle cx="78" cy="38" r="3" class="e-r"/>',
    "motor": f'<path d="M5 30h33M82 30h33" {_L}/><circle cx="60" cy="30" r="22" class="e-r"/><text x="53" y="36" font-size="18">M</text>',
}


def _rele_debajo():
    """El relé suelto visto por debajo: tres patas de un lado y dos del otro."""
    patas = "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#c4ccd0"/>' for x, y in ((22, 12), (22, 30), (22, 48), (58, 12), (58, 48)))
    return f'<rect x="10" y="3" width="60" height="54" rx="4" fill="#2463c2" {T}/>{patas}'


def _dip14():
    """Chip de 14 patas visto desde arriba, con la muesca hacia arriba."""
    partes = [f'<rect x="24" y="1" width="32" height="58" rx="3" fill="#232a30" {T}/><path d="M35 1a5 5 0 0 0 10 0" fill="#8a979e"/>'
              '<text x="40" y="33" class="c-pin" text-anchor="middle" style="font-size:7px">74HC</text>']
    for i in range(7):
        partes.append(f'<path d="M24 {7 + i * 8}H14M56 {7 + i * 8}h10" {PATA}/>')
    return "".join(partes)


def _dip8(rotulo="LM358"):
    """Chip de 8 patas (LM358 o NE555) visto desde arriba, con la muesca hacia arriba."""
    partes = [f'<rect x="24" y="2" width="32" height="56" rx="3" fill="#232a30" {T}/><path d="M35 2a5 5 0 0 0 10 0" fill="#8a979e"/>'
              '<text x="40" y="33" class="c-pin" text-anchor="middle" style="font-size:7px">' f'{rotulo}</text>']
    for i in range(4):
        y = 9 + i * 14
        partes.append(f'<path d="M24 {y}H14M56 {y}h10" {PATA}/>')
    return "".join(partes)


DIP8 = [(14, 9 + i * 14, 2, 9 + i * 14) for i in range(4)] + [(66, 51 - i * 14, 78, 51 - i * 14) for i in range(4)]


def pieza(nombre, familia, frase, rasgos, patas, kit, libros=(), simbolo=None, dibujo=None, completa=False):
    """patas: (qué es, para qué sirve[, x, y, x del número, y del número]) sobre el dibujo de 80 x 60."""
    return {"nombre": nombre, "familia": familia, "frase": frase, "rasgos": rasgos, "patas": patas, "kit": kit,
            "libros": libros, "simbolo": simbolo, "dibujo": dibujo, "completa": completa}


NO_KIT = "No está en nuestro kit"
COMPONENTES = {
    # --- Básicos ---
    "resistencia": pieza("Resistencia", "basicos", "Frena la corriente", [
        ("Se mide en", "Ohmios (Ω). 1 kΩ = 1000 Ω"), ("Polaridad", "No tiene: se pone en cualquier sentido"),
        ("Aguanta", "Las comunes, 1/4 de vatio"), ("La que más usamos", "330 Ω: naranja, naranja, café")],
        [("Pata", "Da igual cuál sea", 14, 30, 4, 46), ("Pata", "Da igual cuál sea", 66, 30, 76, 46)], "Sí, todas",
        [("hermosa", "37-46"), ("torrente", "29-31")], "resistencia", completa=True),
    "protoboard": pieza("Protoboard", "basicos", "Une piezas sin soldar", [
        ("Para qué", "Armar y desarmar circuitos con cables"), ("Los rieles", "Largos, para el + y el −"),
        ("El centro", "Columnas de 5 agujeros unidos"), ("Cuidado", "En algunas, los rieles se cortan a la mitad")],
        [("Riel +", "Todos los agujeros de la línea roja están unidos", 20, 12, -6, 6),
         ("Columna", "Sus 5 agujeros están unidos entre sí", 45, 22, 86, 20),
         ("Canal central", "Separa las columnas de arriba y las de abajo. Ahí se montan los chips", 40, 30, -6, 32),
         ("Riel −", "Todos los agujeros de la línea azul están unidos", 60, 48, 86, 54)], "Sí, de varios tipos",
        [("torrente", "46-53")], completa=True),
    "jumpers": pieza("Cables jumper", "basicos", "Llevan la corriente de un punto a otro", [
        ("Tipos", "Macho-macho, macho-hembra y hembra-hembra"), ("Polaridad", "No tienen"),
        ("Colores", "No cambian nada, pero ayudan: rojo para +, negro para −")],
        [("Macho", "Punta de metal: entra en la protoboard y en el Arduino"), ("Hembra", "Agujero: se encaja en las patas de un módulo")],
        "Sí, de varios tipos", [("torrente", "50-53")]),
    "potenciometro": pieza("Potenciómetro", "basicos", "Una resistencia con perilla", [
        ("El nuestro", "10 kΩ"), ("Polaridad", "Si cambian los extremos, solo gira al revés"),
        ("Entrega", "En el centro, cualquier voltaje entre los dos extremos")],
        [("Extremo", "A 5 V", 28, 56, 18, 68), ("Centro", "La salida: el voltaje que elige la perilla", 40, 56, 40, 70),
         ("Extremo", "A GND", 52, 56, 62, 68)], "Sí, 1", [("torrente", "31-33 y 328-336")], "potenciometro", completa=True),
    "capacitor": pieza("Capacitor", "basicos", "Guarda un poco de carga y la devuelve", [
        ("Se mide en", "Faradios; los nuestros, en nF y µF"), ("Cerámico (100 nF)", "Pequeño, sin polaridad"),
        ("Electrolítico (100 µF)", "Cilindro con polaridad: la franja marca el −"), ("Cuidado", "Al revés o con más voltaje del escrito, puede reventar")],
        [("+", "Pata larga del electrolítico. El cerámico no distingue", 34, 52, 20, 68), ("−", "Del lado de la franja", 46, 52, 60, 68)],
        "No, hay que comprarlo", [("hermosa", "104-112"), ("torrente", "36-39")], completa=True),
    "diodo": pieza("Diodo 1N4007", "basicos", "Deja pasar en un solo sentido", [
        ("Aguanta", "Hasta 1 A"), ("Al pasar se queda", "Unos 0.7 V"), ("La franja", "Marca el lado del cátodo, hacia el −"),
        ("Para qué", "Proteger del golpe de voltaje de bobinas y motores")],
        [("Ánodo", "El lado sin franja, hacia el +", 12, 30, 8, 52), ("Cátodo", "El lado de la franja, hacia el −", 68, 30, 72, 52)],
        "Sí, 2", [("hermosa", "199-201"), ("torrente", "34-35")], completa=True),
    "boton": pieza("Botón", "basicos", "Une dos cables mientras lo aprietan", [
        ("Estado normal", "Abierto: no pasa corriente"), ("Patas", "Son 4, pero en realidad son 2 pares ya unidos"),
        ("El truco", "Usen dos patas en diagonal: siempre funciona"), ("Rebote", "Al apretarlo tiembla unos milisegundos")],
        [("Una pata", "Por ejemplo, al pin 4", 12, 18, -4, 12), ("La de la diagonal", "Por ejemplo, a GND", 68, 42, 84, 50)], "Sí, 5",
        [("torrente", "42-44 y 303-310")], "boton", completa=True),
    # --- Sensores ---
    "ldr": pieza("LDR (sensor de luz)", "sensores", "Una resistencia que cambia con la luz", [
        ("Con luz", "Poca resistencia: unos pocos kΩ"), ("A oscuras", "Muchísima: puede pasar de 1 MΩ"),
        ("Polaridad", "No tiene"), ("Precisión", "Baja: sirve para más o menos claro, no para medir luz exacta")],
        [("Pata", "Da igual cuál sea", 34, 56, 24, 68), ("Pata", "Da igual cuál sea", 46, 56, 56, 68)], "Sí, 2",
        [("hermosa", "204-205"), ("torrente", "392-393"), ("encyclopedia", "131-133")], "ldr", completa=True),
    "ntc": pieza("NTC (sensor de calor)", "sensores", "Una resistencia que baja con el calor", [
        ("A 25 °C", "La típica mide 10 kΩ. Midan la suya"), ("Si se calienta", "Su resistencia baja"),
        ("Polaridad", "No tiene"), ("Su contraria", "La PTC, que sube con el calor")],
        [("Pata", "Da igual cuál sea", 34, 56, 24, 68), ("Pata", "Da igual cuál sea", 46, 56, 56, 68)], "Sí, 1",
        [("hermosa", "203-204"), ("torrente", "423-428"), ("encyclopedia", "147-151")], "ntc", completa=True),
    "lm35": pieza("LM35 (termómetro)", "sensores", "Convierte grados en voltaje", [
        ("Entrega", "0.01 V por cada °C: a 25 °C son 0.25 V"), ("Voltaje", "De 4 a 30 V; usamos 5 V"),
        ("Se confunde con", "Un transistor: lean lo que dice impreso"), ("Polaridad", "Al revés se calienta y se daña")],
        [("5 V", "Con la cara plana hacia ustedes, la de la izquierda", 30, 56, 20, 68), ("Salida", "Al pin A0", 40, 56, 40, 70),
         ("GND", "La de la derecha", 50, 56, 60, 68)], "Sí, 1", [("torrente", "428-432"), ("hermosa", "353")], dibujo="transistor"),
    "ultrasonido": pieza("Ultrasonido HC-SR04", "sensores", "Mide distancias con el eco", [
        ("Alcance", "De unos 2 cm a 4 m"), ("Voltaje", "5 V"), ("Cuenta", "centímetros = microsegundos del eco ÷ 58"),
        ("Le cuesta ver", "Telas, objetos inclinados o muy pequeños")],
        [("VCC", "5 V"), ("Trig", "El Arduino pide medir"), ("Echo", "Dura lo que tarda el eco en volver"), ("GND", "GND")], "Sí, 1",
        [("torrente", "440-446"), ("encyclopedia", "31-38")]),
    "dht11": pieza("DHT11 (temperatura y humedad)", "sensores", "Envía dos números: grados y humedad", [
        ("Temperatura", "0 a 50 °C, con error de ±2 °C"), ("Humedad", "20 a 80 %, con error de 5 %"),
        ("Voltaje", "3 a 5 V"), ("Paciencia", "Una lectura por segundo como máximo")],
        [("VCC (+)", "5 V"), ("Datos (S)", "Un pin digital"), ("GND (−)", "GND")], "Sí, 1",
        [("torrente", "435"), ("encyclopedia", "119-123")]),
    "sonido": pieza("Sensor de sonido KY-038", "sensores", "Un micrófono con comparador", [
        ("Salida DO", "Sí o no: ¿hay más ruido que el límite?"), ("Salida AO", "Un número que tiembla con el sonido"),
        ("La perilla", "Cambia el límite, como en el taller 3"), ("Trae", "Un comparador LM393")],
        [("AO", "A un pin analógico"), ("G", "GND"), ("+", "5 V"), ("DO", "A un pin digital")], "Sí, 1", [("torrente", "470-475")]),
    "inclinacion": pieza("Sensor de inclinación SW-520D", "sensores", "Un interruptor con una bolita adentro", [
        ("Derecho", "La bolita une las dos patas"), ("Volcado", "La bolita se aleja y se abre"),
        ("Polaridad", "No tiene"), ("Se conecta", "Igual que un botón, con INPUT_PULLUP")],
        [("Pata", "A un pin digital"), ("Pata", "A GND")], "Sí, 1", [("torrente", "452-454"), ("encyclopedia", "55-62")], "interruptor"),
    "agua": pieza("Sensor de agua", "sensores", "El agua une sus líneas de metal", [
        ("Entrega", "Un voltaje que sube con el nivel de agua"), ("Voltaje", "5 V"),
        ("Se gasta", "Se oxida si queda siempre encendido: aliméntenlo solo al medir"), ("Cuidado", "Solo se moja la parte rayada")],
        [("S", "A un pin analógico"), ("+", "5 V, o un pin digital para encenderlo solo al medir"), ("−", "GND")], "Sí, 1",
        [("encyclopedia", "99-104")]),
    "infrarrojo": pieza("Receptor infrarrojo y control", "sensores", "Lee el control remoto", [
        ("Escucha", "Luz infrarroja que parpadea a 38 kHz"), ("Voltaje", "5 V"),
        ("Cada tecla", "Envía un código distinto"), ("No funciona", "A través de paredes")],
        [("S", "A un pin digital"), ("+", "5 V"), ("−", "GND")], "Sí, con su control", [("torrente", "411-423")]),
    "joystick": pieza("Joystick", "sensores", "Dos potenciómetros y un botón", [
        ("En reposo", "Los dos ejes leen cerca de 512"), ("Al mover", "Van de 0 a 1023"),
        ("Botón", "Se aprieta la palanca. Usa INPUT_PULLUP")],
        [("GND", "GND"), ("+5V", "5 V"), ("VRx", "Eje horizontal, a A0"), ("VRy", "Eje vertical, a A1"), ("SW", "Botón, al pin 2")], "Sí, 3",
        [("torrente", "336-338")]),
    "teclado": pieza("Teclado 4x4", "sensores", "16 botones con solo 8 cables", [
        ("Cómo sabe la tecla", "Por el cruce de una fila y una columna"), ("Cables", "4 filas y 4 columnas"),
        ("Polaridad", "No tiene, pero importa el orden")],
        [("1 a 4", "Suelen ser las filas"), ("5 a 8", "Suelen ser las columnas. Comprueben con el multímetro")], "Sí, 1",
        [("torrente", "318-320")]),
    "rfid": pieza("Lector RFID RC522", "sensores", "Lee tarjetas sin tocarlas", [
        ("Voltaje", "3.3 V. Con 5 V se daña"), ("Distancia", "Unos pocos centímetros"), ("Habla con el Arduino", "Por SPI, con varios cables"),
        ("Ojo", "El número de una tarjeta se puede copiar: es para jugar, no para seguridad real")],
        [("3.3V", "Al pin 3.3V, nunca a 5V"), ("GND", "GND"), ("SDA", "Pin 10"), ("SCK", "Pin 13"), ("MOSI", "Pin 11"), ("MISO", "Pin 12"),
         ("RST", "Pin 9"), ("IRQ", "No se usa")], "Sí, 1", [("torrente", "79-83")]),
    "pir": pieza("Sensor de movimiento PIR", "sensores", "Nota cuando se mueve algo caliente", [
        ("Detecta", "Personas o animales que se mueven"), ("No detecta", "A alguien quieto, ni la distancia"),
        ("Voltaje", "5 V"), ("Al encender", "Necesita hasta un minuto para calmarse")],
        [("VCC", "5 V"), ("OUT", "A un pin digital"), ("GND", "GND")], NO_KIT, [("torrente", "454-458"), ("encyclopedia", "25-30")]),
    "reed": pieza("Sensor magnético (reed)", "sensores", "Un interruptor que se cierra con un imán", [
        ("Con imán cerca", "Los más comunes se cierran"), ("Sin imán", "Se abren"), ("Polaridad", "No tiene"),
        ("Cuidado", "Es de vidrio: no doblen las patas pegado al tubo")],
        [("Pata", "A un pin digital"), ("Pata", "A GND")], NO_KIT, [("encyclopedia", "17-18"), ("platt", "162-163")], "interruptor"),
    "acelerometro": pieza("Acelerómetro MPU6050", "sensores", "Siente hacia dónde se mueve y se inclina", [
        ("Mide", "Aceleración y giro en tres direcciones"), ("Habla con el Arduino", "Por I2C, con solo 2 cables"),
        ("Voltaje", "El chip usa 3.3 V; muchas placas aceptan 5 V. Lean la suya"), ("Quieto", "Siente la gravedad: 1 g hacia abajo")],
        [("VCC", "Según la placa"), ("GND", "GND"), ("SCL", "A5"), ("SDA", "A4")], NO_KIT, [("encyclopedia", "69-74"), ("tinyml", "279-289")]),
    # --- Los que actúan ---
    "led": pieza("LED", "actuadores", "Una lucecita con sentido único", [
        ("Polaridad", "Sí: al revés no enciende"), ("Se queda con", "Unos 2 V el rojo; el azul y el blanco, unos 3 V"),
        ("Corriente", "Con 5 a 15 mA se ve bien"), ("Siempre con", "Una resistencia, por ejemplo de 330 Ω")],
        [("Pata larga (+)", "Ánodo: hacia el lado de los 5 V", 34, 54, 24, 66), ("Pata corta (−)", "Cátodo: hacia GND", 46, 48, 58, 62)],
        "Sí, de 5 colores", [("torrente", "34-35"), ("hermosa", "199-202")], "led", completa=True),
    "rgb": pieza("LED RGB", "actuadores", "Tres LED en uno: rojo, verde y azul", [
        ("El nuestro", "Cátodo común: la pata larga va a GND"), ("Resistencias", "Tres, una por color"),
        ("Colores", "Se mezclan cambiando el brillo de cada uno"), ("Pines", "Con ~ (PWM): 11, 10 y 9")],
        [("Rojo", "Con 330 Ω, al pin 11", 30, 50, 14, 58), ("La más larga (−)", "Cátodo común, a GND", 37, 56, 31, 71),
         ("Verde", "Con 330 Ω, al pin 10", 44, 50, 49, 68), ("Azul", "Con 330 Ω, al pin 9", 51, 50, 66, 58)], "Sí; revisen que sea de cátodo común",
        [("torrente", "34-35 y 322-328")], "led", completa=True),
    "buzzer": pieza("Buzzer", "actuadores", "Vibra y hace sonido", [
        ("Activo", "Suena solo con recibir 5 V, siempre igual"), ("Pasivo", "Necesita tone(): puede tocar melodías"),
        ("Polaridad", "Sí, casi siempre viene marcado el +"), ("Cuidado", "El pasivo con 5 V fijos no suena y puede calentarse")],
        [("+", "Al pin 6. Suele ser la pata larga", 32, 56, 20, 66), ("−", "A GND", 48, 56, 60, 66)], "Sí, 2",
        [("torrente", "365-373")], "buzzer", completa=True),
    "servo": pieza("Servomotor SG90", "actuadores", "Gira hasta el ángulo que le pidan", [
        ("Movimiento", "De 0 a 180 grados, y se queda ahí"), ("Voltaje", "5 V"),
        ("Corriente", "Al arrancar pide mucha: puede reiniciar el Arduino"), ("Orden", "Un pulso cada 20 milisegundos: su duración dice el ángulo")],
        [("Naranja o amarillo", "La orden, desde el pin 7", 2, 30, -8, 20), ("Rojo", "5 V", 2, 36, -10, 36), ("Café o negro", "GND", 2, 42, -8, 52)],
        "Sí, 4", [("torrente", "277-279 y 283-287")], "motor", completa=True),
    "motor": pieza("Motor DC", "actuadores", "Gira sin parar", [
        ("Sentido", "Cambia si cruzan los dos cables"), ("Corriente", "Mucha más de la que da un pin"),
        ("Nunca", "Directo a un pin del Arduino"), ("Se maneja con", "Un transistor con diodo, o el chip L293D del kit")],
        [("Cable", "A la salida del transistor o del L293D"), ("Cable", "Igual; si los cruzan, gira al revés")], "Sí, 1",
        [("torrente", "275-277 y 349-357")], "motor"),
    "pasoapaso": pieza("Motor paso a paso 28BYJ-48", "actuadores", "Gira contando pasitos", [
        ("Precisión", "Unos 2000 pasos por vuelta"), ("Voltaje", "5 V"), ("Trae", "Su placa ULN2003, que le da fuerza"),
        ("Comparado con el servo", "Da vueltas completas, pero no sabe en qué ángulo empezó")],
        [("IN1 a IN4", "A cuatro pines digitales"), ("+ y −", "Fuente de 5 V, con GND unido al del Arduino")], "Sí, con su placa",
        [("torrente", "280-291")], "motor"),
    "rele": pieza("Relé SRD-05VDC", "actuadores", "Un interruptor que mueve un imán", [
        ("Bobina", "5 V y unos 70 a 90 mA: un pin no alcanza"), ("Aísla", "La bobina y los contactos no se tocan"),
        ("Suelto necesita", "Transistor y diodo. En módulo ya los trae"), ("Regla de la casa", "Nunca a la corriente de la pared")],
        [("Bobina", "Una de las dos patas que mueven el imán", 22, 12, 2, 6), ("COM", "El común, entre las dos de la bobina", 22, 30, 2, 30),
         ("Bobina", "La otra. No tiene polaridad", 22, 48, 2, 54), ("NO o NC", "Una está abierta hasta que se activa", 58, 12, 78, 6),
         ("NC o NO", "La otra, cerrada hasta entonces. Compruébenlo con el multímetro", 58, 48, 78, 54)],
        "Sí, 1", [("platt", "61-65")], dibujo="rele5", completa=True),
    "lcd": pieza("Pantalla LCD 16x2", "actuadores", "Muestra dos líneas de texto", [
        ("Tamaño", "2 líneas de 16 letras"), ("Voltaje", "5 V"), ("Si no se ve nada", "Ajusten el contraste con un potenciómetro de 10 kΩ"),
        ("Cables", "Muchos: 6 pines del Arduino, o 2 si trae adaptador I2C")],
        [("VSS y VDD", "GND y 5 V"), ("V0", "Contraste: al centro del potenciómetro"), ("RS, E, D4 a D7", "A seis pines digitales"), ("RW", "GND"),
         ("A y K", "Luz de fondo: A con 220 Ω a 5 V, K a GND")], "Sí, 1", [("torrente", "222-230")]),
    "display": pieza("Display de 7 segmentos", "actuadores", "Dibuja números con LED", [
        ("Por dentro", "Siete LED y un punto"), ("Los nuestros", "5161AS (1 cifra) y 5461AS (4 cifras), de cátodo común"),
        ("Resistencias", "Una por segmento, como cualquier LED"), ("El de 4 cifras", "Enciende una por una, tan rápido que parecen todas")],
        [("a, b, c, d, e, f, g y dp", "Un segmento cada una, con su resistencia"), ("Comunes", "A GND")], "Sí, 2", [("torrente", "249-253")]),
    # --- Chips ---
    "transistor": pieza("Transistor 2N2222", "chips", "Un botón que aprieta la electricidad", [
        ("Tipo", "NPN: poca corriente en la base controla mucha entre C y E"), ("Base", "Siempre con una resistencia"),
        ("Se queda con", "Unos 0.7 V entre base y emisor"), ("Para qué", "Mover lo que un pin no puede: motores, relés, buzzers")],
        [("E o C", "PN2222A: es el emisor. P2N2222A: es el colector", 30, 56, 20, 68), ("Base (B)", "El botón. Está al centro en los dos", 40, 56, 40, 70),
         ("C o E", "PN2222A: es el colector. P2N2222A: es el emisor", 50, 56, 60, 68)], "No, hay que comprarlo",
        [("hermosa", "249-250"), ("torrente", "40-42"), ("platt", "87-96")], "transistor", completa=True),
    "lm358": pieza("Chip LM358", "chips", "Compara dos voltajes", [
        ("Trae", "Dos amplificadores iguales; usamos uno"), ("Voltaje", "Funciona con 5 V"),
        ("Su salida", "Sube hasta unos 3.5 V, no hasta 5 V"), ("La muesca", "Marca el lado de las patas 1 y 8")],
        [(n, q, *DIP8[i]) for i, (n, q) in enumerate([
            ("Salida A", "Al LED, con 330 Ω"), ("Entrada − A", "El límite"), ("Entrada + A", "El sensor"), ("GND", "Al riel −"),
            ("Entrada + B", "Del segundo amplificador"), ("Entrada − B", "Del segundo amplificador"), ("Salida B", "Del segundo amplificador"),
            ("VCC", "Al riel + de 5 V")])], "No, hay que comprarlo", [("hermosa", "330-345")], "lm358", dibujo="dip8", completa=True),
    "compuertas": pieza("Compuertas 74HC08 y 74HC32", "chips", "Deciden con sí o no", [
        ("74HC08", "Trae 4 compuertas Y (AND)"), ("74HC32", "Trae 4 compuertas O (OR)"), ("Voltaje", "De 2 a 6 V; usamos 5 V"),
        ("Regla de oro", "Ninguna entrada al aire"), ("La muesca", "Marca el lado de las patas 1 y 14")],
        [("Pata 1 (1A)", "Primera entrada", 14, 7, 2, 4), ("Pata 2 (1B)", "Segunda entrada", 14, 15, 2, 18),
         ("Pata 3 (1Y)", "La respuesta", 14, 23, 2, 32), ("Pata 7 (GND)", "Al riel −", 14, 55, 2, 54),
         ("Pata 14 (VCC)", "Al riel + de 5 V", 66, 7, 78, 7)], "No, hay que comprarlos",
        [("hermosa", "471-475"), ("platt", "186-195")], dibujo="dip14", completa=True),
    "flipflop": pieza("Chip 74HC74 (dos flip-flops D)", "chips", "Recuerda un bit hasta el siguiente pulso", [
        ("Por dentro", "Dos memorias de un bit"), ("Cuándo copia", "Solo cuando el reloj sube de 0 a 1"),
        ("Voltaje", "De 2 a 6 V; usamos 5 V"), ("La muesca", "Marca el lado de las patas 1 y 14")],
        [("Pata 2 (D)", "El dato que va a recordar", 14, 15, 2, 14), ("Pata 3 (CLK)", "El reloj: al subir, copia D", 14, 23, 2, 30),
         ("Pata 5 (Q)", "Lo que recuerda", 14, 39, 2, 46), ("Pata 7 (GND)", "Al riel −", 14, 55, 2, 60),
         ("Pata 14 (VCC)", "Al riel + de 5 V", 66, 7, 78, 7)], "No, hay que comprarlo",
        [("hermosa", "471-476")], dibujo="dip14", completa=True),
    "ne555": pieza("Temporizador NE555", "chips", "Cuenta un tiempo, o parpadea solo", [
        ("Voltaje", "De 4.5 a 16 V; usamos 5 V"), ("El tiempo lo dan", "Resistencias y un capacitor de fuera"),
        ("Dos usos", "Esperar una vez, o encender y apagar sin parar"), ("La muesca", "Marca el lado de las patas 1 y 8")],
        [(n, q, *DIP8[i]) for i, (n, q) in enumerate([
            ("GND", "Al riel −"), ("TRIG", "Dispara cuando baja"), ("OUT", "La salida"), ("RESET", "Al riel + si no se usa"),
            ("CONT", "100 nF a GND"), ("THRES", "Corta cuando sube"), ("DISCH", "Vacía el capacitor"), ("VCC", "Al riel + de 5 V")])],
        "No, hay que comprarlo", [("hermosa", "317-321"), ("platt", "141-150")], dibujo="ne555", completa=True),
    # --- Placas ---
    "arduino": pieza("Arduino UNO", "placas", "Una computadora pequeña que obedece su programa", [
        ("Trabaja a", "5 V"), ("Pines digitales", "14: leen o entregan 0 o 5 V"), ("Con ~ (PWM)", "3, 5, 6, 9, 10 y 11: también dan brillo a medias"),
        ("Analógicos", "A0 a A5: convierten 0-5 V en 0-1023"), ("Cada pin", "Hasta unos 20 mA: un LED sí, un motor no")],
        [("USB", "Energía y programas", 4, 21, -8, 12), ("Pines 0 a 13", "Digitales. El 0 y el 1 los usa el USB: déjenlos libres", 50, 14, 62, -4),
         ("5V, 3.3V y GND", "Energía para el circuito", 30, 45, 24, 64), ("A0 a A5", "Entradas analógicas", 60, 45, 70, 64)], "Sí, 4",
        [("torrente", "85-93")], completa=True),
    "fuente": pieza("Fuente MB102", "placas", "Da 5 V o 3.3 V a la protoboard", [
        ("Entrada", "USB de 5 V, o adaptador de 6.5 a 12 V"), ("Salida", "3.3 V o 5 V: lo decide un puente en cada lado"),
        ("Corriente", "Menos de 700 mA en total"), ("Tiene", "Botón de encendido y luz")],
        [("Entrada", "USB o adaptador", 6, 28, -8, 28), ("Riel +", "Revisen que el puente esté en 5V", 60, 17, 88, 12),
         ("Riel −", "GND", 60, 43, 88, 50)], "Sí, 1", [("torrente", "26-29 y 44-46")], completa=True),
    "esp32cam": pieza("ESP32-CAM", "placas", "Cámara, WiFi y cerebro en una placa", [
        ("Alimentación", "5 V por su pin 5V, con fuente estable"), ("Sus pines", "Son de 3.3 V: nunca les den 5 V"),
        ("No trae USB", "Necesita la base ESP32-CAM-MB o un adaptador"), ("Privacidad", "Con su clave, y desconectada al terminar")],
        [("5V y GND", "Energía"), ("U0T", "Envía datos: al pin 0 del UNO"), ("U0R", "Recibe datos. Nunca al pin 1 del UNO"),
         ("IO0", "A GND solo para cargar el programa")], "Sí, 1; falta la base"),
    # --- Herramientas ---
    "multimetro": pieza("Multímetro", "herramientas", "Mide lo que no se ve", [
        ("Voltaje", "En paralelo: tocando dos puntos, con el circuito encendido"), ("Corriente", "En serie: abriendo el circuito"),
        ("Resistencia", "Con el circuito apagado y la pieza suelta"), ("Continuidad", "Pita si dos puntos están unidos")],
        [("Pantalla", "El número y su unidad", 40, 16, 78, 8), ("Perilla", "Elige qué medir, antes de tocar el circuito", 40, 36, 82, 32),
         ("COM", "Siempre la punta negra", 31, 51, 6, 56), ("VΩmA", "La punta roja. Lean el enchufe: para corrientes grandes cambia", 49, 51, 74, 60)],
        "No, hay que comprarlo", [("hermosa", "25-33"), ("torrente", "57-60")], completa=True),
}


def tiene_ficha(clave):
    return clave if clave in COMPONENTES else None


def enlace(clave, contenido, attrs=""):
    """Envuelve algo en el enlace a su ficha; si la pieza no tiene, lo deja igual."""
    return f'<a href="../componentes/{clave}.html"{attrs}>{contenido}</a>' if tiene_ficha(clave) else contenido


def dibujo_de(clave):
    c = COMPONENTES[clave]
    propios = {"dip8": _dip8, "dip14": _dip14, "ne555": lambda: _dip8("NE555"), "rele5": _rele_debajo}
    return propios[c["dibujo"]]() if c["dibujo"] in propios else ICONOS[c["dibujo"] or clave]


def mini(clave):
    return f'<svg class="icono" viewBox="0 0 80 60" aria-hidden="true">{dibujo_de(clave)}</svg>'


def ficha(clave):
    """Dibujo con las patas numeradas, símbolo, tabla de patas y características."""
    c = COMPONENTES[clave]
    marcas, filas = [], []
    for i, (que, para, *lugar) in enumerate(c["patas"], 1):
        numero = ""
        if lugar:
            x, y, mx, my = lugar
            marcas.append(f'<path d="M{x} {y}L{mx} {my}" stroke="var(--mas)" stroke-width="1.2"/><circle cx="{x}" cy="{y}" r="1.6" fill="var(--mas)"/>'
                          f'<circle cx="{mx}" cy="{my}" r="6.5" class="f-marca"/><text x="{mx}" y="{my + 3}" class="f-num" text-anchor="middle">{i}</text>')
            numero = f'<span class="f-n">{i}</span> '
        filas.append(f"<tr><th scope=\"row\">{numero}{html.escape(que)}</th><td>{html.escape(para)}</td></tr>")
    simbolo = (f'<figure><svg viewBox="0 -8 120 76" role="img"><title>Símbolo: {c["nombre"]}</title>{SIMBOLOS[c["simbolo"]]}</svg>'
               "<figcaption>Su símbolo en los planos</figcaption></figure>" if c["simbolo"] else "")
    rasgos = "".join(f"<div><dt>{html.escape(a)}</dt><dd>{html.escape(b)}</dd></div>" for a, b in [*c["rasgos"], ("¿La tenemos?", c["kit"])])
    return (f'<div class="ficha"><div class="f-dibujos"><figure><svg viewBox="-20 -14 120 94" role="img"><title>{c["nombre"]}, con sus partes numeradas</title>'
            f'{dibujo_de(clave)}{"".join(marcas)}</svg></figure>{simbolo}</div>'
            f'<table class="f-patas"><tbody>{"".join(filas)}</tbody></table><dl class="rasgos">{rasgos}</dl></div>')
