# Ultrasonido HC-SR04

Grita un sonido que no oímos y mide cuánto tarda en volver el eco, como un murciélago.

```ficha
ultrasonido
```

## Cómo se conecta

Echo y Trig van a dos pines digitales distintos. Hay que dejar unos 60 milisegundos entre medidas para no escuchar un eco viejo.

**El error más común:** apuntarlo a algo blando o inclinado: el sonido no vuelve.

## Pruébenlo

Abran el **Monitor Serie** (9600). 

Suban este programa:

```cpp
void setup() { Serial.begin(9600); pinMode(9, OUTPUT); pinMode(10, INPUT); }

void loop() {
  digitalWrite(9, HIGH); delayMicroseconds(10); digitalWrite(9, LOW);
  Serial.println(pulseIn(10, HIGH, 30000) / 58);   // centímetros
  delay(300);
}
```

```circuito
p-ultrasonido
```

- **Si funciona:** marca los centímetros a un cuaderno puesto enfrente.
- **Si no:** si siempre marca 0, revisen que Trig y Echo no estén cambiados.
