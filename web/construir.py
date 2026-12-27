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


def destino_de(enlace, origen):
    """Cambia un enlace a un .md por el de su página (o al archivo en GitHub)."""
    if re.match(r"[a-z]+:|#", enlace):
        return enlace
    ruta, _, ancla = enlace.partition("#")
    ruta = (origen.parent / ruta).resolve().relative_to(RAIZ)
    if ruta.name == "guia.md":
        nuevo = f"{ruta.parent.name}.html"
    elif ruta.name == "banco-de-ideas.md":
        nuevo = "banco-de-ideas.html"
    else:
        nuevo = f"{REPO}/blob/main/{ruta.as_posix()}"
    return nuevo + (f"#{ancla}" if ancla else "")


def convertir(origen, nombre):
    """Devuelve (título, HTML, claves de las casillas)."""
    texto = origen.read_text(encoding="utf-8")
    titulo = re.search(r"^# (.+)$", texto, re.M).group(1)
    cuerpo = md.render(texto)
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
                 f'<article class="guia">\n{cuerpo}\n{codigo_de(carpeta)}\n{pie}\n</article>')
    titulo, cuerpo, _ = convertir(RAIZ / "banco-de-ideas.md", "banco-de-ideas")
    escribir("guias/banco-de-ideas.html", f"{titulo} | {NOMBRE}", "Diez proyectos más para seguir",
             f'<article class="guia">\n{cuerpo}\n</article>')
    return casillas


def construir_portada(casillas):
    ruta = "\n".join(
        f'<li><a href="guias/{c}.html"><span class="semana">{semana}</span>'
        f'<span class="nombre"><strong>{corto}</strong>{que_hace}</span><span class="donde">{donde}</span>'
        f'<span class="avance" data-casillas="{" ".join(casillas[c])}"></span></a></li>'
        for c, semana, corto, que_hace, donde, _ in PROYECTOS)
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
<ol class="ruta">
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
    for carpeta in ("guias", "demos", "estatico", "modelos"):
        shutil.rmtree(DOCS / carpeta, ignore_errors=True)
    shutil.copytree(WEB / "estatico", DOCS / "estatico")
    (DOCS / "modelos").mkdir()
    for nombre in MODELOS:
        shutil.copy2(RAIZ / "modelos" / nombre, DOCS / "modelos" / nombre)
    (DOCS / ".nojekyll").touch()
    construir_portada(construir_guias())
    construir_demos()
    print("Página lista en", DOCS)


if __name__ == "__main__":
    main()
