# 4. Varita mágica (TinyML)

**Meta:** hacer gestos con el joystick y que el Arduino, **sin computadora**, reconozca el hechizo.
**Nuevo:** una IA que cabe en 2 KB de memoria.

## ¿Necesito IA para esto?

Hagan su apuesta antes de mirar.

```respuesta
**Casi no.** Son solo cuatro gestos, y se puede escribir una regla: "si cruza muchas veces de lado a lado, es zigzag". Lo difícil es elegir los números: ¿cuántas veces es "muchas"?

Eso es lo que hace la IA aquí: ustedes proponen las preguntas y ella busca los números en sus ejemplos. Más abajo van a competir contra ella.
```

## Conexiones

Las del robot del proyecto 2, más:

| [Joystick](../estudio/componentes/joystick.md) | Va a |
|---|---|
| GND | GND |
| +5V | 5 V |
| VRx | A0 |
| VRy | A1 |
| SW (botón) | Pin 2 |

Para que parezca varita, peguen un sorbete largo a la palanca.

## Armado paso a paso

```piezas
04-varita
```

```circuito
04-varita
```

## Paso 1: grabar gestos

Suban `captura/captura.ino`, cierren el Monitor Serie y ejecuten:

```bash
uv run python 04-varita-magica/capturar.py --persona ana --gesto circulo --cantidad 20
```

Repitan con `zigzag`, `golpe` y `quieto`, y con cada persona. Presionen la palanca y hagan el gesto **durante 1 segundo**, mientras la luz está verde.

- **circulo:** una vuelta por los bordes.
- **zigzag:** izquierda-derecha muy rápido, varias veces.
- **golpe:** un solo movimiento hacia abajo, y soltar.
- **quieto:** no mover nada. Sirve para que la IA sepa decir "aquí no hubo gesto".

**Miren sus datos antes de entrenar.** Abran `04-varita-magica/gestos.csv` como hoja de cálculo. Cada fila es un gesto. ¿Los `quieto` tienen números casi iguales todo el tiempo? ¿Hay algún `circulo` que no se mueve? Borren esa fila.

## Paso 2: entrenar

```bash
uv run python 04-varita-magica/entrenar.py
uv run python 04-varita-magica/entrenar.py --probar-con ana
```

Esto escribe `varita/modelo.h`. **Ábranlo:** es un montón de `if / else`, como los que hacían en mBlock. La diferencia es que **los números los eligió la IA** mirando sus datos.

La IA no ve los 80 números del gesto, sino un resumen de 6 (los **rasgos**):

| Rasgo | Pregunta que responde |
|---|---|
| `rango_x`, `rango_y` | ¿Qué tan lejos llegó la palanca? |
| `cruces_x`, `cruces_y` | ¿Cuántas veces cruzó de un lado al otro? |
| `recorrido_x`, `recorrido_y` | ¿Cuánto camino hizo en total? |

## Paso 3: magia

1. Suban `varita/varita.ino`.
2. En el Monitor Serie (115200) verán el gesto y cuántos microsegundos tardó la IA.
3. Conecten el Arduino a un cargador USB o una batería portátil: **funciona sin la PC**.

## Antes de entrenar: ganarle a la máquina

Dibujen en papel su propio árbol: "si cruza más de __ veces, es zigzag...". Compárenlo con el de la IA. ¿Se parecen?

## ¿Cómo sé que funciona?

- [ ] 10 intentos de cada gesto, anotados en la bitácora.
- [ ] Probado por alguien que **no** grabó datos.

## Si algo falla

| Pasa esto | Revisen |
|---|---|
| No graba nada | SW va al pin 2; el Monitor Serie debe estar cerrado |
| Todo sale "quieto" | VRx en A0, VRy en A1, joystick a 5 V |
| Funciona con uno y no con otro | Graben más ejemplos de esa persona |
| Funciona raro desde el inicio | `modelo.h` todavía es el de demostración: entrenen el suyo |

## Lean en el libro

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 76 y 77 | Las memorias del microcontrolador | ¿En cuál queda guardado `modelo.h` al subir el programa? ¿Cuál es la de 2 KB? |
| 336 a 338 | Joysticks como entradas analógicas | ¿Entre qué números se mueve cada eje? |

**Para Mentor, en inglés:** Warden, P. y Situnayake, D. (2020). *TinyML*. O'Reilly. Usa otra placa: lean las ideas, no copien el código.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 279 a 283 | Una varita mágica con acelerómetro | ¿Qué mide su varita que nuestro joystick no puede? |
| 397 | Preparar rasgos (*Feature Generation*) | ¿Para qué transformar los datos antes de dárselos a la IA? Comparen con nuestros 6 rasgos. |


## Retos

- **Explorador:** inventa los hechizos y cambia sus luces y sonidos.
- **Constructor:** agrega un gesto nuevo. Hay que tocar `GESTOS` en `capturar.py` y `lanzarHechizo` en `varita.ino`.
- **Mentor:** compara el árbol con una red neuronal pequeña: ¿cuánta memoria usaría y cuánto mejora? Para una varita de verdad hace falta un [acelerómetro MPU6050](../estudio/componentes/acelerometro.md), que no viene en nuestro kit. *TinyML* (en inglés) desarrolla una desde la página 279, con otra placa: sirve por las ideas, no para copiar el código.
