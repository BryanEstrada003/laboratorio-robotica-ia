# Sensor de sonido KY-038

Escucha con un micrófono y un comparador decide si el ruido pasó el límite. Es el [taller 3](../t3-incendio/leccion.md) ya armado en una plaquita.

```ficha
sonido
```

## Cómo se conecta

Empiecen con DO a un pin digital. Giren la perilla hasta que la lucecita quede **apenas** apagada en silencio, y aplaudan.

**El error más común:** esperar que entienda palabras o mida decibeles. Solo nota cambios fuertes.

## Pruébenlo

La luz 13 de la placa sigue a la salida del sensor. Giren su perilla hasta que quede **apenas** apagada en silencio.

Suban este programa:

```cpp
void setup() { pinMode(2, INPUT); pinMode(13, OUTPUT); }

void loop() {
  digitalWrite(13, digitalRead(2));
}
```

```circuito
p-sonido
```

- **Si funciona:** al aplaudir cerca, la luz parpadea.
- **Si no:** sigan girando la perilla, despacio, en las dos direcciones.
