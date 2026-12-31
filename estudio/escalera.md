# ¿Necesito un Arduino para esto?

No siempre. Hay problemas que se resuelven con un interruptor, y otros que piden una placa con WiFi. Todo depende de **qué tan complejo es el problema**.

> **La regla de la escalera:** suban un escalón solo cuando el problema pida algo que el escalón actual no puede hacer.

Usar de más también cuesta: más piezas, más cables, más cosas que pueden fallar y un programa que alguien tiene que cuidar.

## Elijan el escalón

Piensen en un proyecto y marquen lo que necesita. Antes de marcar, digan en qué escalón creen que va a quedar.

```simulador
escalera
```

## Los nueve escalones

| Escalón | Sirve cuando… | Se queda corto cuando… |
|---|---|---|
| **0. Sin electrónica** | Una botella con una mecha de tela ya riega la planta | Hay que medir o avisar |
| **1. Interruptor y LED** | Basta saber si algo está abierto o cerrado | Hay que hacer lo contrario, o mover algo más grande que un LED |
| **2. Sensor y [transistor](componentes/transistor.md)** | Basta con "más o menos oscuro" | Importa el punto exacto |
| **3. Comparador** ([LM358](componentes/lm358.md)) | Hay un límite que se ajusta con una perilla | Hay que juntar varias condiciones |
| **4. Compuertas** (74HC08 y otras) | Son pocas reglas fijas de sí o no | Las reglas cambian o hay que contar |
| **5. Temporizador** (555) | Hay un solo tiempo fijo | Hay horarios, pantalla o registro de datos |
| **6. [Arduino](componentes/arduino.md)** | Hay varias reglas, números, pantalla o servos | Hay que avisar lejos o repartir el trabajo |
| **7. Placas que conversan** | Dos placas se reparten las tareas | Hay que verlo desde el celular |
| **8. ESP32 e internet de las cosas** | Hay que ver o avisar por la red | |

No es una lista de "peor a mejor". Los chips de los escalones 3, 4 y 5 no tienen programa que se trabe y empiezan a trabajar apenas reciben corriente. Y los escalones de arriba usan los de abajo: un Arduino también necesita sensores, resistencias y transistores.

## Un mismo problema en varios escalones: la regadera

| Lo que se pide | Solución más simple | Escalón |
|---|---|---|
| "Que la planta no se seque el fin de semana" | Botella con mecha | 0 |
| "Que riegue cuando la tierra esté seca" | Sensor de humedad y comparador | 3 |
| "…pero solo si hay agua en el tanque" | Una compuerta AND | 4 |
| "…y nunca más de 10 segundos" | Un 555 | 5 |
| "…a las 6 de la mañana, y que guarde los datos" | Arduino, con reloj y memoria | 6 |
| "…y que me avise al celular" | ESP32 | 8 |

**Fíjense:** la regadera es la misma. Lo que cambia es lo que le pedimos.

## Dos familias

- **Sistema cableado:** lo que hace depende de cómo están conectadas las piezas. Para cambiar una regla, se cambian los cables.
- **Sistema programable:** lo que hace depende de un programa. Para cambiar una regla, se cambia el código.

Los escalones 1 a 5 son cableados. Del 6 en adelante, programables.

## Piensen

**1.** Una luz de escalera se enciende con un botón y se apaga sola al minuto. ¿Qué escalón es?

```respuesta
El **5**. Es un solo tiempo fijo: un 555 alcanza. Si además pidieran tiempos distintos de día y de noche, ya convendría un Arduino.
```

**2.** La alarma de ventana del proyecto 1 espera 10 segundos, avisa, suena y se desarma con el botón. ¿Se podría hacer sin Arduino?

```respuesta
Se podría, con varios chips que recuerden en qué estado está y midan cada tiempo. Pero son **cinco estados, tres tiempos** y una luz de colores: con Arduino son menos piezas, y cambiar 10 segundos por 20 es cambiar un número. Aquí el Arduino sí se justifica.
```

**3.** Alguien propone un ESP32 con WiFi para encender la luz de un clóset al abrir la puerta. ¿Qué le dirían?

```respuesta
Que baje al escalón **1**: un interruptor en la puerta. Funciona sin programa, sin red y casi no puede fallar.
```

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 454 y 455 | Sistemas cableados y sistemas programables | ¿Qué hay que modificar en cada uno para que haga algo distinto? |

## ¿Cómo sé que lo aprendí?

- [ ] Nombré un aparato de la casa y dije en qué escalón está.
- [ ] Puedo explicar por qué usar de más también cuesta.
