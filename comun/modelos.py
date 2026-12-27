"""Descarga una sola vez los modelos de MediaPipe y verifica que sean los correctos."""

import hashlib
import urllib.request
from pathlib import Path

CARPETA = Path(__file__).resolve().parent.parent / "modelos"
BASE = "https://storage.googleapis.com/mediapipe-models/"
MODELOS = {
    "cara": (
        "face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite",
        "b4578f35940bf5a1a655214a1cce5cab13eba73c1297cd78e1a04c2380b0152f",
    ),
    "mano": (
        "hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task",
        "fbc2a30080c3c557093b5ddfc334698132eb341044ccee322ccf8bcf3607cde1",
    ),
    "imagen": (
        "image_embedder/mobilenet_v3_small/float32/1/mobilenet_v3_small.tflite",
        "bbbb4c51a55a53905af1daec995ca1aae355046f8839bb8c9f5ce9271394bc40",
    ),
}


def ruta_modelo(nombre):
    camino, sha256 = MODELOS[nombre]
    destino = CARPETA / Path(camino).name
    if not destino.exists():
        print(f"Descargando el modelo '{nombre}' (solo la primera vez)...")
        with urllib.request.urlopen(BASE + camino, timeout=60) as respuesta:
            datos = respuesta.read()
        if hashlib.sha256(datos).hexdigest() != sha256:
            raise SystemExit(f"El modelo '{nombre}' descargado no es el esperado.")
        CARPETA.mkdir(exist_ok=True)
        destino.write_bytes(datos)
    return str(destino)
