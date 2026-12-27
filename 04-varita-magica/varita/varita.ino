// PROYECTO 4, PASO 3 - LA VARITA MÁGICA
// La IA corre DENTRO del Arduino: no necesita la computadora, solo energía.
// modelo.h lo escribe entrenar.py con los gestos que ustedes grabaron.

#include <Servo.h>
#include "rasgos.h"
#include "modelo.h"

const int PIN_X = A0;
const int PIN_Y = A1;
const int PIN_BOTON = 2;
const int PIN_BUZZER = 6;
const int PIN_SERVO = 7;
const int PIN_ROJO = 11;
const int PIN_VERDE = 10;
const int PIN_AZUL = 9;
const unsigned long MS_ENTRE_MUESTRAS = 25;

Servo servo;
int x[MUESTRAS];
int y[MUESTRAS];

void color(int r, int g, int b) {
  digitalWrite(PIN_ROJO, r);
  digitalWrite(PIN_VERDE, g);
  digitalWrite(PIN_AZUL, b);
}

void nota(int frecuencia, int ms) {
  tone(PIN_BUZZER, frecuencia);
  delay(ms);
  noTone(PIN_BUZZER);
}

// ---- Los hechizos: cámbienlos a su gusto ----
void lanzarHechizo(const char* gesto) {
  if (strcmp(gesto, "circulo") == 0) {          // escudo
    color(0, 0, 1);
    for (int f = 400; f <= 1200; f += 100) nota(f, 40);
  } else if (strcmp(gesto, "zigzag") == 0) {    // rayo
    for (int i = 0; i < 6; i++) {
      color(1, 1, 0);
      nota(1800, 40);
      color(0, 0, 0);
      nota(900, 40);
    }
  } else if (strcmp(gesto, "golpe") == 0) {     // martillo
    color(1, 0, 0);
    servo.write(150);
    nota(150, 300);
    servo.write(90);
    delay(300);
  } else {                                      // quieto: no pasa nada
    delay(200);
  }
  delay(300);
  color(0, 0, 0);
}

void setup() {
  pinMode(PIN_BOTON, INPUT_PULLUP);
  pinMode(PIN_BUZZER, OUTPUT);
  pinMode(PIN_ROJO, OUTPUT);
  pinMode(PIN_VERDE, OUTPUT);
  pinMode(PIN_AZUL, OUTPUT);
  servo.write(90);
  servo.attach(PIN_SERVO);
  Serial.begin(115200);
}

void loop() {
  if (digitalRead(PIN_BOTON) == HIGH) return;

  color(0, 1, 0);  // verde: haz el gesto ahora
  for (int i = 0; i < MUESTRAS; i++) {
    x[i] = analogRead(PIN_X);
    y[i] = analogRead(PIN_Y);
    delay(MS_ENTRE_MUESTRAS);
  }
  color(0, 0, 0);

  long rasgos[NUM_RASGOS];
  calcularRasgos(x, y, rasgos);
  unsigned long antes = micros();
  int clase = predecir(rasgos);
  unsigned long tardo = micros() - antes;

  Serial.print(NOMBRES[clase]);
  Serial.print(F("  (la IA tardo "));
  Serial.print(tardo);
  Serial.println(F(" microsegundos)"));

  lanzarHechizo(NOMBRES[clase]);
  while (digitalRead(PIN_BOTON) == LOW) delay(10);
}
