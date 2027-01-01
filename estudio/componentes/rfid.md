# Lector RFID RC522

Le presta energía a la tarjeta por el aire, y ella responde con su número.

```ficha
rfid
```

## Cómo se conecta

Respeten el orden de los pines. Usa **3.3V**, aunque todo lo demás esté a 5 V.

**El error más común:** conectarlo a 5 V: se daña.

**Sobre los libros:** las páginas de Torrente explican SPI, la forma en que el lector habla con el Arduino, no el lector en sí.

## Pruébenlo

Va a **3.3V**, nunca a 5V. Las señales del UNO son de 5 V: suele funcionar así, pero lo más seguro es usar un adaptador de nivel. Instalen la librería **MFRC522**. Abran el **Monitor Serie** (9600). 

Suban este programa:

```cpp
#include <SPI.h>
#include <MFRC522.h>
MFRC522 rfid(10, 9);   // SDA, RST

void setup() {
  Serial.begin(9600);
  SPI.begin();
  rfid.PCD_Init();
  delay(100);
  rfid.PCD_DumpVersionToSerial();
}

void loop() {}
```

```circuito
p-rfid
```

- **Si funciona:** muestra la versión del chip, por ejemplo `0x91` o `0x92`.
- **Si no:** si dice `0x00` o `0xFF`, no hay comunicación: revisen cada cable y la soldadura de las patas.
