# DHT11 (temperatura y humedad)

Trae un pequeño chip que mide y envía los números ya listos, uno detrás de otro, por un solo cable.

```ficha
dht11
```

## Cómo se conecta

El de nuestro kit viene en una plaquita de 3 patas. El orden cambia según la marca: **lean lo impreso**. En el programa hace falta una librería.

**El error más común:** pedirle datos muchas veces por segundo: contesta con error.

**Sobre los libros:** Torrente explica el DHT22, un hermano más preciso. Sirve para entender la idea; los rangos del nuestro están en la tabla de arriba.

## Pruébenlo

El orden de las patas cambia según la placa: **lean lo impreso**. Instalen la librería **DHT sensor library** de Adafruit (Gestor de librerías). Abran el **Monitor Serie** (9600). 

Suban este programa:

```cpp
#include <DHT.h>
DHT dht(2, DHT11);

void setup() { Serial.begin(9600); dht.begin(); }

void loop() {
  delay(2000);
  Serial.print(dht.readTemperature()); Serial.print(" C  ");
  Serial.println(dht.readHumidity());
}
```

```circuito
p-dht11
```

- **Si funciona:** muestra temperatura y humedad, y la humedad sube al echarle aliento.
- **Si no:** si dice `nan`, revisen las patas y que el programa use el pin 2.
