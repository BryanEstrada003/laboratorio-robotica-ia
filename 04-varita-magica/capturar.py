"""PROYECTO 4, PASO 1 - Guarda los gestos que envía captura.ino.

    uv run python 04-varita-magica/capturar.py --persona ana --gesto circulo --cantidad 20
"""

import argparse
import csv
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comun"))
from rasgos import MUESTRAS

GESTOS = ("circulo", "zigzag", "golpe", "quieto")


def leer_linea(texto):
    """'GESTO,512,...' -> lista de 80 números, o None si llegó incompleta."""
    partes = texto.strip().split(",")
    if partes[0] != "GESTO" or len(partes) != 1 + 2 * MUESTRAS:
        return None
    try:
        numeros = [int(p) for p in partes[1:]]
    except ValueError:
        return None
    return numeros if all(0 <= n <= 1023 for n in numeros) else None


def main():
    import serial
    from robot import buscar_puerto

    parser = argparse.ArgumentParser()
    parser.add_argument("--persona", required=True, help="un apodo")
    parser.add_argument("--gesto", required=True, choices=GESTOS)
    parser.add_argument("--cantidad", type=int, default=20)
    parser.add_argument("--puerto")
    parser.add_argument("--archivo", type=Path, default=AQUI / "gestos.csv")
    op = parser.parse_args()

    nuevo = not op.archivo.exists()
    with serial.Serial(op.puerto or buscar_puerto(), 115200, timeout=0.5) as puerto, \
            op.archivo.open("a", newline="") as archivo:
        escritor = csv.writer(archivo)
        if nuevo:
            escritor.writerow(["persona", "gesto"] + [f"x{i}" for i in range(MUESTRAS)]
                              + [f"y{i}" for i in range(MUESTRAS)])
        print(f"Presiona el joystick y haz '{op.gesto}'. Ctrl+C para terminar antes.")
        hechos = 0
        try:
            while hechos < op.cantidad:
                texto = puerto.readline().decode("ascii", "ignore")
                if not texto.startswith("GESTO"):
                    continue
                numeros = leer_linea(texto)
                if numeros is None:
                    print("  Llegó incompleto, repítelo")
                    continue
                escritor.writerow([op.persona, op.gesto] + numeros)
                archivo.flush()
                hechos += 1
                print(f"  {hechos}/{op.cantidad}")
        except KeyboardInterrupt:
            print("\nTerminado antes de tiempo")
    print("Guardado en", op.archivo)


if __name__ == "__main__":
    main()
