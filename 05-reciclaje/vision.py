"""Convierte una foto en una lista de números con una red ya entrenada (MobileNet)."""

import sys
from pathlib import Path

import cv2
import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comun"))

CLASES = ("papel", "tapa", "vacio")
DATOS = AQUI / "datos"
ARCHIVO_MODELO = AQUI / "modelo_reciclaje.joblib"
LADO = 224


class Resumidor:
    def __init__(self):
        import mediapipe as mp
        from mediapipe.tasks import python as tasks
        from mediapipe.tasks.python import vision
        from modelos import ruta_modelo

        self._mp = mp
        self._red = vision.ImageEmbedder.create_from_options(vision.ImageEmbedderOptions(
            base_options=tasks.BaseOptions(model_asset_path=ruta_modelo("imagen")),
            l2_normalize=True))

    def __call__(self, imagen_bgr):
        rgb = cv2.cvtColor(imagen_bgr, cv2.COLOR_BGR2RGB)
        r = self._red.embed(self._mp.Image(image_format=self._mp.ImageFormat.SRGB, data=rgb))
        return np.asarray(r.embeddings[0].embedding, dtype=np.float32)

    def cerrar(self):
        self._red.close()
