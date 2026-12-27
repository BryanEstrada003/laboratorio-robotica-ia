// MODELO DE DEMOSTRACIÓN hecho con gestos inventados por computadora.
// Reemplácenlo con el suyo: capturar.py y luego entrenar.py lo escriben de nuevo.
#ifndef MODELO_H
#define MODELO_H

const char* const NOMBRES[] = {"circulo", "golpe", "quieto", "zigzag"};

int predecir(const long* rasgos) {
  if (rasgos[1] <= 0L) {  // cruces_x
    if (rasgos[5] <= 739L) {  // recorrido_y
      return 2;  // quieto
    } else {
      return 1;  // golpe
    }
  } else {
    if (rasgos[1] <= 3L) {  // cruces_x
      return 0;  // circulo
    } else {
      return 3;  // zigzag
    }
  }
}

#endif
