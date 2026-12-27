"""Encuentra la mano y la convierte en 42 números que no dependen de dónde está."""

import sys
from pathlib import Path

import cv2
import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comun"))

GESTOS = ("piedra", "papel", "tijera")
ARCHIVO_DATOS = AQUI / "manos.csv"
ARCHIVO_MODELO = AQUI / "modelo_manos.joblib"


def normalizar(puntos, izquierda=False):
    """21 puntos (x, y) en píxeles -> 42 números.

    Resta la muñeca (posición), divide para el tamaño (distancia) y refleja la
    mano izquierda para que se parezca a la derecha.
    """
    p = np.asarray(puntos, dtype=float)
    p = p - p[0]
    if izquierda:
        p[:, 0] *= -1
    tamano = np.linalg.norm(p, axis=1).max()
    return (p / tamano).ravel() if tamano > 0 else p.ravel()


class DetectorManos:
    def __init__(self):
        import mediapipe as mp
        from mediapipe.tasks import python as tasks
        from mediapipe.tasks.python import vision
        from modelos import ruta_modelo

        self._mp = mp
        self._marca = -1
        self._detector = vision.HandLandmarker.create_from_options(vision.HandLandmarkerOptions(
            base_options=tasks.BaseOptions(model_asset_path=ruta_modelo("mano")),
            running_mode=vision.RunningMode.VIDEO, num_hands=1))

    def buscar(self, imagen):
        """Devuelve (42 números, puntos en píxeles) o (None, None)."""
        self._marca += 33
        rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)
        r = self._detector.detect_for_video(
            self._mp.Image(image_format=self._mp.ImageFormat.SRGB, data=rgb), self._marca)
        if not r.hand_landmarks:
            return None, None
        alto, ancho = imagen.shape[:2]
        puntos = [(q.x * ancho, q.y * alto) for q in r.hand_landmarks[0]]
        izquierda = r.handedness[0][0].category_name == "Left"
        return normalizar(puntos, izquierda), puntos

    def cerrar(self):
        self._detector.close()


def dibujar(imagen, puntos):
    for x, y in puntos or []:
        cv2.circle(imagen, (int(x), int(y)), 4, (0, 255, 0), -1)


def escribir(imagen, texto, y=35, color=(255, 255, 255)):
    # OpenCV no dibuja tildes ni eñes: usa texto sin ellas.
    cv2.putText(imagen, texto, (10, y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 5)
    cv2.putText(imagen, texto, (10, y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
