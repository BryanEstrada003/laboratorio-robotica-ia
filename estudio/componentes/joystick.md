# Joystick

Son dos [potenciómetros](potenciometro.md) cruzados, uno para cada dirección, y un [botón](boton.md) debajo de la palanca.

```ficha
joystick
```

## Cómo se conecta

Los dos ejes van a entradas analógicas. El botón, a un pin digital con `INPUT_PULLUP`.

**El error más común:** creer que en reposo da exactamente 512. Cada uno tiene su propio centro: mídanlo.

## Pruébenlo

Abran el **Monitor Serie** (9600). 

Suban este programa:

```cpp
void setup() { Serial.begin(9600); pinMode(2, INPUT_PULLUP); }

void loop() {
  Serial.print(analogRead(A0)); Serial.print(" ");
  Serial.print(analogRead(A1)); Serial.print(" ");
  Serial.println(digitalRead(2));
  delay(200);
}
```

```circuito
p-joystick
```

- **Si funciona:** en reposo marca cerca de 512 en los dos ejes, cambia al mover la palanca y el último número baja a 0 al apretarla.
- **Si no:** revisen que +5V y GND no estén cambiados.
