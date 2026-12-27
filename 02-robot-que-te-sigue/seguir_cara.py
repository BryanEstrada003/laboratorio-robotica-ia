"""PROYECTO 2 - El robot gira la cabeza hacia tu cara.

    uv run python 02-robot-que-te-sigue/seguir_cara.py --simulado

Detecta DÓNDE hay una cara, no de QUIÉN es, y no guarda ninguna imagen.
La cámara debe quedar fija (no montada sobre la cabeza que gira).
"""

import argparse
import sys
import time
from pathlib import Path

import cv2

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comun"))
import camara
import robot as modulo_robot

# ---- Números para experimentar ----
GIRO = 100          # cuántos grados gira en total, de un lado al otro
SUAVIDAD = 0.25     # 0.05 = lento y suave, 1 = rápido y tembloroso
ZONA_QUIETA = 3     # no se mueve por cambios menores a estos grados
SEGUNDOS_SIN_CARA = 1.0


class Seguidor:
    """Convierte la posición de la cara (0 = izquierda, 1 = derecha) en un ángulo."""

    def __init__(self, invertir=False):
        self.signo = -1 if invertir else 1
        self.suave = 90.0
        self.angulo = 90

    def actualizar(self, x):
        meta = 90 + self.signo * (x - 0.5) * GIRO
        self.suave += SUAVIDAD * (meta - self.suave)
        if abs(self.suave - self.angulo) >= ZONA_QUIETA:
            self.angulo = round(self.suave)
        return self.angulo


def color_segun(x):
    return "VERDE" if 0.4 <= x <= 0.6 else "AZUL"


def main():
    import mediapipe as mp
    from mediapipe.tasks import python as tasks
    from mediapipe.tasks.python import vision
    from modelos import ruta_modelo

    parser = argparse.ArgumentParser()
    modulo_robot.agregar_opciones(parser)
    camara.agregar_opciones(parser)
    parser.add_argument("--invertir", action="store_true", help="si gira al lado contrario")
    op = parser.parse_args()

    opciones = vision.FaceDetectorOptions(
        base_options=tasks.BaseOptions(model_asset_path=ruta_modelo("cara")),
        running_mode=vision.RunningMode.VIDEO,
        min_detection_confidence=0.6,
    )
    seguidor = Seguidor(op.invertir)
    ojo = camara.Camara(op.camara)
    inicio = time.monotonic()
    ultima_cara = ultimo_envio = 0.0
    marca = -1
    try:
        with modulo_robot.Robot(op.puerto, op.simulado) as robot, \
                vision.FaceDetector.create_from_options(opciones) as detector:
            print("Presiona Q en la ventana de video para salir")
            while True:
                imagen = ojo.leer()
                if imagen is None:
                    time.sleep(0.2)
                    continue
                imagen = cv2.flip(imagen, 1)  # como un espejo
                ahora = time.monotonic()
                marca = max(marca + 1, int((ahora - inicio) * 1000))
                rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)
                caras = detector.detect_for_video(
                    mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), marca
                ).detections

                if caras:
                    # Si hay varias, sigue la más grande (la más cercana).
                    caja = max((c.bounding_box for c in caras), key=lambda b: b.width * b.height)
                    x = (caja.origin_x + caja.width / 2) / imagen.shape[1]
                    angulo = seguidor.actualizar(x)
                    ultima_cara = ahora
                    if ahora - ultimo_envio > 0.1:  # máximo 10 órdenes por segundo
                        robot.servo(angulo)
                        robot.color(color_segun(x))
                        ultimo_envio = ahora
                    esquina = (caja.origin_x + caja.width, caja.origin_y + caja.height)
                    cv2.rectangle(imagen, (caja.origin_x, caja.origin_y), esquina, (0, 255, 0), 2)
                    cv2.putText(imagen, f"{angulo} grados", (10, 30),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
                elif ahora - ultima_cara > SEGUNDOS_SIN_CARA:
                    robot.color("ROJO")

                cv2.imshow("Robot que te sigue", imagen)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    finally:
        ojo.cerrar()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
