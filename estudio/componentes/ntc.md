# NTC (sensor de calor)

Es una resistencia que se relaja con el calor: cuanto más caliente está, más corriente deja pasar.

```ficha
ntc
```

## Véanlo funcionar

```pieza
ntc
```

## Cómo se conecta

En un **divisor**, igual que la LDR. En el [taller 3](../t3-incendio/leccion.md) va de 5 V a la entrada del chip, con 4.7 kΩ hacia GND: con más calor, sube el voltaje.

**El error más común:** acercarle fuego para probarla. **No hace falta:** los dedos o aire tibio alcanzan.

## ¿Está buena?

Midan sus ohmios al aire y luego apretada entre los dedos: el número debe **bajar** de a poco. Anoten el valor en frío: es el dato que necesitamos.

## Pruébenlo

Suban este programa y abran el **Monitor Serie** (9600):

```cpp
void setup() { Serial.begin(9600); }

void loop() {
  Serial.println(analogRead(A0));
  delay(300);
}
```

```circuito
p-ntc
```

- **Si funciona:** el número **sube** al apretarla entre los dedos.
- **Si no:** si marca 0 o 1023 fijo, hay un cable suelto o un corto.
