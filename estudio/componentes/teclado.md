# Teclado 4x4

Las teclas forman una cuadrícula. Al apretar una se une su fila con su columna, y el cruce dice cuál fue.

```ficha
teclado
```

## Cómo se conecta

Ocho pines digitales seguidos. En el programa hace falta la librería *Keypad*.

**El error más común:** suponer cuáles son las filas. Con el multímetro en continuidad, aprieten una tecla y busquen qué dos cables pitan.

## Pruébenlo

Con el teclado de frente, su pata 1 va al pin 9 y la 8 al pin 2, en orden. Instalen la librería **Keypad**. Abran el **Monitor Serie** (9600). 

Suban este programa:

```cpp
#include <Keypad.h>
char teclas[4][4] = {{'1','2','3','A'}, {'4','5','6','B'}, {'7','8','9','C'}, {'*','0','#','D'}};
byte filas[4] = {9, 8, 7, 6};
byte columnas[4] = {5, 4, 3, 2};
Keypad teclado = Keypad(makeKeymap(teclas), filas, columnas, 4, 4);

void setup() { Serial.begin(9600); }

void loop() {
  char t = teclado.getKey();
  if (t) Serial.println(t);
}
```

```circuito
p-teclado
```

- **Si funciona:** cada tecla escribe su letra o número.
- **Si no:** si salen cambiadas, inviertan el orden de los ocho cables.
