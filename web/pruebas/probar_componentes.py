"""Cada pieza debe tener su ficha completa y sus enlaces.   python3 web/pruebas/probar_componentes.py  (después de construir)"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "web"))
from circuitos import CIRCUITOS  # noqa: E402
from componentes import COMPONENTES, FAMILIAS, LIBROS, SIMBOLOS, dibujo_de  # noqa: E402

SIN_FICHA = {"aluminio"}  # es de la casa, no del kit
textos = {p.stem for p in (RAIZ / "estudio/componentes").glob("*.md")}
assert textos == set(COMPONENTES), textos ^ set(COMPONENTES)
js = (RAIZ / "web/estatico/piezas.js").read_text(encoding="utf-8")
interactivos = set(re.findall(r"^  (\w+): \{\n    controles", js, re.M))
assert interactivos == {k for k, c in COMPONENTES.items() if c["completa"]}, interactivos

for clave, c in COMPONENTES.items():
    texto = (RAIZ / f"estudio/componentes/{clave}.md").read_text(encoding="utf-8")
    assert c["familia"] in FAMILIAS and dibujo_de(clave) and c["patas"] and len(c["rasgos"]) >= 3, clave
    assert not c["simbolo"] or c["simbolo"] in SIMBOLOS, clave
    assert all(libro in LIBROS for libro, _ in c["libros"]), clave
    assert f"```ficha\n{clave}\n```" in texto and "## Cómo se conecta" in texto and "error más común" in texto, clave
    if c["completa"]:
        assert f"```pieza\n{clave}\n```" in texto and "## ¿Está buena?" in texto, clave
        assert all(len(p) == 6 for p in c["patas"]), f"{clave}: patas sin número en el dibujo"
    assert "- [ ]" not in texto, f"{clave}: las fichas no llevan casillas"

for nombre, circuito in CIRCUITOS.items():
    for p in circuito["piezas"].values():
        clave = p.get("ficha", p["tipo"])
        # En los proyectos basta con que haya ficha; en lecciones y talleres debe ser completa.
        proyecto = nombre in ("02-robot", "04-varita", "05-esp32cam") or nombre.startswith("p-")
        assert clave in SIN_FICHA or clave in COMPONENTES and (proyecto or COMPONENTES[clave]["completa"]), f"{nombre}: {clave} sin ficha completa"
        if clave in COMPONENTES:
            assert COMPONENTES[clave]["kit"].startswith("Sí") == p["kit"], f"{nombre}: {clave}, ¿está en el kit?"

# Cada ficha dice cómo probar su pieza. Faltan los lotes B (con Arduino) y C (por comprar y herramientas).
PENDIENTES = {"servo", "pasoapaso", "dht11", "lm35", "sonido", "infrarrojo", "joystick", "teclado", "rfid", "lcd", "esp32cam", "arduino",
              "transistor", "lm358", "compuertas", "ne555", "capacitor", "ultrasonido", "pir", "reed", "acelerometro",
              "resistencia", "protoboard", "jumpers", "fuente", "multimetro"}
for clave in set(COMPONENTES) - PENDIENTES:
    texto = (RAIZ / f"estudio/componentes/{clave}.md").read_text(encoding="utf-8")
    assert "## Pruébenlo" in texto and f"```circuito\np-{clave}\n```" in texto and "**Si no:**" in texto, f"{clave}: sin prueba"

# "Se usa en" debe coincidir con las páginas que enlazan la ficha.
paginas = {f"{d}/{p.name}": p.read_text(encoding="utf-8") for d in ("estudio", "guias") for p in (RAIZ / "docs" / d).glob("*.html")}
fuera = {"estudio/index.html", "estudio/compras.html", "guias/00-inventario.html", "guias/banco-de-ideas.html"}
for clave in COMPONENTES:
    ficha = (RAIZ / f"docs/componentes/{clave}.html").read_text(encoding="utf-8")
    usos = set(re.findall(r'href="\.\./([^"]+)"', ficha.split("Se usa en</h2>")[1].split("</ul>")[0])) - {"index.html#ruta"}
    real = {u for u, t in paginas.items() if f"../componentes/{clave}.html" in t} - fuera
    assert {u for u in usos if u.split("/")[0] in ("estudio", "guias")} == real, (clave, usos, real)
for url, t in paginas.items():
    for etiqueta in re.findall(r'<li class="casilla">.*?</li>', t, re.S):
        assert "componentes/" not in etiqueta, f"{url}: enlace dentro de una casilla"
print("Fichas correctas:", len(COMPONENTES), "piezas,", len(interactivos), "con control")
