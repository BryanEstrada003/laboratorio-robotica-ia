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
    (1, "01-ohm", "Voltaje, corriente y resistencia", "01-alarma-ventana", "Ohm y Kirchhoff", "p. 25-46 y 81-103"),
    (2, None, "Entradas digitales y pull-up", "01-alarma-ventana", "Botón con y sin resistencia", "23.2, p. 448"),
    (3, None, "Potencia, PWM y servos", "02-robot-que-te-sigue", "Potenciómetro y brillo", "Unidad 4, p. 54-62"),
    (4, None, "Sensores: del mundo a un número", "03-piedra-papel-tijera", "Divisor con LDR y NTC", "11.5-11.6, p. 203-204"),
    (5, None, "Binario y compuertas", "04-varita-magica", "Marcha y paro con memoria", "p. 455 y 471-480"),
    (6, None, "Diodos y LED", "05-reciclaje", "Diodo al derecho y al revés", "11.3-11.4, p. 199-202"),
    (7, None, "Transistor y relé", "05-reciclaje", "El Arduino mueve una carga", "Unidad 14, p. 232-251"),
    (8, None, "Capacitores y fuentes", "06-robot-asistente", "Carga RC y fuente simulada", "p. 104-112 y 208-217"),
    (9, None, "555, amplificador operacional y filtros", None, "Parpadeo y filtro", "p. 317-325 y 330-345"),
]
# Dibujo de cada proyecto y de cada fila del inventario.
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


SIMULADORES = {"ohm": simulador_ohm, "alarma": simulador_alarma}


def bloques(cuerpo):
    """Cambia los bloques ```piezas, ```circuito, ```simulador, ```respuesta y ````profundizar."""
    def cambiar(m):
        tipo, texto = m[1], html.unescape(m[2]).strip()
        if tipo == "respuesta":
            return f'<details class="respuesta"><summary>Ver respuesta</summary>{md.render(texto)}</details>\n'
        if tipo == "profundizar":
            return f'<details class="profundizar"><summary>Para profundizar</summary>{md.render(texto)}</details>\n'
        validos = SIMULADORES if tipo == "simulador" else CIRCUITOS
        if texto not in validos:
            sys.exit(f"Bloque {tipo}: no existe '{texto}'. Opciones: {', '.join(validos)}")
        if tipo == "piezas":
            return lista_de_piezas(texto)
        if tipo == "circuito":
            return paso_a_paso(texto, md.renderInline)
        return SIMULADORES[texto]()

    patron = r'<pre><code class="language-(piezas|circuito|simulador|respuesta|profundizar)">(.*?)</code></pre>\n?'
    return re.sub(patron, cambiar, cuerpo, flags=re.S)


def guiones_de(cuerpo):
    nombres = [n for n, marca in (("pasos", "data-armado"), ("simuladores", 'class="simulador"')) if marca in cuerpo]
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


def construir_guias():
    casillas = {}
    for i, (carpeta, _, corto, que_hace, _, demo) in enumerate(PROYECTOS):
        titulo, cuerpo, casillas[carpeta] = convertir(RAIZ / carpeta / "guia.md", carpeta)
        if carpeta == "00-inventario":
            cuerpo = dibujar_inventario(cuerpo)
        lecciones = [f'<a href="../estudio/{d}.html">Lección {n}: {t}</a>' for n, d, t, p, _, _ in LECCIONES
                     if d and p == carpeta]
        if lecciones:
            cuerpo = cuerpo.replace("</h1>", f'</h1>\n<p class="acompana">Para entenderlo mejor: {" · ".join(lecciones)}</p>', 1)
        if demo:
            aviso = (f'</h1>\n<p><a class="boton principal" href="../demos/{demo}.html">'
                     f"Probar la demo en el navegador</a></p>")
            cuerpo = cuerpo.replace("</h1>", aviso, 1)
        enlaces = []
        if i > 0:
            enlaces.append(f'<a href="{PROYECTOS[i - 1][0]}.html">Anterior: {PROYECTOS[i - 1][2]}</a>')
        if i + 1 < len(PROYECTOS):
            enlaces.append(f'<a href="{PROYECTOS[i + 1][0]}.html">Siguiente: {PROYECTOS[i + 1][2]}</a>')
        pie = '<nav class="siguiente" aria-label="Guías">' + "".join(enlaces) + "</nav>"
        escribir(f"guias/{carpeta}.html", f"{corto} | {NOMBRE}", que_hace,
                 f'<article class="guia">\n{cuerpo}\n{codigo_de(carpeta)}\n{pie}\n</article>', guiones_de(cuerpo))
    titulo, cuerpo, _ = convertir(RAIZ / "banco-de-ideas.md", "banco-de-ideas")
    escribir("guias/banco-de-ideas.html", f"{titulo} | {NOMBRE}", "Diez proyectos más para seguir",
             f'<article class="guia">\n{cuerpo}\n</article>')
    return casillas


def dibujar_inventario(cuerpo):
    """Pone el dibujo de la pieza en la primera celda de cada fila."""
    def fila(m):
        for comienzo, dibujo in INVENTARIO.items():
            if html.unescape(m[1]).startswith(comienzo):
                return f'<tr>\n<td><span class="pieza-fila">{icono(dibujo)}<span>{m[1]}</span></span></td>'
        sys.exit(f"Inventario: falta el dibujo de '{m[1]}' en INVENTARIO")
    return re.sub(r"<tr>\n<td>(.*?)</td>", fila, cuerpo)


def construir_estudio():
    """Escribe las lecciones y la página del plan. Devuelve las casillas de cada lección."""
    casillas = {}
    for n, carpeta, titulo, proyecto, _, _ in LECCIONES:
        if not carpeta:
            continue
        _, cuerpo, casillas[carpeta] = convertir(RAIZ / "estudio" / carpeta / "leccion.md", f"estudio-{carpeta}")
        pie = (f'<nav class="siguiente" aria-label="Lecciones"><a href="index.html">Plan de estudio</a>'
               f'<a href="../guias/{proyecto}.html">Ir al proyecto</a></nav>')
        escribir(f"estudio/{carpeta}.html", f"{titulo} | {NOMBRE}", f"Lección {n}: {titulo}",
                 f'<article class="guia leccion">\n{cuerpo}\n{pie}\n</article>', guiones_de(cuerpo))
    cortos = {p[0]: (p[1], p[2]) for p in PROYECTOS}
    tarjetas = []
    for n, carpeta, titulo, proyecto, practica, paginas in LECCIONES:
        semana, corto = cortos.get(proyecto, ("Extra", None))
        nombre = f'<a href="{carpeta}.html">{titulo}</a>' if carpeta else titulo
        estado = (f'<span class="avance" data-casillas="{" ".join(casillas[carpeta])}"></span>'
                  if carpeta else '<span class="pronto">En preparación</span>')
        enlace = f'<a href="../guias/{proyecto}.html">{corto}</a>' if proyecto else "Para seguir aprendiendo"
        tarjetas.append(f'<li class="{"lista" if carpeta else "futura"}"><p class="semana">{semana} · Lección {n}</p>'
                        f'<h2>{nombre}</h2><p>Práctica: {practica}</p><p>Proyecto: {enlace}</p>'
                        f'<p>Libro: {paginas}</p>{estado}</li>')
    escribir("estudio/index.html", f"Plan de estudio | {NOMBRE}", "Lecciones que acompañan a cada proyecto",
             f"""<h1>Plan de estudio</h1>
<p>Cada lección acompaña a un proyecto: se aprende la idea, se prueba y se usa. Las páginas son de
<em>Electrónica aplicada</em>, de A. Hermosa Donate (Alfaomega / Marcombo, 2013).</p>
<ol class="plan">{"".join(tarjetas)}</ol>""")
    return casillas


def construir_portada(casillas, lecciones_casillas):
    def tarjeta(c, semana, corto, que_hace, donde):
        dibujos = "".join(icono(d) for d in ESCENAS[c])
        lecciones = "".join(
            f'<li><a href="estudio/{d}.html">Lección {n}: {t}</a></li>' if d else f"<li>Lección {n}: {t} (pronto)</li>"
            for n, d, t, p, _, _ in LECCIONES if p == c)
        lecciones = f'<ul class="chips">{lecciones}</ul>' if lecciones else ""
        return (f'<li><div class="escena-tarjeta">{dibujos}</div><p class="semana">{semana}{" · " + donde if donde else ""}</p>'
                f'<h3><a href="guias/{c}.html">{corto}</a></h3><p>{que_hace}</p>{lecciones}'
                f'<span class="avance" data-casillas="{" ".join(casillas[c])}"></span></li>')

    ruta = "\n".join(tarjeta(c, s, n, q, d) for c, s, n, q, d, _ in PROYECTOS)
    demos = "\n".join(f'<li><a href="demos/{d}.html">{t}</a><p>{p}</p></li>' for d, (t, p) in DEMOS.items())
    escribir("index.html", NOMBRE, "Seis proyectos con Arduino, ESP32-CAM e inteligencia artificial", f"""
<section class="portada">
<div><h1>Construye un robot y enséñale a pensar</h1>
<p>Seis proyectos con Arduino, una ESP32&#8209;CAM y tu propia inteligencia artificial.</p>
<div class="acciones"><a class="boton principal" href="guias/{PROYECTOS[0][0]}.html">Empezar por el inventario</a>
<a class="boton" href="demos/cara.html">Probar una demo</a></div></div>
<div class="robot" id="robot-portada"></div>
</section>
<section id="ruta"><h2>La ruta de 6 semanas</h2>
<ol class="tarjetas">
{ruta}
</ol>
<p class="estado">El avance se guarda solo en este navegador, según las pruebas que marques en cada guía.</p></section>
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
    for carpeta in ("guias", "demos", "estudio", "estatico", "modelos"):
        shutil.rmtree(DOCS / carpeta, ignore_errors=True)
    shutil.copytree(WEB / "estatico", DOCS / "estatico")
    (DOCS / "modelos").mkdir()
    for nombre in MODELOS:
        shutil.copy2(RAIZ / "modelos" / nombre, DOCS / "modelos" / nombre)
    (DOCS / ".nojekyll").touch()
    construir_portada(construir_guias(), construir_estudio())
    construir_demos()
    print("Página lista en", DOCS)


if __name__ == "__main__":
    main()
