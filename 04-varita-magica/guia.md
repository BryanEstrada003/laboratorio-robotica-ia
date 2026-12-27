# 4. Varita mágica (TinyML)

**Meta:** hacer gestos con el joystick y que el Arduino, **sin computadora**, reconozca el hechizo.
**Nuevo:** una IA que cabe en 2 KB de memoria.

## Conexiones

Las del robot del proyecto 2, más:

| Joystick | Va a |
|---|---|
| GND | GND |
| +5V | 5 V |
| VRx | A0 |
| VRy | A1 |
| SW (botón) | Pin 2 |

Para que parezca varita, peguen un sorbete largo a la palanca.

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

## Retos

- **Explorador:** inventa los hechizos y cambia sus luces y sonidos.
- **Constructor:** agrega un gesto nuevo. Hay que tocar `GESTOS` en `capturar.py` y `lanzarHechizo` en `varita.ino`.
- **Mentor:** compara el árbol con una red neuronal pequeña: ¿cuánta memoria usaría y cuánto mejora? Si el kit trae un MPU6050, hagan una varita de verdad.
