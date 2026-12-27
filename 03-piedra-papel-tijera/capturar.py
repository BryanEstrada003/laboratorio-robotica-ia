"""PROYECTO 3, PASO 1 - Crear los datos.

    uv run python 03-piedra-papel-tijera/capturar.py --persona ana

Mantén presionada la tecla 1 (piedra), 2 (papel) o 3 (tijera) mientras mueves
un poco la mano. Suelta y cambia de posición: cada vez cuenta como otra "toma".
Guarda solo coordenadas, ninguna foto.
"""

import argparse
import csv
import time
import uuid

import cv2

from manos import ARCHIVO_DATOS, GESTOS, DetectorManos, dibujar, escribir
import camara

PAUSA_NUEVA_TOMA = 1.0  # segundos sin grabar para que empiece otra toma


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--persona", required=True, help="un apodo")
    camara.agregar_opciones(parser)
    op = parser.parse_args()

    cuenta = {g: 0 for g in GESTOS}
    ojo, detector = camara.Camara(op.camara), DetectorManos()
    nuevo = not ARCHIVO_DATOS.exists()
    toma, ultimo, gesto_anterior = "", 0.0, None
    try:
        with ARCHIVO_DATOS.open("a", newline="") as f:
            escritor = csv.writer(f)
            if nuevo:
                escritor.writerow(["persona", "gesto", "toma"] + [f"p{i}" for i in range(42)])
            while True:
                imagen = ojo.leer()
                if imagen is None:
                    time.sleep(0.2)
                    continue
                imagen = cv2.flip(imagen, 1)
                numeros, puntos = detector.buscar(imagen)
                tecla = cv2.waitKey(1) & 0xFF
                if tecla == ord("q"):
                    break
                if tecla in (ord("1"), ord("2"), ord("3")) and numeros is not None:
                    gesto, ahora = GESTOS[tecla - ord("1")], time.monotonic()
                    if gesto != gesto_anterior or ahora - ultimo > PAUSA_NUEVA_TOMA:
                        toma = uuid.uuid4().hex[:8]
                    gesto_anterior, ultimo = gesto, ahora
                    escritor.writerow([op.persona, gesto, toma] + [f"{n:.4f}" for n in numeros])
                    cuenta[gesto] += 1
                dibujar(imagen, puntos)
                escribir(imagen, "1 piedra  2 papel  3 tijera  Q salir")
                escribir(imagen, "  ".join(f"{g}:{n}" for g, n in cuenta.items()), 70)
                cv2.imshow("Crear datos", imagen)
    finally:
        ojo.cerrar()
        detector.cerrar()
        cv2.destroyAllWindows()
    print("Guardado en", ARCHIVO_DATOS, cuenta)


if __name__ == "__main__":
    main()
