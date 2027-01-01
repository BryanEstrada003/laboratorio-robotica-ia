# Taller 4. Sin falsas alarmas: compuertas

**Escalón 4** de [la escalera](../escalera.md).

## El problema

La alarma de incendio del [taller 3](../t3-incendio/leccion.md) suena cada vez que hace calor, aunque estén cocinando y en casa. Quieren que avise solo si hace calor **y** está armada. Y un botón para probarla sin calentar nada.

## ¿Necesito un Arduino para esto?

```respuesta
**No.** Son dos reglas fijas de sí o no: "calor **Y** armada", "**O** botón de prueba". Para eso existen las [compuertas](../componentes/compuertas.md).
```

## La idea nueva: juntar condiciones

`LED = (calor Y armada) O prueba`

En este taller el **calor** lo simula un botón: primero se comprueba la lógica, sola.

| calor | armada | prueba | LED |
|---|---|---|---|
| 0 | 0 | 0 | |
| 0 | 1 | 0 | |
| 1 | 0 | 0 | |
| 1 | 1 | 0 | |
| 0 | 0 | 1 | |

Llenen la columna **LED con lo que creen** antes de armar.

## Piezas

```piezas
t4-compuertas
```

## Armado

Cada botón lleva una resistencia de 10 kΩ a GND (**pull-down**): suelto, la entrada lee 0; apretado, 1. Sin ella quedaría al aire.

Los chips tienen 14 patas y se parecen entre sí: **lean el número impreso** antes de ponerlos.

```circuito
t4-compuertas
```

Donde dos cables se cruzan en el dibujo no se tocan: están unidos solo donde hay un punto.

## Prueben y anoten

1. Recorran las cinco filas de la tabla y comparen con su predicción.
2. Quiten la resistencia de **calor** (con la fuente apagada), enciendan y acerquen la mano a la entrada. ¿Qué hace el LED? Vuelvan a ponerla.

## ¿Y si además…?

| Ahora quieren… | ¿Alcanza? |
|---|---|
| Que avise solo si la ventana está cerrada | Sí: otra compuerta Y, y quedan tres libres en el chip |
| Que siga sonando aunque el calor baje | Hace falta **memoria**: dos compuertas que se realimentan |
| Que espere 10 segundos antes de sonar | No: hace falta un temporizador 555 (taller 5) |
| Cambiar las reglas cada semana | No: conviene un Arduino |

## Retos

- **Explorador:** pongan papel aluminio como botón **armada** en la puerta de la maqueta.
- **Constructor:** agreguen memoria: una vez que sonó, que siga hasta soltar **armada**.
- **Mentor:** conecten el sensor real del taller 3 en lugar del botón **calor**. La salida del LM358 da unos 3.5 V, muy justo para un 74HC: ¿cómo la convertirían en un 0 o un 5 V claro?
- **Detectives:** el LED enciende solo con **armada**, sin calor. ¿Qué entrada revisan?

```respuesta
**Constructor:** memoria `M = (nueva O M) Y armada`. La salida de la primera Y va a una O; la salida de esa O pasa por otra Y junto con armada, y esa salida vuelve a la otra entrada de la O.

**Mentor:** con un transistor: de la pata 1 del LM358, 10 kΩ a la base; emisor a GND; colector a 5 V con 10 kΩ. El colector da 5 V o casi 0, pero **invertido**: 0 cuando hay calor. Falta invertirlo otra vez con una compuerta NO (74HC04). Armen y midan antes de unirlo.

**Detectives:** la entrada **calor**, pata 1 del 74HC08: está al aire o unida a 5 V.
```

````profundizar
### ¿Por qué el capacitor junto a cada chip?

Cuando una compuerta cambia, pide corriente de golpe. El de 100 nF la entrega desde al lado y evita que ese tirón altere a los vecinos.

### ¿Por qué 1 kΩ y no 330 Ω?

Una salida 74HC está pensada para pocos miliamperios. Con 1 kΩ, `(5 − 2) / 1000 = 3 mA`: el LED se ve y el chip trabaja tranquilo.

### ¿Cuánto es un "1" para el chip?

A 4.5 V, la hoja de datos pide al menos 3.15 V para asegurar un 1 y como mucho 1.35 V para un 0. Entre ambos no promete nada.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 471 a 476 | Puertas lógicas y sus circuitos integrados | ¿Qué número tiene el chip de la función OR y el de la AND? |

**Para Mentor, en inglés:** Platt, *Make: Electronics* (2021), experimento 19, p. 186 a 195.

**Otras fuentes:** hojas de datos de Texas Instruments del [SN74HC08](https://www.ti.com/lit/gpn/sn74hc08) y del [SN74HC32](https://www.ti.com/lit/gpn/sn74hc32).

## ¿Cómo sé que lo aprendí?

- [ ] Llené la tabla antes de armar y la comprobé fila por fila.
- [ ] Sé por qué ninguna entrada puede quedar al aire.
- [ ] Puedo inventar una regla nueva y decir qué compuertas usaría.
