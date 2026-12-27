// PROYECTO 1 - ALARMA DE VENTANA
// Ventana cerrada: los dos contactos de aluminio se tocan y el pin 2 lee LOW.
// Ventana abierta (o cable cortado): el pin 2 lee HIGH.
//
// Botón: toque corto = armar. Mantener 2 segundos = desarmar.

const int PIN_VENTANA = 2;
const int PIN_BOTON = 4;
const int PIN_BUZZER = 6;
const int PIN_ROJO = 11;
const int PIN_VERDE = 10;
const int PIN_AZUL = 9;

// ---- Números para experimentar (en milisegundos) ----
const unsigned long TIEMPO_SALIDA = 10000;    // para alejarte después de armar
const unsigned long TIEMPO_AVISO = 5000;      // para desarmar antes de la sirena
const unsigned long TIEMPO_SIRENA = 180000;   // después solo queda la luz
const unsigned long TIEMPO_DESARMAR = 2000;   // cuánto mantener el botón
const unsigned long TIEMPO_REBOTE = 50;       // ignora temblores del contacto

enum Estado { DESARMADA, SALIENDO, ARMADA, AVISO, SONANDO };
Estado estado = DESARMADA;
unsigned long inicioEstado = 0;

// Una entrada que ignora los rebotes.
struct Entrada {
  int pin;
  int estable;
  int ultima;
  unsigned long cambio;
};
Entrada ventana = {PIN_VENTANA, HIGH, HIGH, 0};
Entrada boton = {PIN_BOTON, HIGH, HIGH, 0};

unsigned long inicioPulsacion = 0;
bool pulsacionUsada = false;
bool toqueCorto = false;
bool toqueLargo = false;

void actualizar(struct Entrada &e) {
  int lectura = digitalRead(e.pin);
  if (lectura != e.ultima) {
    e.ultima = lectura;
    e.cambio = millis();
  }
  if (millis() - e.cambio >= TIEMPO_REBOTE) e.estable = lectura;
}

void leerBoton() {
  int antes = boton.estable;
  actualizar(boton);
  toqueCorto = false;
  toqueLargo = false;
  if (antes == HIGH && boton.estable == LOW) {
    inicioPulsacion = millis();
    pulsacionUsada = false;
  }
  if (boton.estable == LOW && !pulsacionUsada &&
      millis() - inicioPulsacion >= TIEMPO_DESARMAR) {
    toqueLargo = true;
    pulsacionUsada = true;
  }
  if (antes == LOW && boton.estable == HIGH && !pulsacionUsada) toqueCorto = true;
}

void color(int r, int g, int b) {
  digitalWrite(PIN_ROJO, r);
  digitalWrite(PIN_VERDE, g);
  digitalWrite(PIN_AZUL, b);
}

// Cambia el sonido solo cuando hace falta (0 = silencio), para que suene limpio.
int frecuenciaActual = 0;
void sonar(int frecuencia) {
  if (frecuencia == frecuenciaActual) return;
  frecuenciaActual = frecuencia;
  if (frecuencia == 0) noTone(PIN_BUZZER);
  else tone(PIN_BUZZER, frecuencia);
}

void cambiarA(int nuevo) {
  estado = (Estado)nuevo;
  inicioEstado = millis();
  sonar(0);
  const char* nombres[] = {"DESARMADA", "SALIENDO", "ARMADA", "AVISO", "SONANDO"};
  Serial.println(nombres[nuevo]);
}

void setup() {
  // INPUT_PULLUP: una resistencia interna mantiene el pin en HIGH.
  // Por eso no hace falta poner la de 10k.
  pinMode(PIN_VENTANA, INPUT_PULLUP);
  pinMode(PIN_BOTON, INPUT_PULLUP);
  pinMode(PIN_BUZZER, OUTPUT);
  pinMode(PIN_ROJO, OUTPUT);
  pinMode(PIN_VERDE, OUTPUT);
  pinMode(PIN_AZUL, OUTPUT);
  Serial.begin(115200);
  cambiarA(DESARMADA);
}

void loop() {
  actualizar(ventana);
  leerBoton();
  bool abierta = (ventana.estable == HIGH);
  unsigned long tiempo = millis() - inicioEstado;
  bool parpadeo = (millis() / 250) % 2 == 0;

  if (toqueLargo && estado != DESARMADA) {
    cambiarA(DESARMADA);
    return;
  }

  switch (estado) {
    case DESARMADA:
      color(0, 1, 0);  // verde
      if (toqueCorto) {
        if (abierta) {
          tone(PIN_BUZZER, 200, 400);  // no se puede armar con la ventana abierta
          Serial.println(F("Cierra la ventana primero"));
        } else {
          cambiarA(SALIENDO);
        }
      }
      break;

    case SALIENDO:
      color(0, 0, parpadeo);  // azul parpadeando
      if (tiempo >= TIEMPO_SALIDA) cambiarA(abierta ? AVISO : ARMADA);
      break;

    case ARMADA:
      color(0, 0, 1);  // azul fijo
      if (abierta) cambiarA(AVISO);
      break;

    case AVISO:
      color(1, 1, 0);  // amarillo
      sonar(parpadeo ? 1000 : 0);
      // Aunque vuelvan a cerrar la ventana, la alarma sigue adelante.
      if (tiempo >= TIEMPO_AVISO) cambiarA(SONANDO);
      break;

    case SONANDO:
      color(parpadeo, 0, 0);  // rojo parpadeando
      if (tiempo < TIEMPO_SIRENA) sonar(parpadeo ? 2200 : 1500);
      else sonar(0);
      break;
  }
}
