# Sensor de agua

El agua deja pasar un poquito de corriente entre sus líneas. Cuanto más se moja, más pasa.

```ficha
agua
```

## Cómo se conecta

S a A0 y − a GND. El + conviene a un pin digital: se enciende, se mide y se apaga, y así dura mucho más.

**El error más común:** dejarlo siempre encendido dentro del agua: las líneas se oxidan en días. Y nunca acerquen el agua a la protoboard.

## Pruébenlo

Suban este programa y abran el **Monitor Serie** (9600):

```cpp
void setup() { Serial.begin(9600); }

void loop() {
  Serial.println(analogRead(A0));
  delay(300);
}
```

Mojen solo la parte rayada, lejos de la protoboard, y desconéctenlo al terminar.

```circuito
p-agua
```

- **Si funciona:** seco marca cerca de 0, y el número sube al tocar las líneas con un dedo húmedo.
- **Si no:** revisen el orden de las patas impreso en la placa.
