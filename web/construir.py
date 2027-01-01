"""Convierte las guías .md en la página web de docs/.

    uv run --group web python web/construir.py
    python3 -m http.server 8000 --bind 127.0.0.1 --directory docs    (para verla)
"""

import hashlib
import html
import re
import shutil
import sys
from pathlib import Path

from markdown_it import MarkdownIt

from circuitos import CIRCUITOS, lista_de_piezas, paso_a_paso
from componentes import COMPONENTES, FAMILIAS, LIBROS, citar, enlace, ficha, mini, tiene_ficha
from dibujos import icono

RAIZ = Path(__file__).resolve().parent.parent
WEB = RAIZ / "web"
DOCS = RAIZ / "docs"
REPO = "https://github.com/BryanEstrada003/laboratorio-robotica-ia"
SITIO = "https://bryanestrada003.github.io/laboratorio-robotica-ia/"
NOMBRE = "Laboratorio de robótica + IA"

# carpeta, semana, título corto, qué hace, dónde corre la IA, demo
PROYECTOS = [
    ("00-inventario", "Antes de empezar", "Inventario", "Descubrir qué trae el kit", "", None),
    ("01-alarma-ventana", "Semana 1", "Alarma de ventana", "Suena si alguien abre la ventana", "Sin IA", None),
    ("02-robot-que-te-sigue", "Semana 2", "Robot que te sigue", "La cabeza gira hacia tu cara", "IA en la PC", "cara"),
    ("03-piedra-papel-tijera", "Semana 3", "Piedra, papel o tijera", "Entrena una IA y juega contra ella", "IA en la PC", "manos"),
    ("04-varita-magica", "Semana 4", "Varita mágica", "Cada gesto lanza un hechizo", "IA en el Arduino", None),
    ("05-reciclaje", "Semana 5", "Clasificador de reciclaje", "Reconoce objetos y los separa", "IA en la ESP32-CAM", None),
    ("06-robot-asistente", "Semana 6", "Robot asistente", "Entiende órdenes escritas", "LLM en la PC", "robot"),
]
DEMOS = {
    "cara": ("Sigue tu cara", "Muévete frente a la cámara y el robot te sigue."),
    "manos": ("Piedra, papel o tijera", "Enséñale tus gestos y juega contra él."),
    "robot": ("Panel del robot", "Colores, giros y sonidos. Funciona sin cámara."),
}
# número, carpeta (None = todavía no escrita), título, proyecto, práctica, qué leer en Hermosa (página impresa)
LECCIONES = [
    (1, "01-ohm", "Voltaje, corriente y resistencia", "01-alarma-ventana", "Ohm y Kirchhoff", [("hermosa", "25-46 y 81-103"), ("torrente", "1-17 y 57-60")]),
    (2, "02-entradas", "Entradas digitales y pull-up", "01-alarma-ventana", "Botón con y sin resistencia", [("hermosa", "448"), ("torrente", "16-17 y 303-310")]),
    (3, "03-potencia", "Potencia, PWM y servos", "02-robot-que-te-sigue", "Potenciómetro y brillo", [("hermosa", "54-55"), ("torrente", "277-279 y 320-324")]),
    (4, "04-sensores", "Sensores: del mundo a un número", "03-piedra-papel-tijera", "Divisor con LDR y NTC", [("hermosa", "203-205"), ("torrente", "392-395 y 423-425")]),
    (5, "05-logica", "Binario y compuertas", "04-varita-magica", "Marcha y paro con memoria", [("hermosa", "471-475"), ("platt", "186-195")]),
    (6, "06-diodos", "Diodos y LED", "05-reciclaje", "Diodo al derecho y al revés", [("hermosa", "199-202"), ("torrente", "34-36")]),
    (7, "07-transistor", "Transistor y relé", "05-reciclaje", "El Arduino mueve una carga", [("hermosa", "232-250"), ("torrente", "40-42"), ("platt", "61-65")]),
    (8, "08-capacitores", "Capacitores y fuentes", "06-robot-asistente", "Carga RC y fuente simulada", [("hermosa", "104-112 y 208-211"), ("torrente", "36-39"), ("platt", "79-86")]),
    (9, "09-555", "555, amplificador operacional y filtros", None, "Parpadeo y filtro", [("hermosa", "317-321"), ("platt", "141-150")]),
]
# Talleres sin Arduino (o donde se decide si hace falta): número, carpeta, título, proyecto, idea nueva, páginas
TALLERES = [
    (1, "t1-ventana", "La ventana que avisa, sin programar", "01-alarma-ventana", "Circuito abierto y cerrado", [("hermosa", "454-455"), ("torrente", "42-44")]),
    (2, "t2-luz-noche", "Luz de noche", "02-robot-que-te-sigue", "El transistor como botón eléctrico", [("hermosa", "204-205 y 249-250"), ("torrente", "33 y 40-42")]),
    (3, "t3-incendio", "Alarma de incendio en una maqueta", "03-piedra-papel-tijera", "Comparar con un límite", [("hermosa", "203-204, 340 y 354"), ("torrente", "423-428")]),
    (4, "t4-compuertas", "Sin falsas alarmas: compuertas", "04-varita-magica", "Y, O, NO y tabla de verdad", [("hermosa", "471-476"), ("platt", "186-195")]),
    (5, None, "Regadera autónoma", "05-reciclaje", "Mover una carga y esperar", [("hermosa", "323-325"), ("platt", "141-150")]),
    (6, "t6-semaforo", "Semáforo: ¿compuertas o Arduino?", "06-robot-asistente", "Contar y decidir sin programa", [("hermosa", "317-321 y 471-476")]),
    (7, None, "Dos Arduinos que conversan", None, "Un mensaje y un acuerdo", [("hermosa", "465-468")]),
    (8, None, "La maqueta en el celular", None, "Red local con ESP32", []),
]
# Dibujos de cada lección y taller en la ruta.
DIBUJOS = {
    "leccion": [("resistencia", "multimetro"), ("boton",), ("servo", "potenciometro"), ("ldr", "ntc"), ("chip",),
                ("diodo", "led"), ("transistor", "rele"), ("capacitor",), ("chip", "capacitor")],
    "taller": [("aluminio", "led"), ("ldr", "transistor"), ("ntc", "potenciometro"), ("chip", "buzzer"), ("humedad", "bomba"),
               ("led", "chip"), ("arduino", "jumpers"), ("esp32",)],
}
# Los nueve escalones: nombre y dibujo.
ESCALONES = [("Sin electrónica", "carton"), ("Interruptor y LED", "led"), ("Sensor y transistor", "transistor"),
             ("Comparador", "potenciometro"), ("Compuertas", "chip"), ("Temporizador 555", "capacitor"),
             ("Arduino", "arduino"), ("Placas que conversan", "jumpers"), ("ESP32 e internet de las cosas", "esp32")]
REQUISITOS = [("avisar", "Encender una luz si algo se abre o se cierra"), ("medir", "Medir luz, calor o humedad"),
              ("limite", "Reaccionar en un punto exacto y ajustable"), ("combinar", "Juntar varias condiciones de sí o no"),
              ("esperar", "Esperar un tiempo fijo"), ("cambiar", "Contar, o cambiar las reglas seguido"),
              ("numeros", "Mostrar números o mover un servo"), ("repartir", "Repartir el trabajo entre dos placas"),
              ("lejos", "Verlo o recibir avisos lejos")]
# Dibujo de cada proyecto y de cada fila del inventario y de las compras.
ESCENAS = {"00-inventario": ("protoboard", "jumpers"), "01-alarma-ventana": ("aluminio", "buzzer"),
           "02-robot-que-te-sigue": ("esp32cam", "servo"), "03-piedra-papel-tijera": ("arduino", "servo"),
           "04-varita-magica": ("joystick", "rgb"), "05-reciclaje": ("esp32cam", "carton"),
           "06-robot-asistente": ("arduino", "rgb")}
INVENTARIO = {
    "Arduino UNO": "arduino", "Protoboard": "protoboard", "LED RGB": "rgb", "Resistencias": "resistencia",
    "Buzzer": "buzzer", "Botón": "boton", "Servomotor": "servo", "Joystick": "joystick", "ESP32-CAM": "esp32cam",
    "Cartón": "carton", "Dos \"ojos\"": "ultrasonido", "Cúpula": "pir", "Cajita azul o blanca": "dht11",
    "Tubito": "reed", "Placa con un chip": "acelerometro", "Placa azul grande": "rfid", "Pantalla": "lcd",
    "Teclado": "teclado", "Caja azul": "rele",
}
COMPRAS = {
    "Multímetro": "multimetro", "Transistor": "transistor", "LM358": "lm358", "Compuertas": "chip", "Temporizador": "chip", "Diodos": "diodo", "Chip 74HC74": "chip",
    "Capacitores": "capacitor", "Sensor de humedad": "humedad", "Bomba": "bomba", "ESP32 DevKit": "esp32", "Base USB": "esp32cam",
}
MODELOS = ("blaze_face_short_range.tflite", "hand_landmarker.task")

plantilla = (WEB / "plantilla.html").read_text(encoding="utf-8")
md = MarkdownIt("commonmark", {"html": False, "linkify": False, "breaks": True}).enable("table")


def escribir(destino, titulo, descripcion, contenido, scripts=""):
    raiz = "../" * (len(Path(destino).parts) - 1)
    pagina = plantilla
    for clave, valor in {
        "titulo": html.escape(titulo), "descripcion": html.escape(descripcion), "repo": REPO,
        "sitio": SITIO, "url": SITIO + ("" if destino == "index.html" else destino),
        "scripts": scripts.replace("{{raiz}}", raiz), "contenido": contenido, "raiz": raiz,
    }.items():
        pagina = pagina.replace("{{" + clave + "}}", valor)
    archivo = DOCS / destino
    archivo.parent.mkdir(parents=True, exist_ok=True)
    archivo.write_text(pagina, encoding="utf-8")


def simulador_ohm():
    def opciones(elegida):
        valores = (220, 330, 1000, 4700, 10000, 39000)
        return "".join(f'<option value="{v}"{" selected" if v == elegida else ""}>'
                       f'{f"{v / 1000:g} kΩ" if v >= 1000 else f"{v} Ω"}</option>' for v in valores)
    selectores = "".join(f'<label>R{i} <select>{opciones(v)}</select></label>'
                         for i, v in enumerate((1000, 4700, 39000), 1))
    return f"""<div class="simulador" id="sim-ohm">
<noscript><p>El simulador necesita JavaScript. A 5 V con 1 kΩ, 4.7 kΩ y 39 kΩ: en paralelo la fuente entrega 6.19 mA; en serie, 0.112 mA.</p></noscript>
<div class="sim-controles" hidden>
<label class="campo">Voltaje de la fuente: <strong id="ohm-v-texto"></strong>
<input type="range" id="ohm-v" min="0" max="12" step="0.5" value="5"></label>
<div class="selectores">{selectores}</div>
<fieldset><legend>Conexión</legend>
<label><input type="radio" name="modo" value="paralelo" checked> Paralelo</label>
<label><input type="radio" name="modo" value="serie"> Serie</label></fieldset>
<p class="esquema" data-modo="paralelo">{esquema(False)}</p>
<p class="esquema" data-modo="serie" hidden>{esquema(True)}</p>
<div class="tabla"><table><thead><tr><th>Pieza</th><th>Voltaje</th><th>Corriente</th><th>Potencia</th></tr></thead>
<tbody id="ohm-tabla"></tbody></table></div>
<div aria-live="polite"><p class="lectura" id="ohm-total"></p><p id="ohm-corrientes"></p><p id="ohm-voltajes"></p></div>
</div></div>"""


def esquema(serie):
    """Diagrama de las tres resistencias, con los símbolos habituales."""
    def r(x, y, n, vertical=False):
        if vertical:
            return (f'<rect x="{x - 9}" y="{y - 22}" width="18" height="44" class="e-r"/>'
                    f'<text x="{x + 14}" y="{y + 5}">R{n}</text>')
        return f'<rect x="{x - 22}" y="{y - 9}" width="44" height="18" class="e-r"/><text x="{x - 8}" y="{y - 15}">R{n}</text>'
    fuente = '<circle cx="30" cy="70" r="18" class="e-r"/><text x="30" y="75" text-anchor="middle">V</text>'
    if serie:
        cables = "M30 52V30H340V110H30V88"
        piezas = r(105, 30, 1) + r(185, 30, 2) + r(265, 30, 3)
    else:
        cables = "M30 52V20H290M30 88V120H290M110 20V120M200 20V120M290 20V120"
        piezas = r(110, 70, 1, True) + r(200, 70, 2, True) + r(290, 70, 3, True)
    nombre = "serie" if serie else "paralelo"
    return (f'<svg viewBox="0 0 370 140" role="img"><title>Circuito en {nombre}</title>'
            f'<path d="{cables}" class="e-cable"/>{fuente}{piezas}</svg>')


def simulador_alarma():
    estados = (("DESARMADA", "Luz verde. Un toque corto, con la ventana cerrada, la arma."),
               ("SALIENDO", "Azul parpadeando durante 10 segundos."),
               ("ARMADA", "Azul fijo. Si la ventana se abre, pasa a AVISO."),
               ("AVISO", "Amarillo y pitidos durante 5 segundos. Cerrar la ventana ya no la detiene."),
               ("SONANDO", "Rojo parpadeando y sirena. La sirena calla a los 3 minutos."))
    lista = "".join(f'<li data-estado="{e}"><strong>{e}</strong> {d}</li>' for e, d in estados)
    return f"""<div class="simulador" id="sim-alarma">
<div class="sim-controles" hidden>
<div class="alarma-panel"><span class="luz" id="al-luz" aria-hidden="true"></span>
<div aria-live="polite"><p class="mensaje" id="al-estado"></p><p id="al-texto"></p><p id="al-pin"></p><p class="estado" id="al-mensaje"></p></div></div>
<div class="acciones"><button type="button" id="al-corto">Toque corto (armar)</button>
<button type="button" id="al-largo">Mantener 2 segundos (desarmar)</button>
<button type="button" id="al-ventana">Abrir la ventana</button></div></div>
<ol class="estados">{lista}</ol>
<p class="estado">En cualquier estado, mantener el botón 2 segundos vuelve a DESARMADA.</p></div>"""


def simulador_escalera():
    casillas = "".join(f'<li><label><input type="checkbox" value="{clave}"><span>{texto}</span></label></li>' for clave, texto in REQUISITOS)
    escalones = "".join(f'<li data-nivel="{n}" style="--n:{n}"><span class="numero">{n}</span>{icono(dibujo)}<strong>{nombre}</strong></li>'
                        for n, (nombre, dibujo) in enumerate(ESCALONES))
    return f"""<div class="simulador" id="sim-escalera">
<div class="sim-controles" hidden><p><strong>Nuestro proyecto necesita…</strong></p>
<ul class="requisitos">{casillas}</ul><button type="button" id="es-borrar">Borrar marcas</button>
<div aria-live="polite"><p class="mensaje" id="es-nivel"></p><p class="lectura" id="es-arduino"></p><p id="es-porque"></p><p class="estado" id="es-nota"></p></div></div>
<ol class="escalera">{escalones}</ol></div>"""


def simulador_umbral():
    def control(clave, texto, minimo, maximo, inicial):
        return (f'<label class="campo">{texto}: <strong id="um-{clave}-texto"></strong>'
                f'<input type="range" id="um-{clave}" min="{minimo}" max="{maximo}" step="0.1" value="{inicial}"></label>')
    return f"""<div class="simulador" id="sim-umbral">
<noscript><p>El simulador necesita JavaScript. Con el límite en 35 °C y sin separación, una temperatura que tiembla hace parpadear el LED; con 2 °C de separación, enciende y apaga una sola vez.</p></noscript>
<div class="sim-controles" hidden>
<div class="alarma-panel"><span class="luz" id="um-luz" aria-hidden="true"></span>
<div aria-live="polite"><p class="mensaje" id="um-estado"></p><p id="um-porque"></p></div></div>
{control("t", "Temperatura de la NTC", 20, 50, 28)}{control("limite", "Límite (la perilla)", 25, 45, 35)}{control("h", "Separación entre encender y apagar", 0, 3, 0)}
<h3>Una medición real, que tiembla</h3>
<svg class="grafico" id="um-grafico" viewBox="0 0 600 240" role="img"></svg>
<p class="lectura" id="um-cambios"></p></div></div>"""


SIMULADORES = {"ohm": simulador_ohm, "alarma": simulador_alarma, "escalera": simulador_escalera, "umbral": simulador_umbral}


def bloques(cuerpo):
    """Cambia los bloques ```piezas, ```circuito, ```simulador, ```respuesta, ````profundizar, ```ficha y ```pieza."""
    def cambiar(m):
        tipo, texto = m[1], html.unescape(m[2]).strip()
        if tipo == "respuesta":
            return f'<details class="respuesta"><summary>Ver respuesta</summary>{md.render(texto)}</details>\n'
        if tipo == "profundizar":
            return f'<details class="profundizar"><summary>Para profundizar</summary>{md.render(texto)}</details>\n'
        validos = SIMULADORES if tipo == "simulador" else COMPONENTES if tipo in ("ficha", "pieza") else CIRCUITOS
        if texto not in validos:
            sys.exit(f"Bloque {tipo}: no existe '{texto}'. Opciones: {', '.join(validos)}")
        if tipo == "ficha":
            return ficha(texto)
        if tipo == "pieza":
            return (f'<div class="simulador" data-pieza="{texto}"><p>Este control necesita JavaScript. '
                    "Las características de arriba dicen lo mismo con palabras.</p></div>")
        if tipo == "piezas":
            return lista_de_piezas(texto)
        if tipo == "circuito":
            return paso_a_paso(texto, md.renderInline)
        return SIMULADORES[texto]()

    patron = r'<pre><code class="language-(piezas|circuito|simulador|respuesta|profundizar|ficha|pieza)">(.*?)</code></pre>\n?'
    return re.sub(patron, cambiar, cuerpo, flags=re.S)


def guiones_de(cuerpo):
    nombres = [n for n, marca in (("pasos", "data-armado"), ("simuladores", 'id="sim-'), ("piezas", "data-pieza"),
                                 ("componentes", "../componentes/")) if marca in cuerpo]
    return "\n".join(f'<script type="module" src="{{{{raiz}}}}estatico/{n}.js"></script>' for n in nombres)


def destino_de(enlace, origen):
    """Cambia un enlace a un .md por el de su página (o al archivo en GitHub)."""
    if re.match(r"[a-z]+:|#", enlace):
        return enlace
    ruta, _, ancla = enlace.partition("#")
    ruta = (origen.parent / ruta).resolve().relative_to(RAIZ)
    if ruta.name == "guia.md":
        nuevo = f"../guias/{ruta.parent.name}.html"
    elif ruta.name == "leccion.md":
        nuevo = f"../estudio/{ruta.parent.name}.html"
    elif ruta.parent.name == "componentes":
        nuevo = f"../componentes/{ruta.stem}.html"
    elif ruta.parent.name == "estudio":
        nuevo = f"../estudio/{ruta.stem}.html"
    elif ruta.name == "banco-de-ideas.md":
        nuevo = "../guias/banco-de-ideas.html"
    else:
        nuevo = f"{REPO}/blob/main/{ruta.as_posix()}"
    return nuevo + (f"#{ancla}" if ancla else "")


def convertir(origen, nombre):
    """Devuelve (título, HTML, claves de las casillas)."""
    texto = origen.read_text(encoding="utf-8")
    titulo = re.search(r"^# (.+)$", texto, re.M).group(1)
    cuerpo = bloques(md.render(texto))
    cuerpo = re.sub(r'href="([^"]+)"', lambda m: f'href="{html.escape(destino_de(html.unescape(m[1]), origen))}"', cuerpo)
    cuerpo = cuerpo.replace("<table>", '<div class="tabla"><table>').replace("</table>", "</table></div>")
    claves = []

    def casilla(m):
        # La clave depende del texto: agregar otra casilla no desordena las marcas.
        clave = f"{nombre}:{hashlib.sha256(m[1].encode()).hexdigest()[:8]}"
        claves.append(clave)
        return (f'<li class="casilla"><label><input type="checkbox" data-casilla="{clave}">'
                f"<span>{m[1]}</span></label></li>")

    cuerpo = re.sub(r"<li>\[ \] (.*?)</li>", casilla, cuerpo, flags=re.S)
    return titulo, cuerpo, claves


def codigo_de(carpeta):
    archivos = [a for patron in ("*.ino", "*.h", "*.py") for a in sorted((RAIZ / carpeta).rglob(patron))]
    if carpeta == "02-robot-que-te-sigue":
        archivos += [RAIZ / "comun/robot_base/robot_base.ino", RAIZ / "comun/robot.py", RAIZ / "comun/camara.py",
                     RAIZ / "comun/camara_wifi/camara_wifi.ino", RAIZ / "comun/camara_wifi/secretos.ejemplo.h"]
    archivos = [a for a in archivos if a.name != "secretos.h" and "__pycache__" not in a.parts]
    if not archivos:
        return ""
    partes = [f"<details><summary>{html.escape(a.relative_to(RAIZ).as_posix())}</summary>"
              f"<pre><code>{html.escape(a.read_text(encoding='utf-8'))}</code></pre></details>" for a in archivos]
    return "<h2>Código de este proyecto</h2>\n" + "\n".join(partes)


def paso(tipo, titulo, url, dibujos, nota="", clave=None):
    """Un paso de la ruta. Sin url = todavía no está escrito."""
    return {"tipo": tipo, "titulo": titulo, "url": url, "dibujos": dibujos, "nota": nota, "clave": clave}


def armar_ruta():
    """Semanas en orden. En cada una: primero la lección, después el taller y al final el proyecto."""
    ruta = [{"id": "semana-0", "nombre": "Antes de empezar", "que": "Miren qué piezas tienen y aprendan a elegir", "pasos": [
        paso("Prepara", "Inventario del kit", "guias/00-inventario.html", ESCENAS["00-inventario"], clave="00-inventario"),
        paso("Piensa", "¿Necesito un Arduino para esto?", "estudio/escalera.html", ("led", "arduino"), clave="escalera")]}]
    for i, (carpeta, semana, corto, que_hace, donde, _) in enumerate(PROYECTOS[1:], 1):
        pasos = [paso("Aprende", f"Lección {n}: {t}", d and f"estudio/{d}.html", DIBUJOS["leccion"][n - 1], clave=d)
                 for n, d, t, p, _, _ in LECCIONES if p == carpeta]
        pasos += [paso("Practica", f"Taller {n}: {t}", d and f"estudio/{d}.html", DIBUJOS["taller"][n - 1], por_comprar(d), d)
                  for n, d, t, p, _, _ in TALLERES if p == carpeta]
        pasos.append(paso("Construye", f"Proyecto: {corto}", f"guias/{carpeta}.html", ESCENAS[carpeta], donde, carpeta))
        ruta.append({"id": f"semana-{i}", "nombre": f"{semana}: {corto}", "que": que_hace, "pasos": pasos})
    extra = [paso("Aprende", f"Lección {n}: {t}", f"estudio/{d}.html", DIBUJOS["leccion"][n - 1], clave=d)
             for n, d, t, p, _, _ in LECCIONES if d and not p]
    if extra:
        ruta.append({"id": "para-seguir", "nombre": "Para seguir: después de la semana 6", "que": "Lecciones sin proyecto propio", "pasos": extra})
    return ruta


def por_comprar(circuito):
    """Lo que un taller necesita y no viene en el kit ni se encuentra en casa."""
    piezas = CIRCUITOS[circuito]["piezas"].values() if circuito else ()
    faltan = [p["nombre"] for p in piezas if not p["kit"] and p["tipo"] != "aluminio"]
    return f"Hay que comprar: {', '.join(faltan)}" if faltan else ""


RUTA = armar_ruta()
LISTOS = [(s, p) for s in RUTA for p in s["pasos"] if p["url"]]  # los pasos que ya se pueden abrir, en orden


def barra(url):
    """Arriba de cada página: la semana y sus pasos, con el actual marcado."""
    for s in RUTA:
        if not any(p["url"] == url for p in s["pasos"]):
            continue
        tipos = {}
        for p in s["pasos"]:
            tipos.setdefault(p["tipo"], []).append(p)
        items = []
        for n, (tipo, pasos) in enumerate(tipos.items(), 1):
            texto = f'<span class="n">{n}</span> {tipo}'
            listos = [p for p in pasos if p["url"]]
            if any(p["url"] == url for p in pasos):
                items.append(f'<li class="{tipo.lower()}" aria-current="step">{texto}</li>')
            elif listos:
                items.append(f'<li class="{tipo.lower()}"><a href="../{listos[0]["url"]}">{texto}</a></li>')
            else:
                items.append(f'<li class="futura">{texto} (pronto)</li>')
        return (f'<nav class="camino" aria-label="Pasos de la semana"><a href="../index.html#{s["id"]}">{s["nombre"]}</a>'
                f'<ol>{"".join(items)}</ol></nav>\n')
    return ""


def pie(url):
    """Abajo de cada página: un solo botón principal, el siguiente paso."""
    urls = [p["url"] for _, p in LISTOS]
    if url not in urls:
        return '<nav class="siguiente" aria-label="Continuar"><a class="boton principal" href="../index.html#ruta">Volver a la ruta</a></nav>'
    i = urls.index(url)
    if i + 1 < len(urls):
        sem, sig = LISTOS[i + 1]
        cambio = f'{sem["nombre"].split(":")[0]}. ' if sem is not LISTOS[i][0] else ""
        boton = f'<a class="boton principal" href="../{sig["url"]}">Siguiente: {cambio}{sig["titulo"]}</a>'
    else:
        boton = '<a class="boton principal" href="../guias/banco-de-ideas.html">Siguiente: más ideas</a>'
    antes = f'<a href="../{urls[i - 1]}">Anterior: {LISTOS[i - 1][1]["titulo"]}</a>' if i else ""
    return f'<nav class="siguiente" aria-label="Continuar">{boton}<span>{antes}<a href="../index.html#{LISTOS[i][0]["id"]}">Ver la ruta</a></span></nav>'


def construir_guias():
    casillas = {}
    for carpeta, _, corto, que_hace, _, demo in PROYECTOS:
        titulo, cuerpo, casillas[carpeta] = convertir(RAIZ / carpeta / "guia.md", carpeta)
        if carpeta == "00-inventario":
            cuerpo = dibujar_filas(cuerpo, INVENTARIO)
        if demo:
            aviso = (f'</h1>\n<p><a class="boton principal" href="../demos/{demo}.html">'
                     f"Probar la demo en el navegador</a></p>")
            cuerpo = cuerpo.replace("</h1>", aviso, 1)
        url = f"guias/{carpeta}.html"
        escribir(f"guias/{carpeta}.html", f"{corto} | {NOMBRE}", que_hace,
                 f'<article class="guia">\n{barra(url)}{cuerpo}\n{codigo_de(carpeta)}\n{pie(url)}\n</article>', guiones_de(cuerpo))
    titulo, cuerpo, _ = convertir(RAIZ / "banco-de-ideas.md", "banco-de-ideas")
    escribir("guias/banco-de-ideas.html", f"{titulo} | {NOMBRE}", "Diez proyectos más para seguir",
             f'<article class="guia">\n{cuerpo}\n{pie("guias/banco-de-ideas.html")}\n</article>')
    return casillas


def dibujar_filas(cuerpo, dibujos):
    """Pone el dibujo de la pieza, con el enlace a su ficha, en la primera celda de cada fila de las tablas."""
    def fila(m):
        for comienzo, clave in dibujos.items():
            if html.unescape(m[1]).startswith(comienzo):
                dibujo = mini(clave) if tiene_ficha(clave) else icono(clave)
                return f'<tr>\n<td><span class="pieza-fila">{enlace(clave, f"{dibujo}<span>{m[1]}</span>")}</span></td>'
        sys.exit(f"Falta el dibujo de '{m[1]}' en INVENTARIO o COMPRAS")
    return re.sub(r"<tr>\n<td>(.*?)</td>", fila, cuerpo)


def construir_estudio():
    """Escribe lecciones, talleres, la escalera, las compras y el índice. Devuelve las casillas de cada una."""
    casillas = {}

    def pagina(archivo, nombre, clave, titulo, descripcion, dibujos=None):
        url = f"estudio/{nombre}.html"
        _, cuerpo, casillas[nombre] = convertir(RAIZ / "estudio" / archivo, clave)
        if dibujos:
            cuerpo = dibujar_filas(cuerpo, dibujos)
        escribir(url, f"{titulo} | {NOMBRE}", descripcion,
                 f'<article class="guia leccion">\n{barra(url)}{cuerpo}\n{pie(url)}\n</article>', guiones_de(cuerpo))

    for n, carpeta, titulo, *_ in LECCIONES:
        if carpeta:
            pagina(f"{carpeta}/leccion.md", carpeta, f"estudio-{carpeta}", titulo, f"Lección {n}: {titulo}")
    for n, carpeta, titulo, *_ in TALLERES:
        if carpeta:
            pagina(f"{carpeta}/leccion.md", carpeta, f"taller-{carpeta}", titulo, f"Taller {n}: {titulo}")
    pagina("escalera.md", "escalera", "estudio-escalera", "¿Necesito un Arduino para esto?",
           "Elijan la solución más simple que resuelva el problema")
    pagina("compras.md", "compras", "estudio-compras", "Qué comprar y para qué", "Qué piezas faltan, cuántas y para qué", COMPRAS)

    semanas = {p[0]: p[1] for p in PROYECTOS}

    def filas(lista):
        return "".join(
            f'<tr><td>{semanas.get(proyecto, "Extra")}</td><td>'
            + (f'<a href="{carpeta}.html">{n}. {titulo}</a>' if carpeta else f'{n}. {titulo} <span class="pronto">(en preparación)</span>')
            + f"</td><td>{idea}</td><td>{citar(paginas)}</td></tr>" for n, carpeta, titulo, proyecto, idea, paginas in lista)

    def tabla(columna, lista):
        return (f'<div class="tabla"><table><thead><tr><th>Cuándo</th><th>Tema</th><th>{columna}</th><th>Páginas de los libros</th></tr></thead>'
                f"<tbody>{filas(lista)}</tbody></table></div>")

    libros = "".join(f"<li>{cita} {aviso}</li>" for _, cita, aviso in LIBROS.values())
    escribir("estudio/index.html", f"Índice de temas | {NOMBRE}", "Todas las lecciones y talleres, para buscar un tema",
             f"""<article class="guia indice"><h1>Índice de temas</h1>
<p>Esta página sirve para <strong>buscar</strong> un tema. Si quieren saber qué hacer ahora, sigan la ruta: ahí está todo en orden.</p>
<p><a class="boton principal" href="../index.html#ruta">Ir a la ruta</a></p>
<h2>Lecciones: aprender la idea</h2>
{tabla("Práctica", LECCIONES)}
<h2>Talleres: practicar y descubrir</h2>
{tabla("Idea nueva", TALLERES)}
<h2>Los libros</h2>
<ul>{libros}</ul>
<h2>También</h2>
<ul><li><a href="../componentes/index.html">Componentes, pieza por pieza</a></li><li><a href="escalera.html">¿Necesito un Arduino para esto?</a></li><li><a href="compras.html">Qué comprar y para qué</a></li></ul></article>""")
    return casillas


def construir_componentes():
    """La galería y una ficha por pieza. Va después de las guías: de ahí salen las páginas donde se usa cada una."""
    paginas = [(p["titulo"], p["url"], (DOCS / p["url"]).read_text(encoding="utf-8")) for _, p in LISTOS if p["clave"] != "00-inventario"]
    for clave, c in COMPONENTES.items():
        _, cuerpo, _ = convertir(RAIZ / "estudio/componentes" / f"{clave}.md", f"componente-{clave}")
        resumen, fin, resto = cuerpo.partition("</dl></div>")
        usos = "".join(f'<li><a href="../{url}">{titulo}</a></li>' for titulo, url, texto in paginas if f"../componentes/{clave}.html" in texto)
        usos = f"<ul>{usos}</ul>" if usos else "<p>Todavía en ningún paso de la ruta. Sirve para inventar proyectos propios.</p>"
        compra = '<p><a href="../estudio/compras.html">Ver la lista de compras</a></p>' if c["kit"].startswith("No, ") else ""
        lecturas = f"<h2>Lean en los libros</h2>\n<p>{citar(c['libros'])}</p>" if c["libros"] else ""
        escribir(f"componentes/{clave}.html", f"{c['nombre']} | {NOMBRE}", f"{c['nombre']}: {c['frase'].lower()}",
                 f"""<article class="guia componente">
<p class="migas"><a href="index.html">Componentes</a> / {FAMILIAS[c["familia"]].split(":")[0]}</p>
<div data-resumen>{resumen}{fin}</div>{compra}
{resto}
<h2>Se usa en</h2>
{usos}
{lecturas}
<nav class="siguiente" aria-label="Continuar"><a class="boton principal" href="index.html">Todos los componentes</a><span><a href="../index.html#ruta">Volver a la ruta</a></span></nav>
</article>""", guiones_de(cuerpo))

    familias = ""
    for familia, nombre in FAMILIAS.items():
        tarjetas = "".join(
            f'<li><a href="{clave}.html">{mini(clave)}<strong>{c["nombre"]}</strong></a><span>{c["frase"]}</span>'
            + ("" if c["kit"].startswith("Sí") else f'<small class="falta">{"por comprar" if c["kit"].startswith("No, ") else "no está en el kit"}</small>') + "</li>"
            for clave, c in COMPONENTES.items() if c["familia"] == familia)
        familias += f'<h2>{nombre}</h2>\n<ul class="galeria">{tarjetas}</ul>\n'
    escribir("componentes/index.html", f"Componentes | {NOMBRE}", "Cada pieza del kit: qué hace, cómo se conecta y cómo saber si funciona",
             f"""<div class="indice"><h1>Componentes</h1>
<p class="entrada">Para consultar cuando no conozcan una pieza. No hay que leerlos todos: en las lecciones, talleres y proyectos, toquen el nombre o el dibujo de una pieza y aparece su ficha.</p>
<div class="acciones"><a class="boton principal" href="../index.html#ruta">Ir a la ruta</a><a class="boton" href="../estudio/compras.html">Qué comprar</a></div>
{familias}</div>""")


def construir_portada(casillas, lecciones_casillas):
    casillas = casillas | lecciones_casillas

    def item(p):
        if not p["url"]:
            return f'<p class="pronto">{p["titulo"]} (en preparación)</p>'
        dibujos = "".join(icono(d) for d in p["dibujos"])
        nota = f'<small>{p["nota"]}</small>' if p["nota"] else ""
        return (f'<div class="item" data-item><div class="escena-tarjeta">{dibujos}</div><a href="{p["url"]}">{p["titulo"]}</a>{nota}'
                f'<span class="avance" data-casillas="{" ".join(casillas[p["clave"]])}"></span></div>')

    def semana(s):
        tipos = {}
        for p in s["pasos"]:
            tipos.setdefault(p["tipo"], []).append(p)
        columnas = "".join(
            f'<li class="{tipo.lower()}{"" if any(p["url"] for p in pasos) else " futura"}"><p class="tipo"><span class="n">{n}</span> {tipo}</p>'
            f'{"".join(item(p) for p in pasos)}</li>' for n, (tipo, pasos) in enumerate(tipos.items(), 1))
        return (f'<section class="semana-ruta" id="{s["id"]}"><h3>{s["nombre"]}</h3><p>{s["que"]}</p>'
                f'<ol class="tres-pasos">{columnas}</ol></section>')

    ruta = "\n".join(semana(s) for s in RUTA)
    extras = "".join(f"<li>{tipo} {n}: {t}</li>" for tipo, lista in (("Taller", TALLERES), ("Lección", LECCIONES))
                     for n, d, t, p, *_ in lista if not p and not d)
    demos = "\n".join(f'<li><a href="demos/{d}.html">{t}</a><p>{p}</p></li>' for d, (t, p) in DEMOS.items())
    primero = LISTOS[0][1]
    escribir("index.html", NOMBRE, "Seis proyectos con Arduino, ESP32-CAM e inteligencia artificial", f"""
<section class="portada">
<div><h1>Construye un robot y enséñale a pensar</h1>
<p>Seis semanas. Cada una: aprende una idea, practícala y construye un proyecto.</p>
<div class="acciones"><a class="boton principal" id="continuar" href="{primero["url"]}">Empezar: {primero["titulo"]}</a>
<a class="boton" href="#ruta">Ver la ruta</a></div></div>
<div class="robot" id="robot-portada"></div>
</section>
<section id="ruta"><h2>La ruta, en orden</h2>
<p>Vayan de arriba hacia abajo. Cada semana tiene siempre los mismos tres pasos:</p>
<ol class="leyenda">
<li class="aprende"><strong><span class="n">1</span> Aprende</strong> Una <b>lección</b> explica la idea, con simulador y práctica.</li>
<li class="practica"><strong><span class="n">2</span> Practica</strong> Un <b>taller</b> corto la usa en un circuito pequeño.</li>
<li class="construye"><strong><span class="n">3</span> Construye</strong> El <b>proyecto</b> de robótica de la semana.</li>
</ol>
<p class="estado">Si un paso dice "en preparación", sigan con el que viene. El avance se guarda solo en este navegador, según las casillas que marquen al final de cada página.</p>
{ruta}
<section class="semana-ruta"><h3>Lo que falta escribir</h3><p>En preparación:</p><ul>{extras}</ul>
<p>Mientras tanto, hay <a href="guias/banco-de-ideas.html">más ideas para construir</a>.</p></section>
</section>
<section id="demos"><h2>Demos para probar ahora</h2>
<ul class="demos">
{demos}
</ul></section>""")


def construir_demos():
    robot = """<div><div class="robot" id="robot"></div>
<button type="button" id="conectar">Conectar Arduino</button>
<p class="estado" id="estado-arduino" role="status"></p>{extra}</div>"""
    camara = """<div class="escena"><p>Tu video se procesa aquí mismo: no se sube ni se guarda.</p>
<video id="video" playsinline muted></video><canvas id="lienzo"></canvas></div>
<p class="lectura" id="lectura"></p>
<button type="button" class="principal" id="camara">Encender cámara</button>
<p class="estado" id="estado-camara" role="status">Cámara apagada.</p>"""
    gestos = "\n".join(f'<div><button type="button" id="grabar-{g}" disabled>{t}</button>'
                       f'<small id="cuenta-{g}"></small></div>'
                       for g, t in (("piedra", "✊ Piedra"), ("papel", "✋ Papel"), ("tijera", "✌️ Tijera")))
    paginas = {
        "cara": f"""<h1>Sigue tu cara</h1>
<p>Una red neuronal encuentra tu cara. No sabe quién eres, solo dónde estás.</p>
<div class="demo"><div>{camara}</div>
{robot.format(extra='''
<label class="campo">Suavidad: <span id="valor-suavidad">0.25</span>
<input type="range" id="suavidad" min="0.05" max="1" step="0.05" value="0.25"></label>
<p class="estado">Muévela a los extremos. ¿Cuándo tiembla y cuándo llega tarde?</p>
<label class="casilla" style="margin:0"><input type="checkbox" id="invertir"> Girar al lado contrario</label>''')}</div>
<p><a href="../guias/02-robot-que-te-sigue.html">Construir este robot</a></p>""",
        "manos": f"""<h1>Piedra, papel o tijera</h1>
<p>Esta IA empieza sin saber nada. Tú le enseñas los tres gestos.</p>
<div class="demo"><div>{camara}</div>{robot.format(extra="")}</div>
<ol class="pasos">
<li><h2>1. Enséñale</h2><p>Mantén presionado un botón mientras mueves un poco la mano. Suelta, cambia de posición y repite: mínimo 2 tomas de cada gesto.</p>
<div class="gestos">{gestos}</div>
<p><button type="button" id="borrar" disabled>Borrar todo y empezar de nuevo</button></p></li>
<li><h2>2. Tómale un examen</h2><p>Aparta la última toma de cada gesto y comprueba si la reconoce.</p>
<button type="button" id="examinar" disabled>Tomar examen</button><div id="resultado-examen" aria-live="polite"></div></li>
<li><h2>3. Juega</h2><p>El robot elige antes de ver tu mano.</p>
<button type="button" class="principal" id="jugar" disabled>Jugar una ronda</button>
<p class="mensaje" id="mensaje" role="status"></p><p class="lectura" id="marcador"></p></li>
</ol>
<p>Prueba esto: enséñale solo con tu mano y pide a otra persona que juegue. ¿La reconoce igual?
<a href="../guias/03-piedra-papel-tijera.html">Ver la guía completa</a></p>""",
        "robot": f"""<h1>Panel del robot</h1>
<p>Cada botón envía una orden de texto. Son las mismas que usan los proyectos 2, 3, 5 y 6.</p>
<div class="demo"><div>
<h2 style="margin-top:0">Color de los ojos</h2><div class="colores" id="colores"></div>
<h2>Giro</h2><label>Ángulo: <span id="valor-giro">90°</span>
<input type="range" id="giro" min="10" max="170" value="90"></label>
<h2>Gestos y sonidos</h2><div class="acciones"><button type="button" id="saludar">Saludar</button>
<button type="button" data-sonido="feliz">Feliz</button><button type="button" data-sonido="triste">Triste</button>
<button type="button" data-sonido="alerta">Alerta</button></div></div>
{robot.format(extra='<h2>Órdenes enviadas</h2><pre id="ordenes" aria-label="Últimas órdenes"></pre>')}</div>
<p><a href="../guias/06-robot-asistente.html">Que un LLM escriba estas órdenes</a></p>""",
    }
    guiones = {"cara": "demo-cara", "manos": "demo-manos", "robot": "demo-panel"}
    for nombre, cuerpo in paginas.items():
        escribir(f"demos/{nombre}.html", f"{DEMOS[nombre][0]} | {NOMBRE}", DEMOS[nombre][1], cuerpo,
                 f'<script type="module" src="{{{{raiz}}}}estatico/{guiones[nombre]}.js"></script>')


def main():
    sys.path.insert(0, str(RAIZ / "comun"))
    from modelos import ruta_modelo

    ruta_modelo("cara"), ruta_modelo("mano")  # los descarga si faltan
    # docs/ se genera completo: solo se borra lo que este programa escribe.
    for carpeta in ("guias", "demos", "estudio", "componentes", "estatico", "modelos"):
        shutil.rmtree(DOCS / carpeta, ignore_errors=True)
    shutil.copytree(WEB / "estatico", DOCS / "estatico")
    (DOCS / "modelos").mkdir()
    for nombre in MODELOS:
        shutil.copy2(RAIZ / "modelos" / nombre, DOCS / "modelos" / nombre)
    (DOCS / ".nojekyll").touch()
    construir_portada(construir_guias(), construir_estudio())
    construir_componentes()
    construir_demos()
    print("Página lista en", DOCS)


if __name__ == "__main__":
    main()
