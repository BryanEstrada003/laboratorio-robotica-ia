"""Abre la webcam (0, 1...) o la ESP32-CAM (una dirección http://...)."""

import urllib.error
import urllib.request

import cv2
import numpy as np


class Camara:
    def __init__(self, fuente="0"):
        self.url = fuente if str(fuente).startswith("http") else None
        self._captura = None
        if self.url is None:
            self._captura = cv2.VideoCapture(int(fuente))
            if not self._captura.isOpened():
                raise SystemExit(f"No puedo abrir la cámara {fuente}. Prueba con --camara 1.")

    def leer(self):
        """Devuelve una imagen BGR, o None si esta vez falló."""
        if self._captura is not None:
            bien, imagen = self._captura.read()
            return imagen if bien else None
        try:
            with urllib.request.urlopen(self.url, timeout=3) as respuesta:
                datos = np.frombuffer(respuesta.read(), np.uint8)
        except (urllib.error.URLError, OSError) as error:
            print("La ESP32-CAM no respondió:", error)
            return None
        return cv2.imdecode(datos, cv2.IMREAD_COLOR) if datos.size else None

    def cerrar(self):
        if self._captura is not None:
            self._captura.release()


def agregar_opciones(parser):
    parser.add_argument("--camara", default="0", help="0, 1... o http://IP/foto.jpg?clave=...")


def recorte_central(imagen, lado=None):
    """Cuadrado del centro de la imagen (opcionalmente redimensionado)."""
    alto, ancho = imagen.shape[:2]
    n = min(alto, ancho)
    y, x = (alto - n) // 2, (ancho - n) // 2
    cuadro = imagen[y : y + n, x : x + n]
    return cv2.resize(cuadro, (lado, lado), interpolation=cv2.INTER_AREA) if lado else cuadro
