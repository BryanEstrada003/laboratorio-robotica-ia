"""PROYECTO 3, PASO 2 - Entrenar y tomar examen a la IA.

    uv run python 03-piedra-papel-tijera/entrenar.py
    uv run python 03-piedra-papel-tijera/entrenar.py --probar-con ana
"""

import argparse
import csv

import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from manos import ARCHIVO_DATOS, ARCHIVO_MODELO, GESTOS


def nuevo_modelo():
    return make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))


def cargar(archivo):
    with open(archivo, newline="") as f:
        filas = list(csv.DictReader(f))
    X = np.array([[float(r[f"p{i}"]) for i in range(42)] for r in filas])
    return (X, np.array([r["gesto"] for r in filas]),
            np.array([r["persona"] for r in filas]), np.array([r["toma"] for r in filas]))


def separar(y, personas, tomas, probar_con=None):
    """Índices de entrenamiento y examen.

    Las fotos seguidas de una misma toma son casi iguales. Si unas fueran al
    entrenamiento y otras al examen, sería como ver las respuestas antes.
    """
    if probar_con:
        prueba = personas == probar_con
        if not prueba.any() or prueba.all():
            raise SystemExit(f"Necesito datos de {probar_con} y de alguien más.")
        return np.where(~prueba)[0], np.where(prueba)[0]
    for semilla in range(50):
        e, p = next(GroupShuffleSplit(1, test_size=0.3, random_state=semilla).split(y, y, tomas))
        if set(y[e]) == set(y[p]) == set(y):
            return e, p
    raise SystemExit("Graba más tomas de cada gesto (mínimo 4, en posiciones distintas).")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--probar-con", metavar="PERSONA")
    op = parser.parse_args()
    if not ARCHIVO_DATOS.exists():
        raise SystemExit("Todavía no hay datos. Primero usa capturar.py.")
    X, y, personas, tomas = cargar(ARCHIVO_DATOS)
    if set(y) != set(GESTOS) or any(len(set(tomas[y == g])) < 2 for g in GESTOS):
        raise SystemExit("Faltan datos: graba varias tomas de piedra, papel y tijera.")

    e, p = separar(y, personas, tomas, op.probar_con)
    if set(y[e]) != set(GESTOS):
        raise SystemExit("Las demás personas también deben grabar los tres gestos.")
    dicho = nuevo_modelo().fit(X[e], y[e]).predict(X[p])
    print(f"Aprendió de {len(e)} ejemplos y se examinó con {len(p)}")
    print(f"Aciertos: {accuracy_score(y[p], dicho):.0%}\n")
    print("Filas = gesto real, columnas = lo que dijo la IA")
    print(" " * 8 + "".join(f"{g:>8}" for g in GESTOS))
    for g, fila in zip(GESTOS, confusion_matrix(y[p], dicho, labels=list(GESTOS))):
        print(f"{g:>8}" + "".join(f"{n:>8}" for n in fila))

    joblib.dump(nuevo_modelo().fit(X, y), ARCHIVO_MODELO)
    print("\nModelo guardado en", ARCHIVO_MODELO)


if __name__ == "__main__":
    main()
