# Acelerómetro MPU6050

Siente empujones y la gravedad. Con eso sabe si está quieto, inclinado o moviéndose.

```ficha
acelerometro
```

## Cómo se conecta

SDA a A4 y SCL a A5. En el programa hace falta una librería.

**El error más común:** pensar que mide distancia o posición. Mide **cambios** de velocidad.

## Pruébenlo

Abran el **Monitor Serie** (9600). Este programa busca quién contesta por los cables SDA y SCL, sin librerías.

Suban este programa:

```cpp
#include <Wire.h>

void setup() {
  Serial.begin(9600);
  Wire.begin();
  Wire.beginTransmission(0x68);
  Serial.println(Wire.endTransmission() == 0 ? "Responde" : "No responde");
}

void loop() {}
```

```circuito
p-acelerometro
```

- **Si funciona:** dice `Responde`.
- **Si no:** revisen SDA en A4 y SCL en A5, y que las patas estén soldadas.
