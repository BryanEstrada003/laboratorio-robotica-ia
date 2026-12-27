"""PROYECTO 4, PASO 2 - Entrena un árbol de decisión y lo convierte en modelo.h.

    uv run python 04-varita-magica/entrenar.py
    uv run python 04-varita-magica/entrenar.py --probar-con ana

Con --probar-con, la IA aprende de los demás y se examina con esa persona.
"""

import argparse
import csv
import math
from pathlib import Path

from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

from rasgos import MUESTRAS, NOMBRES_RASGOS, calcular_rasgos

AQUI = Path(__file__).resolve().parent


def cargar(archivo):
    rasgos, gestos, personas = [], [], []
    with open(archivo, newline="") as f:
        for fila in csv.DictReader(f):
            x = [int(fila[f"x{i}"]) for i in range(MUESTRAS)]
            y = [int(fila[f"y{i}"]) for i in range(MUESTRAS)]
            rasgos.append(calcular_rasgos(x, y))
            gestos.append(fila["gesto"])
            personas.append(fila["persona"])
    return rasgos, gestos, personas


def nuevo_arbol():
    return DecisionTreeClassifier(max_depth=4, min_samples_leaf=3, random_state=0)


def a_codigo(modelo, nota=""):
    """Escribe el árbol como if/else de C++ que se puede leer."""
    arbol = modelo.tree_

    def rama(nodo, margen):
        if arbol.children_left[nodo] == -1:
            clase = int(arbol.value[nodo][0].argmax())
            return f"{margen}return {clase};  // {modelo.classes_[clase]}\n"
        i = arbol.feature[nodo]
        # Los rasgos son enteros: comparar con el entero de abajo da lo mismo.
        corte = math.floor(arbol.threshold[nodo])
        return (f"{margen}if (rasgos[{i}] <= {corte}L) {{  // {NOMBRES_RASGOS[i]}\n"
                + rama(arbol.children_left[nodo], margen + "  ")
                + f"{margen}}} else {{\n"
                + rama(arbol.children_right[nodo], margen + "  ")
                + f"{margen}}}\n")

    nombres = ", ".join(f'"{c}"' for c in modelo.classes_)
    return (f"// Escrito por entrenar.py. {nota}\n"
            "#ifndef MODELO_H\n#define MODELO_H\n\n"
            f"const char* const NOMBRES[] = {{{nombres}}};\n\n"
            "int predecir(const long* rasgos) {\n" + rama(0, "  ") + "}\n\n#endif\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archivo", type=Path, default=AQUI / "gestos.csv")
    parser.add_argument("--probar-con", metavar="PERSONA")
    parser.add_argument("--salida", type=Path, default=AQUI / "varita" / "modelo.h")
    op = parser.parse_args()
    if not op.archivo.exists():
        raise SystemExit("Todavía no hay gestos. Primero usa capturar.py.")

    X, y, personas = cargar(op.archivo)
    if len(set(y)) < 2 or min(y.count(g) for g in set(y)) < 8:
        raise SystemExit("Graba al menos 8 ejemplos de 2 o más gestos.")

    if op.probar_con:
        if op.probar_con not in personas or len(set(personas)) < 2:
            raise SystemExit(f"Necesito gestos de {op.probar_con} y de alguien más.")
        prueba = [p == op.probar_con for p in personas]
        X_e = [r for r, t in zip(X, prueba) if not t]
        y_e = [g for g, t in zip(y, prueba) if not t]
        X_p = [r for r, t in zip(X, prueba) if t]
        y_p = [g for g, t in zip(y, prueba) if t]
    else:
        X_e, X_p, y_e, y_p = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)

    examen = nuevo_arbol().fit(X_e, y_e)
    prediccion = examen.predict(X_p)
    aciertos = accuracy_score(y_p, prediccion)
    clases = sorted(set(y))
    print(f"Aprendió de {len(y_e)} gestos y se examinó con {len(y_p)} que no había visto")
    print(f"Aciertos: {aciertos:.0%}\n")
    print("Filas = gesto real, columnas = lo que dijo la IA")
    print(" " * 10 + "".join(f"{c:>10}" for c in clases))
    for nombre, fila in zip(clases, confusion_matrix(y_p, prediccion, labels=clases)):
        print(f"{nombre:>10}" + "".join(f"{n:>10}" for n in fila))

    # Para el Arduino se entrena de nuevo con todos los datos.
    final = nuevo_arbol().fit(X, y)
    print("\nEsto es lo que aprendió la IA:\n")
    print(export_text(final, feature_names=NOMBRES_RASGOS, decimals=0))
    op.salida.write_text(a_codigo(final, f"Aciertos en el examen: {aciertos:.0%}"), encoding="utf-8")
    print("Modelo guardado en", op.salida)


if __name__ == "__main__":
    main()
