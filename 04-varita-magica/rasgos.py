"""Las mismas cuentas que varita/rasgos.h, en Python. Si cambias uno, cambia el otro."""

MUESTRAS = 40
CENTRO = 512
ZONA_MUERTA = 150
NOMBRES_RASGOS = ["rango_x", "cruces_x", "recorrido_x", "rango_y", "cruces_y", "recorrido_y"]


def _de_eje(datos):
    lado = cruces = 0
    for v in datos:
        nuevo = 1 if v > CENTRO + ZONA_MUERTA else -1 if v < CENTRO - ZONA_MUERTA else 0
        if nuevo:
            if lado and nuevo != lado:
                cruces += 1
            lado = nuevo
    recorrido = sum(abs(b - a) for a, b in zip(datos, datos[1:]))
    return [max(datos) - min(datos), cruces, recorrido]


def calcular_rasgos(x, y):
    assert len(x) == len(y) == MUESTRAS
    return _de_eje(x) + _de_eje(y)
