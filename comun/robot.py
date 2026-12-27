"""Conexión entre la PC y el Arduino que tiene cargado robot_base.ino.

Prueba rápida:
    uv run python comun/robot.py              (con el Arduino conectado)
    uv run python comun/robot.py --simulado   (sin Arduino: muestra las órdenes)
"""

import argparse
import time

COLORES = ("ROJO", "VERDE", "AZUL", "AMARILLO", "CIAN", "MORADO", "BLANCO", "APAGADO")
ANGULO_MIN, ANGULO_MAX = 10, 170


def buscar_puerto():
    from serial.tools import list_ports

    # Solo puertos USB: ignora los puertos serie internos de la PC.
    puertos = [p.device for p in list_ports.comports() if p.vid is not None]
    if not puertos:
        raise SystemExit("No encuentro el Arduino. Revisa el cable USB o usa --simulado.")
    if len(puertos) > 1:
        raise SystemExit(f"Hay varias placas: {', '.join(puertos)}. Elige una con --puerto.")
    return puertos[0]


class Robot:
    def __init__(self, puerto=None, simulado=False):
        self.simulado = simulado
        self.enviadas = []  # historial, útil para pruebas
        self._ultima = {}
        self._serie = None
        if simulado:
            print("[robot simulado]")
            return
        import serial

        puerto = puerto or buscar_puerto()
        try:
            self._serie = serial.Serial(puerto, 115200, timeout=0.2, write_timeout=1)
        except serial.SerialException as error:
            raise SystemExit(f"No puedo abrir {puerto}. ¿Está abierto el Monitor Serie?\n{error}")
        # El UNO se reinicia al abrir el puerto: esperamos su saludo.
        limite = time.time() + 6
        while time.time() < limite:
            if self._serie.readline().strip() == b"LISTO":
                print(f"[robot conectado en {puerto}]")
                return
        self._serie.close()
        raise SystemExit("El Arduino no responde LISTO. ¿Cargaste robot_base.ino?")

    def _enviar(self, orden):
        self.enviadas.append(orden)
        if self.simulado:
            print("  robot <-", orden)
            return
        self._serie.reset_input_buffer()  # descarta los OK anteriores
        self._serie.write((orden + "\n").encode("ascii"))

    def _enviar_si_cambia(self, tipo, orden):
        if self._ultima.get(tipo) != orden:
            self._ultima[tipo] = orden
            self._enviar(orden)

    def servo(self, angulo):
        angulo = int(max(ANGULO_MIN, min(ANGULO_MAX, round(angulo))))
        self._enviar_si_cambia("servo", f"SERVO {angulo}")

    def color(self, nombre):
        nombre = nombre.upper()
        if nombre not in COLORES:
            raise ValueError(f"No conozco el color {nombre}")
        self._enviar_si_cambia("color", f"COLOR {nombre}")

    def nota(self, frecuencia, ms, esperar=True):
        self._enviar(f"NOTA {int(frecuencia)} {int(ms)}")
        if esperar and not self.simulado:
            time.sleep(ms / 1000 + 0.03)

    def cerrar(self):
        self._enviar("SILENCIO")
        self.color("APAGADO")
        self.servo(90)
        if self._serie:
            self._serie.flush()
            self._serie.close()
            self._serie = None

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.cerrar()


def agregar_opciones(parser):
    parser.add_argument("--puerto", help="por ejemplo /dev/ttyACM0 o COM3")
    parser.add_argument("--simulado", action="store_true", help="funciona sin Arduino")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Prueba el servo, el RGB y el buzzer")
    agregar_opciones(parser)
    op = parser.parse_args()
    with Robot(op.puerto, op.simulado) as robot:
        for nombre in COLORES[:3]:
            print("Color:", nombre)
            robot.color(nombre)
            time.sleep(1)
        for angulo in (40, 140, 90):
            print("Ángulo:", angulo)
            robot.servo(angulo)
            time.sleep(1.2)
        for frecuencia in (523, 659, 784):
            robot.nota(frecuencia, 200)
    print("Prueba terminada")
