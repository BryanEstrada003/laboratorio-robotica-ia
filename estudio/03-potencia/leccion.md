# Lección 3. Potencia, PWM y servos

Al terminar sabrán dar "medio brillo" a un LED y mandar el cuello del [robot que te sigue](../../02-robot-que-te-sigue/guia.md) al ángulo que quieran.

## Pregunta para empezar

Un pin del Arduino solo sabe dar 0 V o 5 V. ¿Cómo harían un LED a **medio** brillo? Anoten su idea.

## Armen primero

```piezas
l3-servo
```

```circuito
l3-servo
```

## Experimento: la perilla manda

```cpp
#include <Servo.h>

const int PIN_PERILLA = A0;
const int PIN_LED = 11;
const int PIN_SERVO = 7;
Servo cuello;

void setup() {
  pinMode(PIN_LED, OUTPUT);
  cuello.attach(PIN_SERVO);
  Serial.begin(115200);
}

void loop() {
  int perilla = analogRead(PIN_PERILLA);          // 0 a 1023
  int brillo = map(perilla, 0, 1023, 0, 255);
  int angulo = map(perilla, 0, 1023, 10, 170);
  analogWrite(PIN_LED, brillo);
  cuello.write(angulo);
  Serial.println(angulo);
  delay(20);
}
```

**Lean antes de subir:** con la perilla en la mitad, ¿qué brillo y qué ángulo creen que saldrán? `map` es una regla de tres: cambia un número de una escala a otra.

## La idea clave

**PWM** es encender y apagar muy rápido. Si el LED pasa la mitad del tiempo encendido, el ojo ve medio brillo. `analogWrite(pin, 0 a 255)` elige cuánto tiempo pasa encendido. Solo funciona en los pines con **~**: 3, 5, 6, 9, 10 y 11.

```pieza
led
```

Un **servo** no quiere brillo: quiere un **ángulo**. Cada 20 milisegundos recibe un pulso, y lo que dura le dice adónde ir. La librería `Servo` hace esa cuenta. En UNO, mientras la usan, `analogWrite` no funciona en los pines 9 y 10: por eso el LED va en el 11.

```pieza
servo
```

## Potencia: por qué el servo es exigente

**Potencia** es la energía que se gasta cada segundo: `P = V × I`, en vatios (W).

| Pieza | Voltaje | Corriente aproximada | Potencia |
|---|---|---|---|
| LED con 330 Ω | 5 V | 9 mA | 45 mW |
| Servo pequeño moviéndose | 5 V | cientos de mA | más de 1 W |

Un pin entrega como mucho unos 20 mA: nunca mueve un motor. El servo toma su fuerza del cable rojo; el pin solo le da la orden.

## Preguntas

**1.** `analogWrite(11, 64)`: ¿qué parte del tiempo está encendido?

```respuesta
Una cuarta parte: 64 de 255.
```

**2.** El Arduino se reinicia justo cuando el servo se mueve. ¿Qué sospechan?

```respuesta
El servo pide tanta corriente que el voltaje de la placa baja un instante. Prueben otro puerto USB, o una fuente de 5 V solo para el servo, con los GND unidos.
```

## Retos

- **Explorador:** hagan que el robot diga "no" moviendo el cuello tres veces.
- **Constructor:** el LED brilla más cuanto más lejos del centro está el servo.
- **Mentor:** muevan el servo de 10° a 170° despacio, sin `delay` largo, usando `millis()`.

````profundizar
### El pulso en números

Cerca de 1 ms va a un extremo, 1.5 ms al centro y 2 ms al otro. Cada modelo cambia un poco, y por eso usamos de 10° a 170°: así no empuja contra sus topes.

### ¿Cuánto se calienta una resistencia?

La de 330 Ω del LED tiene unos 3 V y 9 mA: `P = 3 × 0.009 = 27 mW`. Las comunes aguantan 250 mW, así que sobra.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 54 y 55 | Trabajo y potencia eléctrica | ¿Qué es un vatio? |

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 320 a 324 | Salidas analógicas (PWM) y brillo de un LED | ¿Qué significan 0 y 255 en `analogWrite`? |
| 277 a 279 | Los servomotores | ¿Para qué sirve cada uno de sus tres cables? |

## ¿Cómo sé que lo aprendí?

- [ ] Predije el brillo y el ángulo con la perilla a la mitad.
- [ ] Puedo explicar qué hace PWM con mis palabras.
- [ ] Sé por qué un motor no se alimenta desde un pin.
