"""PROYECTO 5, PASO 3 - Clasificar y mover la compuerta.

    uv run python 05-reciclaje/clasificar.py --simulado
"""

import argparse
import time

import cv2
import joblib

from vision import ARCHIVO_MODELO, LADO, Resumidor
import camara
import robot as modulo_robot

ANGULOS = {"tapa": 40, "vacio": 90, "papel": 140}
COLORES = {"tapa": "AZUL", "vacio": "APAGADO", "papel": "VERDE"}
SEGURIDAD_MINIMA = 0.75
REPETICIONES = 8         # veces seguidas que debe ver lo mismo
SEGUNDOS_ABIERTA = 1.5


class Estable:
    """Solo acepta una respuesta cuando se repite varias veces seguidas."""

    def __init__(self, repeticiones=REPETICIONES):
        self.repeticiones, self.anterior, self.veces = repeticiones, None, 0

    def agregar(self, clase):
        self.veces = self.veces + 1 if clase == self.anterior else 1
        self.anterior = clase
        return clase if clase is not None and self.veces >= self.repeticiones else None


def main():
    parser = argparse.ArgumentParser()
    modulo_robot.agregar_opciones(parser)
    camara.agregar_opciones(parser)
    op = parser.parse_args()
    if not ARCHIVO_MODELO.exists():
        raise SystemExit("Falta el modelo. Primero usa capturar.py y entrenar.py.")
    # Un .joblib puede ejecutar código al abrirse: usa solo los que entrenaron ustedes.
    modelo = joblib.load(ARCHIVO_MODELO)
    estable, abierta_hasta, lista = Estable(), 0.0, True
    ojo, resumir = camara.Camara(op.camara), Resumidor()
    try:
        with modulo_robot.Robot(op.puerto, op.simulado) as robot:
            while True:
                imagen = ojo.leer()
                if imagen is None:
                    time.sleep(0.2)
                    continue
                foto = camara.recorte_central(imagen, LADO)
                p = modelo.predict_proba([resumir(foto)])[0]
                clase = str(modelo.classes_[p.argmax()]) if p.max() >= SEGURIDAD_MINIMA else None
                segura = estable.agregar(clase)
                ahora = time.monotonic()
                if ahora > abierta_hasta:
                    robot.servo(ANGULOS["vacio"])
                    if segura == "vacio":
                        lista = True  # el objeto ya cayó: puede venir otro
                        robot.color(COLORES["vacio"])
                    elif segura and lista:
                        robot.color(COLORES[segura])
                        robot.servo(ANGULOS[segura])
                        abierta_hasta, lista = ahora + SEGUNDOS_ABIERTA, False
                vista = cv2.resize(foto, (448, 448))
                cv2.putText(vista, f"{clase or 'no estoy segura'} {p.max():.0%}", (10, 35),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
                cv2.imshow("Reciclaje (Q para salir)", vista)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    finally:
        ojo.cerrar()
        resumir.cerrar()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
