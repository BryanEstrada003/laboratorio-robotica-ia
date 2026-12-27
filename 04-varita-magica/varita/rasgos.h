// Resume un gesto (40 posiciones del joystick) en 6 números llamados "rasgos".
// OJO: rasgos.py hace exactamente las mismas cuentas. Si cambias uno, cambia el otro.
#ifndef RASGOS_H
#define RASGOS_H

const int MUESTRAS = 40;
const int NUM_RASGOS = 6;
const int CENTRO = 512;
const int ZONA_MUERTA = 150;

// Para un eje: rango, veces que cruza el centro y recorrido total.
void rasgosDeEje(const int* datos, long* salida) {
  int minimo = datos[0], maximo = datos[0];
  int lado = 0;  // -1 izquierda, 1 derecha, 0 todavía en el centro
  long cruces = 0, recorrido = 0;
  for (int i = 0; i < MUESTRAS; i++) {
    int v = datos[i];
    if (v < minimo) minimo = v;
    if (v > maximo) maximo = v;
    if (i > 0) recorrido += (v > datos[i - 1]) ? v - datos[i - 1] : datos[i - 1] - v;
    int nuevo = (v > CENTRO + ZONA_MUERTA) ? 1 : (v < CENTRO - ZONA_MUERTA) ? -1 : 0;
    if (nuevo != 0) {
      if (lado != 0 && nuevo != lado) cruces++;
      lado = nuevo;
    }
  }
  salida[0] = maximo - minimo;
  salida[1] = cruces;
  salida[2] = recorrido;
}

void calcularRasgos(const int* x, const int* y, long* rasgos) {
  rasgosDeEje(x, rasgos);
  rasgosDeEje(y, rasgos + 3);
}

#endif
