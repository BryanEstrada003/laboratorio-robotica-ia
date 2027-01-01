# Servomotor SG90

Es un motor que obedece: le dicen un ángulo, va hasta ahí y se queda. Por dentro tiene un potenciómetro que le avisa en qué posición está.

```ficha
servo
```

## Véanlo funcionar

```pieza
servo
```

## Cómo se conecta

Naranja al pin 7, rojo a 5 V, café a GND. Para uno solo suele alcanzar el Arduino. Con más de uno, o si se reinicia, usen otra fuente de 5 V **con los GND unidos**.

**El error más común:** girarlo con la mano, a la fuerza, mientras está conectado: se rompen los engranajes, que son de plástico.

## ¿Está buena?

Suban el ejemplo *Servo > Sweep* del Arduino IDE (cambien el pin a 7): debe ir y volver sin trabarse. Si tiembla, casi siempre es falta de corriente.

## Pruébenlo

Suban este programa:

```cpp
#include <Servo.h>
Servo s;

void setup() { s.attach(7); }

void loop() {
  s.write(30);  delay(1000);
  s.write(150); delay(1000);
}
```

```circuito
p-servo
```

- **Si funciona:** va de un lado al otro cada segundo.
- **Si no:** si tiembla o el Arduino se reinicia, le falta corriente: aliméntenlo con la fuente de 5 V, con los GND unidos.
