# Lección 4. Sensores: del mundo a un número

Al terminar sabrán convertir luz y calor en números, que es lo que hace cualquier robot para sentir.

## Pregunta para empezar

El Arduino solo sabe medir **voltaje**. Una LDR cambia su **resistencia**. ¿Cómo hacen para que la placa "vea" la luz? Anoten su idea.

## Armen primero

```piezas
l4-sensores
```

```circuito
l4-sensores
```

## Experimento: tapar y calentar

```cpp
const int PIN_LUZ = A0;
const int PIN_CALOR = A1;

void setup() { Serial.begin(115200); }

void loop() {
  int luz = analogRead(PIN_LUZ);
  int calor = analogRead(PIN_CALOR);
  Serial.print("luz: ");
  Serial.print(luz);
  Serial.print("   calor: ");
  Serial.println(calor);
  delay(500);
}
```

Antes de mover algo, digan si cada número va a **subir o bajar**. Después tapen la LDR con la mano y aprieten la NTC entre los dedos.

| | Normal | Tapada | Con linterna |
|---|---|---|---|
| Luz | | | |

| | Cuarto | Con los dedos |
|---|---|---|
| Calor | | |

## La idea clave

Dos resistencias en fila se reparten los 5 V: es el **divisor de voltaje** de la lección 1. Si una es el sensor, al cambiar su resistencia cambia el voltaje del punto medio, y eso es lo que mide el pin.

El Arduino convierte de 0 a 5 V en un número de **0 a 1023**: `voltaje = número × 5 / 1023`.

Muevan la luz y miren qué le pasa al número:

```pieza
ldr
```

```pieza
ntc
```

## De número a decisión

Cambien el `loop` del programa por este y dejen el `setup` igual:

```cpp
const int LIMITE = 400;   // cámbienlo por el suyo

void loop() {
  if (analogRead(A0) < LIMITE) {
    Serial.println("Está oscuro");
  }
  delay(500);
}
```

Eso mismo hacía el comparador del [taller 3](../t3-incendio/leccion.md) con la perilla. Aquí el límite es un número en el programa.

## Preguntas

**1.** Con más luz, ¿el número de A0 sube o baja en este circuito?

```respuesta
**Sube.** Con más luz la LDR tiene menos resistencia, y el punto medio queda más cerca de 5 V.
```

**2.** ¿Y si cambian de lugar la LDR y la resistencia de 10 kΩ?

```respuesta
Al revés: con más luz el número **baja**.
```

**3.** A1 marca 327. ¿Cuántos voltios son?

```respuesta
`327 × 5 / 1023 ≈ 1.6 V`. Con nuestra NTC supuesta, es cerca de 25 °C.
```

## Retos

- **Explorador:** hagan un "medidor de sol": anoten el número en cuatro lugares de la casa.
- **Constructor:** enciendan el [RGB](../componentes/rgb.md) en azul si hace frío y en rojo si hace calor.
- **Mentor:** que el límite de luz se ajuste solo al encender: midan el cuarto durante dos segundos.
- **Detectives:** el número de A0 queda siempre en 1023. ¿Qué cable puede faltar?

```respuesta
**Detectives:** la resistencia de 10 kΩ no llega a GND. Sin ella, nada tira el punto medio hacia abajo.
```

````profundizar
### ¿Por qué 10 kΩ y 4.7 kΩ?

El divisor cambia más cuando la resistencia fija se parece a la del sensor en la zona que les interesa. La LDR de un cuarto iluminado ronda algunos kΩ; la NTC, 10 kΩ a 25 °C y menos al calentarse.

### De 0 a 1023

Son 10 bits: 2¹⁰ = 1024 valores. Cada paso vale unos 4.9 mV.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 203 a 205 | NTC, PTC y LDR | ¿Qué le pasa a cada una cuando sube lo que mide? |

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 392 a 395 | Fotorresistores | ¿Qué cambia al usar la resistencia como pull-down o como pull-up? |
| 423 a 425 | Termistores | ¿Cómo sabe el Arduino la temperatura si solo mide voltaje? |

## ¿Cómo sé que lo aprendí?

- [ ] Predije si cada número subía o bajaba antes de probar.
- [ ] Puedo dibujar un divisor con un sensor.
- [ ] Elegí un límite a partir de mis propias mediciones.
