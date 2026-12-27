// ROBOT BASE - lo usan los proyectos 2, 3, 5 y 6.
// Recibe órdenes de texto por USB (115200 baudios, una por línea):
//   HOLA            -> responde LISTO
//   SERVO 90        -> mueve la cabeza (de 10 a 170 grados)
//   COLOR AZUL      -> ROJO VERDE AZUL AMARILLO CIAN MORADO BLANCO APAGADO
//   NOTA 440 200    -> suena a 440 Hz durante 200 ms
//   SILENCIO        -> apaga el sonido
// Pruébalo primero a mano desde el Monitor Serie (elige "Nueva línea").

#include <Servo.h>
#include <string.h>
#include <stdlib.h>

const int PIN_BUZZER = 6;
const int PIN_SERVO = 7;
// Si pides ROJO y sale otro color, intercambia estos números.
const int PIN_ROJO = 11;
const int PIN_VERDE = 10;
const int PIN_AZUL = 9;

const int ANGULO_MIN = 10;
const int ANGULO_MAX = 170;
const unsigned long MS_POR_PASO = 8;  // más grande = movimiento más lento

Servo cabeza;
int anguloActual = 90;
int anguloMeta = 90;
unsigned long ultimoPaso = 0;

char linea[32];
byte largo = 0;
bool lineaMuyLarga = false;

struct Color { const char* nombre; bool r, g, b; };
const Color COLORES[] = {
  {"ROJO", 1, 0, 0}, {"VERDE", 0, 1, 0}, {"AZUL", 0, 0, 1},
  {"AMARILLO", 1, 1, 0}, {"CIAN", 0, 1, 1}, {"MORADO", 1, 0, 1},
  {"BLANCO", 1, 1, 1}, {"APAGADO", 0, 0, 0}
};
const int NUM_COLORES = sizeof(COLORES) / sizeof(COLORES[0]);

void ponerColor(bool r, bool g, bool b) {
  digitalWrite(PIN_ROJO, r ? HIGH : LOW);
  digitalWrite(PIN_VERDE, g ? HIGH : LOW);
  digitalWrite(PIN_AZUL, b ? HIGH : LOW);
}

// Convierte texto en número. Devuelve false si no es un número entero limpio.
bool leerNumero(const char* texto, long &valor) {
  if (texto == NULL || *texto == '\0') return false;
  char* fin;
  valor = strtol(texto, &fin, 10);
  return *fin == '\0';
}

bool ejecutar(char* orden) {
  char* nombre = strtok(orden, " ");
  char* a = strtok(NULL, " ");
  char* b = strtok(NULL, " ");
  if (nombre == NULL || strtok(NULL, " ") != NULL) return false;

  if (strcmp(nombre, "HOLA") == 0 && a == NULL) {
    Serial.println(F("LISTO"));
    return true;
  }
  if (strcmp(nombre, "SILENCIO") == 0 && a == NULL) {
    noTone(PIN_BUZZER);
    return true;
  }
  if (strcmp(nombre, "COLOR") == 0 && a != NULL && b == NULL) {
    for (int i = 0; i < NUM_COLORES; i++) {
      if (strcmp(a, COLORES[i].nombre) == 0) {
        ponerColor(COLORES[i].r, COLORES[i].g, COLORES[i].b);
        return true;
      }
    }
    return false;
  }
  long n1, n2;
  if (strcmp(nombre, "SERVO") == 0 && b == NULL && leerNumero(a, n1)) {
    if (n1 < ANGULO_MIN || n1 > ANGULO_MAX) return false;
    anguloMeta = (int)n1;
    return true;
  }
  if (strcmp(nombre, "NOTA") == 0 && leerNumero(a, n1) && leerNumero(b, n2)) {
    if (n1 < 100 || n1 > 5000 || n2 < 1 || n2 > 2000) return false;
    tone(PIN_BUZZER, (unsigned int)n1, (unsigned long)n2);
    return true;
  }
  return false;
}

void leerOrdenes() {
  while (Serial.available() > 0) {
    char c = Serial.read();
    if (c == '\r') continue;
    if (c == '\n') {
      linea[largo] = '\0';
      if (largo > 0 || lineaMuyLarga) {
        bool bien = !lineaMuyLarga && ejecutar(linea);
        Serial.println(bien ? F("OK") : F("ERROR"));
      }
      largo = 0;
      lineaMuyLarga = false;
    } else if (largo < sizeof(linea) - 1) {
      linea[largo++] = c;
    } else {
      lineaMuyLarga = true;
    }
  }
}

// Avanza un grado cada vez: así la cabeza no da tirones.
void moverServo() {
  if (anguloActual == anguloMeta || millis() - ultimoPaso < MS_POR_PASO) return;
  ultimoPaso = millis();
  anguloActual += (anguloMeta > anguloActual) ? 1 : -1;
  cabeza.write(anguloActual);
}

void setup() {
  pinMode(PIN_ROJO, OUTPUT);
  pinMode(PIN_VERDE, OUTPUT);
  pinMode(PIN_AZUL, OUTPUT);
  pinMode(PIN_BUZZER, OUTPUT);
  ponerColor(0, 0, 0);
  cabeza.write(anguloActual);
  cabeza.attach(PIN_SERVO);
  Serial.begin(115200);
  Serial.println(F("LISTO"));
}

void loop() {
  leerOrdenes();
  moverServo();
}
