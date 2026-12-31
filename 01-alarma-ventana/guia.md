# 1. Alarma de ventana

**Meta:** si alguien abre la ventana con la alarma armada, suena.
**Nuevo:** C++, `INPUT_PULLUP` y estados. **Sin IA:** un sensor simple es más confiable para esto.

## La idea

Ya saben qué es un circuito cerrado. Peguen un pedazo de papel aluminio en el marco y otro en la hoja, de modo que **se toquen cuando la ventana está cerrada**.

- Cerrada: se tocan, el pin 2 está unido a GND y lee `LOW`.
- Abierta: se separan y el pin 2 lee `HIGH`.
- **Cable cortado: también lee `HIGH`.** Cortar el cable no apaga la alarma, la dispara.

Si consiguen un [sensor magnético (reed)](../estudio/componentes/reed.md), reemplaza al aluminio sin cambiar el código.

## Piezas

```piezas
01-alarma
```

## Armado paso a paso

Los números del dibujo son los pasos. Para entender las resistencias, miren la [lección 1](../estudio/01-ohm/leccion.md).

```circuito
01-alarma
```

## Conexiones (con el USB desconectado)

| Pieza | Va a | Y también a |
|---|---|---|
| Aluminio del marco | Pin 2 | |
| Aluminio de la hoja | GND | |
| [Botón](../estudio/componentes/boton.md), una pata | Pin 4 | |
| Botón, pata en diagonal | GND | |
| [Buzzer](../estudio/componentes/buzzer.md) (+) | Pin 6 | |
| Buzzer (−) | GND | |
| [RGB](../estudio/componentes/rgb.md), pata roja | Resistencia de 330 Ω | Pin 11 |
| RGB, pata verde | Resistencia de 330 Ω | Pin 10 |
| RGB, pata azul | Resistencia de 330 Ω | Pin 9 |
| RGB, pata más larga | GND | |

El botón no lleva la resistencia de 10k: `INPUT_PULLUP` activa una que ya está dentro del Arduino. Por eso ahora **presionado = `LOW`**, al revés que en el curso.

## Pasos

1. Prueben primero sobre la mesa, tocando y separando dos cables.
2. Abran `alarma_ventana/alarma_ventana.ino` en el Arduino IDE. Elijan la placa *Arduino UNO*, el puerto, y suban.
3. Abran el Monitor Serie a **115200** para ver los estados.
4. Háganlo en una caja de cartón con una ventanita y después en la ventana real, sin estorbar que se abra.

## Cómo piensa: una máquina de estados

```simulador
alarma
```

Cerrar la ventana durante el AVISO **no** detiene la alarma. ¿Por qué conviene así?

## De mBlock a C++

| Bloque | C++ |
|---|---|
| cuando Arduino Uno se inicia | `void setup() { ... }` |
| para siempre | `void loop() { ... }` |
| pon el pin digital 7 a alto | `digitalWrite(7, HIGH);` |
| lee pin digital 4 | `digitalRead(4)` |
| lee pin analógico 0 | `analogRead(A0)` |
| fija Sensor a 5 | `int sensor = 5;` |
| si ... entonces / si no | `if (...) { ... } else { ... }` |
| igual (=) | `==` (¡dos signos!) |
| toca nota | `tone(6, 523);` |
| espera 1 segundos | `delay(1000);` |

`delay` congela el programa: el Arduino no vería la ventana mientras espera. Por eso usamos `millis()`, que funciona como mirar un reloj.

## ¿Cómo sé que funciona?

- [ ] 10 aperturas con la alarma armada: 10 alarmas.
- [ ] 10 minutos cerrada: ninguna falsa alarma.
- [ ] Desconectar el cable de la ventana: se dispara.
- [ ] Con la ventana abierta, no deja armarla.

## Si algo falla

| Pasa esto | Revisen |
|---|---|
| Siempre dice "Cierra la ventana primero" | El aluminio no se toca; prueben uniendo los cables |
| El botón parece siempre presionado | Usan dos patas que ya están unidas por dentro: elijan dos en **diagonal** |
| Los colores salen cambiados | Intercambien los números de `PIN_ROJO`, `PIN_VERDE` y `PIN_AZUL` |
| Suena siempre el mismo tono | El buzzer es "activo"; funciona igual como alarma |

## Retos

- **Explorador:** diseña un soporte para que el aluminio haga contacto siempre. Prueba 20 veces.
- **Constructor:** agrega la [fotorresistencia (LDR)](../estudio/componentes/ldr.md) en A0 para que se arme sola cuando oscurezca.
- **Mentor:** cambia el botón por una clave secreta de [joystick](../estudio/componentes/joystick.md) (por ejemplo, izquierda-derecha-arriba).
- **Detectives:** en el *Manual de Introducción*, página 7, el paso 8 dice que la resistencia de 10k va al **positivo**, pero el dibujo la muestra en el **negativo**. ¿Cuál funciona? Pista: ¿qué leería el pin 4 sin presionar el botón?

````profundizar
### La misma alarma, sin Arduino

¿Se puede tener tiempo para salir y un último aviso **sin programa**? Sí. En *Make: Electronics*, Charles Platt arma una alarma parecida con tres chips temporizadores 555, uno para cada espera.

| Lo que hace | Aquí | Sin Arduino |
|---|---|---|
| Tiempo para salir | Estado SALIENDO | Primer 555 |
| Último aviso | Estado AVISO | Segundo 555 |
| Sirena | Estado SONANDO | Tercer 555 |
| Cambiar 10 segundos por 20 | Un número en el código | Cambiar una resistencia o un capacitor |
| Agregar una clave | Más código | Otro circuito |

El autor cuenta que su primer diseño parecía bueno en el papel y en la protoboard **falló**. Lo rediseñó. Eso también es electrónica.

**Conversen:** ¿cuál elegirían para vender mil alarmas iguales? ¿Y para seguir inventando?

Platt, C. (2021). *Make: Electronics* (3.ª ed.), p. 161-174. En inglés, para Mentor. Usa 9 V: es para leer y comparar, no para copiar.
````

> Es un proyecto para aprender. No reemplaza un seguro en la ventana ni una alarma comercial. Si suena de verdad, avisen a un adulto; no vayan a investigar.
