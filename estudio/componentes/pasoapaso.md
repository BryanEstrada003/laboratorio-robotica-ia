# Motor paso a paso 28BYJ-48

Avanza un pasito por cada orden. Contando pasos se sabe cuánto giró.

```ficha
pasoapaso
```

## Cómo se conecta

El motor se enchufa en su placa ULN2003, y la placa a cuatro pines. Trae ejemplos en el Arduino IDE: *Stepper*.

**El error más común:** pedirle que vaya rápido: es lento, y si lo apuran vibra sin girar.

## Pruébenlo

Suban este programa:

```cpp
#include <Stepper.h>
Stepper motor(2048, 8, 10, 9, 11);   // en este orden

void setup() { motor.setSpeed(10); }

void loop() {
  motor.step(2048);  delay(500);
  motor.step(-2048); delay(500);
}
```

```circuito
p-pasoapaso
```

- **Si funciona:** da una vuelta en cada sentido y las luces de la placa parpadean.
- **Si no:** si solo vibra, revisen el orden IN1 a IN4.
