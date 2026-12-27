"""PROYECTO 5, PASO 1 - Tomar fotos de los objetos (solo objetos, no personas).

    uv run python 05-reciclaje/capturar.py

Teclas: 1 papel, 2 tapa, 3 vacío, Q salir.
Hagan al menos 3 sesiones (ejecuten el programa 3 veces) cambiando luz y fondo.
"""

import argparse
import time

import cv2

from vision import CLASES, DATOS, LADO
import camara


def main():
    parser = argparse.ArgumentParser()
    camara.agregar_opciones(parser)
    op = parser.parse_args()
    sesion = time.strftime("%Y%m%d-%H%M%S")
    cuenta = {}
    for clase in CLASES:
        (DATOS / clase).mkdir(parents=True, exist_ok=True)
        cuenta[clase] = 0
    ojo = camara.Camara(op.camara)
    try:
        while True:
            imagen = ojo.leer()
            if imagen is None:
                time.sleep(0.2)
                continue
            foto = camara.recorte_central(imagen, LADO)
            tecla = cv2.waitKey(1) & 0xFF
            if tecla == ord("q"):
                break
            if ord("1") <= tecla < ord("1") + len(CLASES):
                clase = CLASES[tecla - ord("1")]
                cuenta[clase] += 1
                # Edge Impulse separa la etiqueta por el punto: papel.sesion_001.jpg
                archivo = DATOS / clase / f"{clase}.{sesion}_{cuenta[clase]:03d}.jpg"
                cv2.imwrite(str(archivo), foto)
                print(cuenta)
            cv2.imshow("1 papel  2 tapa  3 vacio  Q salir", cv2.resize(foto, (448, 448)))
    finally:
        ojo.cerrar()
        cv2.destroyAllWindows()
    print("Fotos en", DATOS)


if __name__ == "__main__":
    main()
