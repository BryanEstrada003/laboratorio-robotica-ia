// PROYECTO 4, PASO 1 - GRABAR GESTOS
// Presiona el botón del joystick y haz el gesto durante 1 segundo.
// El Arduino envía las 40 posiciones por USB; capturar.py las guarda.

const int PIN_X = A0;
const int PIN_Y = A1;
const int PIN_BOTON = 2;
const int PIN_LUZ = 10;      // RGB verde: encendida mientras graba

const int MUESTRAS = 40;
const unsigned long MS_ENTRE_MUESTRAS = 25;  // 40 x 25 ms = 1 segundo

int x[MUESTRAS];
int y[MUESTRAS];

void setup() {
  pinMode(PIN_BOTON, INPUT_PULLUP);
  pinMode(PIN_LUZ, OUTPUT);
  Serial.begin(115200);
  Serial.println(F("LISTO"));
}

void loop() {
  if (digitalRead(PIN_BOTON) == HIGH) return;

  digitalWrite(PIN_LUZ, HIGH);
  for (int i = 0; i < MUESTRAS; i++) {
    x[i] = analogRead(PIN_X);
    y[i] = analogRead(PIN_Y);
    delay(MS_ENTRE_MUESTRAS);
  }
  digitalWrite(PIN_LUZ, LOW);

  Serial.print(F("GESTO"));
  for (int i = 0; i < MUESTRAS; i++) { Serial.print(','); Serial.print(x[i]); }
  for (int i = 0; i < MUESTRAS; i++) { Serial.print(','); Serial.print(y[i]); }
  Serial.println();

  while (digitalRead(PIN_BOTON) == LOW) delay(10);  // espera a que lo sueltes
  delay(200);
}
