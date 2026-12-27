"""PROYECTO 5, PASO 2 - Transferencia de aprendizaje.

    uv run python 05-reciclaje/entrenar.py

MobileNet ya aprendió a "ver" con miles de imágenes. Solo entrenamos la última
parte, por eso bastan pocas fotos.
"""

from pathlib import Path

import cv2
import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import LeaveOneGroupOut, cross_val_predict

from vision import ARCHIVO_MODELO, CLASES, DATOS, Resumidor


def sesion_de(archivo):
    """papel.20270105-160000_001.jpg -> 20270105-160000"""
    return Path(archivo).name.split(".")[1].split("_")[0]


def nuevo_modelo():
    return LogisticRegression(C=10, max_iter=2000)


def main():
    archivos = [(a, c) for c in CLASES for a in sorted((DATOS / c).glob("*.jpg"))]
    if len({c for _, c in archivos}) < len(CLASES):
        raise SystemExit("Faltan fotos de alguna clase. Usa capturar.py.")
    resumir = Resumidor()
    X = np.array([resumir(cv2.imread(str(a))) for a, _ in archivos])
    resumir.cerrar()
    y = np.array([c for _, c in archivos])
    sesiones = np.array([sesion_de(a) for a, _ in archivos])

    completas = all(set(y[sesiones != s]) == set(CLASES) for s in set(sesiones))
    if len(set(sesiones)) >= 2 and completas:
        # Cada sesión se examina con una IA que nunca vio esa luz ni ese fondo.
        dicho = cross_val_predict(nuevo_modelo(), X, y, groups=sesiones, cv=LeaveOneGroupOut())
        print(f"Fotos: {len(y)} en {len(set(sesiones))} sesiones")
        print(f"Aciertos en sesiones nuevas: {(dicho == y).mean():.0%}\n")
        print("Filas = objeto real, columnas = lo que dijo la IA")
        print(" " * 8 + "".join(f"{c:>8}" for c in CLASES))
        for c, fila in zip(CLASES, confusion_matrix(y, dicho, labels=list(CLASES))):
            print(f"{c:>8}" + "".join(f"{n:>8}" for n in fila))
    else:
        print("Sin examen: hagan 2 o más sesiones, cada una con las tres clases.")

    joblib.dump(nuevo_modelo().fit(X, y), ARCHIVO_MODELO)
    print("\nModelo guardado en", ARCHIVO_MODELO)


if __name__ == "__main__":
    main()
