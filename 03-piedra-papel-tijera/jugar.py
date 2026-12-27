"""PROYECTO 3, PASO 3 - Jugar contra el robot.

    uv run python 03-piedra-papel-tijera/jugar.py --simulado

El robot señala su jugada con el servo sobre un cartón con tres dibujos.
"""

import argparse
import random
import time
from collections import Counter

import cv2
import joblib

from manos import ARCHIVO_MODELO, GESTOS, DetectorManos, dibujar, escribir
import camara
import robot as modulo_robot

ANGULOS = {"piedra": 30, "papel": 90, "tijera": 150}
GANA_A = {"piedra": "tijera", "papel": "piedra", "tijera": "papel"}
SEGURIDAD_MINIMA = 0.7


def quien_gana(persona, robot):
    if persona == robot:
        return "empate"
    return "persona" if GANA_A[persona] == robot else "robot"


def votar(lecturas, minimo=5):
    """La jugada es la que más se repitió; None si no hay una clara."""
    if len(lecturas) < minimo:
        return None
    gesto, veces = Counter(lecturas).most_common(1)[0]
    return gesto if veces > len(lecturas) / 2 else None


def main():
    parser = argparse.ArgumentParser()
    modulo_robot.agregar_opciones(parser)
    camara.agregar_opciones(parser)
    op = parser.parse_args()
    if not ARCHIVO_MODELO.exists():
        raise SystemExit("Falta el modelo. Primero usa capturar.py y entrenar.py.")
    # Un .joblib puede ejecutar código al abrirse: usa solo los que entrenaron ustedes.
    modelo = joblib.load(ARCHIVO_MODELO)

    marcador = Counter()
    fase, inicio_fase = "esperar", time.monotonic()
    lecturas, jugada_robot, mensaje, ultimo_pitido = [], None, "ESPACIO para jugar", 0
    ojo, detector = camara.Camara(op.camara), DetectorManos()
    try:
        with modulo_robot.Robot(op.puerto, op.simulado) as robot:
            while True:
                imagen = ojo.leer()
                if imagen is None:
                    time.sleep(0.2)
                    continue
                imagen = cv2.flip(imagen, 1)
                numeros, puntos = detector.buscar(imagen)
                dibujar(imagen, puntos)
                gesto = None
                if numeros is not None:
                    probabilidades = modelo.predict_proba([numeros])[0]
                    if probabilidades.max() >= SEGURIDAD_MINIMA:
                        gesto = str(modelo.classes_[probabilidades.argmax()])
                tiempo = time.monotonic() - inicio_fase
                tecla = cv2.waitKey(1) & 0xFF
                if tecla == ord("q"):
                    break

                if fase == "esperar" and tecla == ord(" "):
                    # Elige ANTES de mirar tu mano: así no hace trampa.
                    jugada_robot = random.choice(GESTOS)
                    fase, inicio_fase, lecturas, ultimo_pitido = "contar", time.monotonic(), [], 0
                    robot.color("BLANCO")
                    robot.servo(90)
                elif fase == "contar":
                    segundo = int(tiempo) + 1
                    if segundo > 3:
                        fase, inicio_fase = "mirar", time.monotonic()
                    else:
                        mensaje = str(4 - segundo)
                        if segundo != ultimo_pitido:
                            robot.nota(600, 80, esperar=False)
                            ultimo_pitido = segundo
                elif fase == "mirar":
                    mensaje = "YA!"
                    if gesto:
                        lecturas.append(gesto)
                    if tiempo > 1.0:
                        jugada = votar(lecturas)
                        if jugada is None:
                            mensaje = "No vi bien tu mano. ESPACIO para repetir"
                            robot.color("AMARILLO")
                        else:
                            robot.servo(ANGULOS[jugada_robot])
                            resultado = quien_gana(jugada, jugada_robot)
                            marcador[resultado] += 1
                            mensaje = f"Tu: {jugada}  Robot: {jugada_robot}  -> {resultado}"
                            color = {"persona": "VERDE", "robot": "ROJO", "empate": "AZUL"}
                            robot.color(color[resultado])
                        fase = "esperar"

                escribir(imagen, mensaje)
                escribir(imagen, f"Personas {marcador['persona']}  Robot {marcador['robot']}", 70)
                if gesto:
                    escribir(imagen, f"Veo: {gesto}", 105, (0, 255, 0))
                cv2.imshow("Piedra, papel o tijera", imagen)
    finally:
        ojo.cerrar()
        detector.cerrar()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
