# Sensor de movimiento PIR

Tiene dos ojos de calor. Si uno ve algo tibio antes que el otro, sabe que se movió.

```ficha
pir
```

## Cómo se conecta

OUT va a un pin digital. El orden de las patas cambia según la marca: **lean lo impreso**, a veces está debajo de la cúpula.

**El error más común:** probarlo apenas encendido. Déjenlo quieto un minuto antes de juzgarlo.

## Pruébenlo

Abran el **Monitor Serie** (9600). Déjenlo quieto **un minuto** después de encender.

Suban este programa:

```cpp
void setup() { Serial.begin(9600); pinMode(2, INPUT); }

void loop() {
  Serial.println(digitalRead(2));
  delay(300);
}
```

```circuito
p-pir
```

- **Si funciona:** marca 1 cuando alguien se mueve enfrente y vuelve a 0 después.
- **Si no:** lean las patas impresas y giren la perilla de tiempo al mínimo.
