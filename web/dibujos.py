"""Dibujos SVG propios de las piezas. Los colores que cambian con el tema salen de estilos.css."""

import html

T = 'stroke="var(--tinta)" stroke-width="2"'
PATA = 'stroke="#8a979e" stroke-width="3" fill="none"'
COLORES_BANDA = ["#1a1a1a", "#7a4a21", "#d3342a", "#ef7d1a", "#f2cf1d",
                 "#2e9e4f", "#2463c2", "#8a45b5", "#8b8b8b", "#ffffff"]
NOMBRES_BANDA = ["negro", "café", "rojo", "naranja", "amarillo", "verde", "azul", "violeta", "gris", "blanco"]


def bandas(ohmios):
    """Las tres bandas de color de una resistencia: dos cifras y cuántos ceros."""
    ceros, v = 0, int(ohmios)
    while v >= 100:
        v //= 10
        ceros += 1
    return [v // 10, v % 10, ceros]


def valor(ohmios):
    return f"{ohmios / 1000:g} kΩ" if ohmios >= 1000 else f"{ohmios:g} Ω"


def resistencia_en(x, y, ohmios):
    """Cuerpo de resistencia de 56 px de ancho, con las patas en (x, y) y (x+56, y)."""
    franjas = "".join(f'<rect x="{x + 16 + i * 7}" y="{y - 7}" width="4" height="14" fill="{COLORES_BANDA[c]}"/>'
                      for i, c in enumerate(bandas(ohmios)))
    return (f'<path d="M{x} {y}h10M{x + 46} {y}h10" {PATA}/>'
            f'<rect x="{x + 10}" y="{y - 7}" width="36" height="14" rx="6" fill="#d9bd8b" {T}/>{franjas}'
            f'<rect x="{x + 39}" y="{y - 7}" width="3" height="14" fill="#c9a227"/>')


def _placa(color, extra=""):
    return f'<rect x="8" y="10" width="64" height="40" rx="4" fill="{color}" {T}/>{extra}'


def _puntos(x0, y0, columnas, filas, paso, color="var(--suave)"):
    return "".join(f'<circle cx="{x0 + i * paso}" cy="{y0 + j * paso}" r="1.6" fill="{color}"/>'
                   for i in range(columnas) for j in range(filas))


def _led(color):
    return (f'<path d="M34 36v18M46 36v12" {PATA}/><path d="M28 36V20a12 12 0 0 1 24 0v16z" fill="{color}" {T}/>'
            f'<path d="M25 36h30" {T}/>')


ICONOS = {
    "arduino": _placa("#1d7a99", '<rect x="2" y="14" width="18" height="14" fill="#c4ccd0" stroke="var(--tinta)"/>'
                      '<rect x="30" y="32" width="34" height="9" fill="#1a1a1a"/>'
                      '<path d="M28 15h40M14 45h52" stroke="#1a1a1a" stroke-width="4" stroke-dasharray="3 2"/>'),
    "protoboard": ('<rect x="6" y="6" width="68" height="48" rx="4" fill="var(--hoja)" ' + T + '/>'
                   '<path d="M10 12h60" stroke="var(--mas)" stroke-width="2"/><path d="M10 48h60" stroke="var(--menos)" stroke-width="2"/>'
                   + _puntos(14, 20, 11, 2, 5.2) + _puntos(14, 34, 11, 2, 5.2)),
    "jumpers": ('<path d="M10 44C20 0 45 60 70 16" fill="none" stroke="var(--mas)" stroke-width="4"/>'
                '<path d="M10 16C35 0 45 70 70 44" fill="none" stroke="var(--menos)" stroke-width="4"/>'
                '<path d="M10 44v10M70 16V6M10 16V6M70 44v10" ' + PATA + '/>'),
    "resistencia": resistencia_en(12, 30, 330),
    "led": _led("#ff5a4d"),
    "rgb": (f'<path d="M30 36v14M37 36v20M44 36v14M51 36v14" {PATA}/>'
            f'<path d="M26 36V20a14 14 0 0 1 28 0v16z" fill="#eef3f5" {T}/>'
            '<circle cx="34" cy="24" r="4" fill="#ff4b3e"/><circle cx="46" cy="24" r="4" fill="#3b8bff"/>'
            f'<circle cx="40" cy="31" r="4" fill="#2fd36b"/><path d="M23 36h34" {T}/>'),
    "buzzer": (f'<path d="M32 42v14M48 42v14" {PATA}/><circle cx="40" cy="28" r="22" fill="#232a30" {T}/>'
               '<circle cx="40" cy="28" r="5" fill="#8a979e"/><text x="24" y="20" font-size="14" fill="#fff">+</text>'),
    "boton": (f'<path d="M22 18h-10M22 42h-10M58 18h10M58 42h10" {PATA}/>'
              f'<rect x="20" y="10" width="40" height="40" rx="5" fill="#c4ccd0" {T}/><circle cx="40" cy="30" r="12" fill="#232a30"/>'),
    "aluminio": (f'<path d="M10 14l26-4 6 30-28 8z" fill="#c4ccd0" {T}/><path d="M46 12l24 4-4 32-24-6z" fill="#dde3e6" {T}/>'
                 '<path d="M18 20l14 14M52 20l12 16" stroke="#fff" stroke-width="2"/>'),
    "carton": (f'<path d="M12 22l28-12 28 12-28 12z" fill="#d9b06f" {T}/><path d="M12 22v24l28 10V34z" fill="#c49a57" {T}/>'
               f'<path d="M68 22v24L40 56V34z" fill="#b08645" {T}/>'),
    "servo": (f'<rect x="10" y="22" width="48" height="28" rx="3" fill="#2463c2" {T}/>'
              f'<rect x="38" y="12" width="14" height="10" fill="#2463c2" {T}/>'
              f'<path d="M45 12l26-6 2 8-28 6z" fill="var(--hoja)" {T}/>'
              '<path d="M10 30H2" stroke="#ef7d1a" stroke-width="3"/><path d="M10 36H2" stroke="#d3342a" stroke-width="3"/>'
              '<path d="M10 42H2" stroke="#7a4a21" stroke-width="3"/>'),
    "joystick": _placa("#232a30", '<circle cx="40" cy="30" r="15" fill="#4a555c"/><circle cx="40" cy="30" r="8" fill="#10161a"/>'
                       '<path d="M40 11l-4 6h8zM40 49l-4-6h8zM21 30l6-4v8zM59 30l-6-4v8z" fill="#fff"/>'),
    "esp32cam": _placa("#1a1a1a", '<rect x="28" y="16" width="24" height="24" rx="3" fill="#4a555c"/>'
                       '<circle cx="40" cy="28" r="7" fill="#10161a" stroke="#76b0ff" stroke-width="2"/>'
                       '<rect x="58" y="38" width="8" height="6" fill="#fff"/>'),
    "ultrasonido": _placa("#2463c2", '<circle cx="27" cy="28" r="13" fill="#c4ccd0"/><circle cx="53" cy="28" r="13" fill="#c4ccd0"/>'
                          '<circle cx="27" cy="28" r="7" fill="#4a555c"/><circle cx="53" cy="28" r="7" fill="#4a555c"/>'),
    "pir": _placa("#2e9e4f", '<path d="M22 40a18 18 0 0 1 36 0z" fill="#fff" stroke="#8a979e"/>'
                  '<path d="M30 40l4-16M40 40V23M50 40l-4-16M24 32h32" stroke="#c4ccd0"/>'),
    "dht11": (f'<rect x="22" y="8" width="36" height="38" rx="3" fill="#3b8bff" {T}/>'
              '<path d="M28 16h24M28 24h24M28 32h24" stroke="#10161a" stroke-width="3" stroke-dasharray="5 3"/>'
              f'<path d="M30 46v10M40 46v10M50 46v10" {PATA}/>'),
    "reed": (f'<rect x="16" y="22" width="48" height="16" rx="8" fill="var(--hoja)" {T}/>'
             '<path d="M4 30h38M38 33h38" stroke="#8a979e" stroke-width="3"/>'),
    "acelerometro": _placa("#2463c2", '<rect x="32" y="22" width="16" height="16" fill="#1a1a1a"/>'
                           '<path d="M14 46h52" stroke="#e0b64a" stroke-width="4" stroke-dasharray="3 3"/>'),
    "rfid": _placa("#2463c2", '<rect x="14" y="16" width="38" height="28" rx="3" fill="none" stroke="#fff" stroke-width="2"/>'
                   '<rect x="19" y="21" width="28" height="18" fill="none" stroke="#fff" stroke-width="2"/>'
                   '<circle cx="62" cy="30" r="6" fill="#e0b64a"/>'),
    "lcd": _placa("#2e9e4f", '<rect x="14" y="16" width="52" height="28" fill="#9fd85a" stroke="#1a1a1a" stroke-width="2"/>'
                  '<text x="19" y="28" font-size="9" fill="#10161a" font-family="monospace">ARMADA</text>'
                  '<text x="19" y="39" font-size="9" fill="#10161a" font-family="monospace">ok</text>'),
    "teclado": (f'<rect x="16" y="4" width="48" height="52" rx="3" fill="#232a30" {T}/>'
                + "".join(f'<rect x="{21 + i * 10}" y="{9 + j * 11}" width="8" height="8" rx="1" fill="#dde3e6"/>'
                          for i in range(4) for j in range(4))),
    "rele": _placa("#2463c2", '<rect x="14" y="14" width="34" height="32" fill="#3b8bff" stroke="#fff"/>'
                   '<rect x="56" y="16" width="12" height="28" fill="#2e9e4f"/>'
                   '<circle cx="62" cy="21" r="3" fill="#c4ccd0"/><circle cx="62" cy="30" r="3" fill="#c4ccd0"/>'
                   '<circle cx="62" cy="39" r="3" fill="#c4ccd0"/>'),
    "multimetro": (f'<rect x="20" y="3" width="40" height="54" rx="5" fill="#f2b01d" {T}/>'
                   '<rect x="25" y="9" width="30" height="14" fill="#cfe8c4" stroke="#1a1a1a"/>'
                   '<text x="28" y="20" font-size="10" fill="#10161a" font-family="monospace">5.00</text>'
                   '<circle cx="40" cy="36" r="9" fill="#232a30"/><path d="M40 36v-8" stroke="#fff" stroke-width="2"/>'
                   '<circle cx="31" cy="51" r="3" fill="#1a1a1a"/><circle cx="49" cy="51" r="3" fill="#d3342a"/>'),
    "potenciometro": (f'<circle cx="40" cy="26" r="20" fill="#4a555c" {T}/><circle cx="40" cy="26" r="9" fill="#c4ccd0"/>'
                      f'<path d="M40 26l5-7" {T}/><path d="M28 44v12M40 46v10M52 44v12" {PATA}/>'),
    "ldr": (f'<path d="M34 42v14M46 42v14" {PATA}/><circle cx="40" cy="26" r="18" fill="#f3e2c2" {T}/>'
            '<path d="M29 18h20q4 4 0 4h-18q-4 4 0 4h18q4 4 0 4h-20" fill="none" stroke="#d3342a" stroke-width="2"/>'),
    "ntc": f'<path d="M34 36v20M46 36v20" {PATA}/><ellipse cx="40" cy="26" rx="13" ry="14" fill="#232a30" {T}/>',
    "diodo": (f'<path d="M6 30h18M56 30h18" {PATA}/><rect x="24" y="21" width="32" height="18" rx="3" fill="#232a30" {T}/>'
              '<rect x="47" y="21" width="5" height="18" fill="#c4ccd0"/>'),
    "transistor": (f'<path d="M30 36v20M40 36v20M50 36v20" {PATA}/>'
                   f'<path d="M24 36V22a16 16 0 0 1 32 0v14z" fill="#232a30" {T}/>'),
    "capacitor": (f'<path d="M34 46v12M46 46v10" {PATA}/><rect x="26" y="8" width="28" height="38" rx="5" fill="#2463c2" {T}/>'
                  '<rect x="44" y="10" width="7" height="34" fill="#c4ccd0"/>'),
    "chip": (f'<path d="M18 20H8M18 30H8M18 40H8M62 20h10M62 30h10M62 40h10" {PATA}/>'
             f'<rect x="18" y="10" width="44" height="40" rx="3" fill="#232a30" {T}/><path d="M34 10a6 6 0 0 0 12 0" fill="#8a979e"/>'
             '<circle cx="25" cy="18" r="2.5" fill="#fff"/>'),
    "fuente": _placa("#2b3a44", '<rect x="2" y="18" width="18" height="20" fill="#c4ccd0" stroke="var(--tinta)"/>'
                     '<text x="25" y="34" font-size="13" fill="#fff" font-family="monospace">5V</text>'
                     '<path d="M52 17h16" stroke="#ff7468" stroke-width="4"/><path d="M52 43h16" stroke="#76b0ff" stroke-width="4"/>'),
    "humedad": (f'<path d="M26 28v28M54 28v28" stroke="#c4ccd0" stroke-width="9"/><path d="M26 28v28M54 28v28" {PATA}/>'
                f'<rect x="18" y="8" width="44" height="22" rx="3" fill="#2463c2" {T}/>'
                '<path d="M40 11q-7 9 0 13q7-4 0-13" fill="#fff"/>'),
    "bomba": (f'<path d="M56 24h12V8" fill="none" stroke="#76b0ff" stroke-width="7"/><rect x="12" y="16" width="46" height="32" rx="8" fill="#dde3e6" {T}/>'
              '<circle cx="35" cy="32" r="9" fill="#2463c2"/><path d="M12 40H2" stroke="#d3342a" stroke-width="3"/>'),
    "lm35": f'<path d="M30 36v20M40 36v20M50 36v20" {PATA}/><path d="M24 36V22a16 16 0 0 1 32 0v14z" fill="#232a30" {T}/>'
            '<text x="40" y="30" font-size="9" fill="#fff" text-anchor="middle" font-family="monospace">LM35</text>',
    "sonido": _placa("#c9352b", '<circle cx="22" cy="30" r="11" fill="#c4ccd0" stroke="#1a1a1a"/><circle cx="22" cy="30" r="7" fill="#1a1a1a"/>'
                     '<rect x="42" y="18" width="14" height="14" fill="#2463c2"/><circle cx="49" cy="25" r="4" fill="#e0b64a"/><path d="M62 18h8M62 26h8M62 34h8M62 42h8" stroke="#e0b64a" stroke-width="3"/>'),
    "inclinacion": (f'<path d="M35 42v14M45 42v14" {PATA}/><rect x="28" y="6" width="24" height="36" rx="5" fill="#d9b06f" {T}/>'
                    '<circle cx="40" cy="34" r="6" fill="#c4ccd0" stroke="#1a1a1a"/>'),
    "agua": _placa("#c9352b", '<path d="M16 17h32M16 23h32M16 29h32M16 35h32M16 41h32" stroke="#e0b64a" stroke-width="2.5"/>'
                   '<path d="M62 20h10M62 30h10M62 40h10" stroke="#c4ccd0" stroke-width="3"/>'),
    "infrarrojo": (f'<path d="M14 40v14M22 40v14M30 40v14" {PATA}/><rect x="8" y="14" width="28" height="27" rx="4" fill="#232a30" {T}/><circle cx="22" cy="27" r="8" fill="#4a555c"/>'
                   f'<rect x="48" y="4" width="24" height="52" rx="4" fill="#dde3e6" {T}/>'
                   + "".join(f'<circle cx="{54 + i * 6}" cy="{12 + j * 9}" r="2.3" fill="{"#d3342a" if j == 0 and i == 0 else "#232a30"}"/>' for i in range(3) for j in range(5))),
    "motor": (f'<path d="M8 24q-6 0-6-8M8 36q-6 0-6 8" fill="none" stroke="#d3342a" stroke-width="3"/><rect x="8" y="14" width="46" height="32" rx="8" fill="#c4ccd0" {T}/>'
              f'<rect x="54" y="26" width="18" height="8" fill="#8a979e" {T}/><path d="M18 14v32" stroke="#8a979e" stroke-width="3"/>'),
    "pasoapaso": (f'<path d="M20 52v6M26 52v6M32 52v6M38 52v6" stroke="#ef7d1a" stroke-width="3"/><circle cx="40" cy="30" r="24" fill="#c4ccd0" {T}/>'
                  f'<circle cx="40" cy="18" r="6" fill="#e0b64a" {T}/><path d="M6 30h10M64 30h10" stroke="#8a979e" stroke-width="7"/><rect x="28" y="38" width="24" height="16" fill="#2463c2" {T}/>'),
    "display": (f'<rect x="20" y="3" width="40" height="54" rx="3" fill="#232a30" {T}/><path d="M31 11h18M31 30h18M31 49h18" stroke="#ff4b3e" stroke-width="4.5"/>'
                '<path d="M29 14v13M51 14v13M51 33v13" stroke="#ff4b3e" stroke-width="4.5"/><path d="M29 33v13" stroke="#4a555c" stroke-width="4.5"/>'),
    "esp32": _placa("#1a1a1a", '<rect x="26" y="15" width="30" height="24" rx="2" fill="#c4ccd0"/>'
                    '<path d="M30 20h4v5h4v-5h4v5h4v-5h5" fill="none" stroke="#4a555c" stroke-width="2"/>'
                    '<rect x="2" y="23" width="12" height="12" fill="#c4ccd0"/>'
                    '<path d="M18 13h50M18 47h50" stroke="#e0b64a" stroke-width="3" stroke-dasharray="3 3"/>'),
}


def icono(nombre, titulo="", ohmios=None):
    dibujo = resistencia_en(12, 30, ohmios) if ohmios else ICONOS[nombre]
    a11y = f'role="img"><title>{html.escape(titulo)}</title>' if titulo else 'aria-hidden="true">'
    return f'<svg class="icono" viewBox="0 0 80 60" {a11y}{dibujo}</svg>'
