# Taller 2. Luz de noche

**Escalón 2** de [la escalera](../escalera.md).

## El problema

Quieren una lucecita que se encienda sola cuando oscurece y se apague sola de día.

## ¿Necesito un Arduino para esto?

Hagan su apuesta antes de mirar.

```respuesta
**No.** Hay que medir una sola cosa (la luz) y basta con "más o menos oscuro". Un sensor y un transistor alcanzan. Los faroles con sensor de luz hacen algo parecido.
```

## La idea nueva: el transistor es un botón que aprieta la electricidad

Un [transistor](../componentes/transistor.md) tiene tres patas:

| Pata | Qué hace |
|---|---|
| **Base (B)** | El "botón". Una corriente muy pequeña lo aprieta |
| **Colector (C)** | Por aquí entra la corriente grande |
| **Emisor (E)** | Por aquí sale |

**Poca corriente en la base controla mucha más corriente entre colector y emisor.** El sensor no tiene fuerza para encender bien el LED, pero sí para apretar ese botón.

El sensor es una **[LDR](../componentes/ldr.md)**: una resistencia que cambia con la luz. Con mucha luz tiene poca resistencia; a oscuras, mucha.

- **De día:** la LDR deja pasar fácil la corriente hacia el riel −. Casi nada llega a la base y el LED queda apagado.
- **De noche:** la LDR se cierra. La corriente se va por la base y el LED enciende.

## Piezas

```piezas
t2-luz-noche
```

> **Cuidado con las patas del transistor.** No todos los "2222" las tienen en el mismo orden. Con la cara plana hacia ustedes y las patas abajo, de izquierda a derecha: el **PN2222A** es **E, B, C** y el **P2N2222A** es **C, B, E**. Lean lo que dice impreso y busquen su hoja de datos.

## Armado

Usen la fuente en **5V**, como en el taller 1.

```circuito
t2-luz-noche
```

## Prueben y anoten

1. Tapen la LDR con el dedo y destápenla.
2. Giren el [potenciómetro](../componentes/potenciometro.md) hasta que el LED quede apagado con la luz del cuarto.
3. Acerquen la mano **muy despacio** y miren bien el LED.

| Situación | ¿Qué creen que pasará? | ¿Qué pasó? |
|---|---|---|
| LDR con linterna encima | | |
| Luz normal del cuarto | | |
| Mano a medio camino | | |
| LDR tapada | | |

**Si nunca se apaga:** en cuartos con poca luz, cambien la de 22 kΩ por una de 47 kΩ.

¿Vieron que a medio camino el LED queda **a medias**? El transistor no decide "sí" o "no" de golpe: pasa por todo lo que hay en el medio.

## ¿Y si además…?

| Ahora quieren… | ¿Alcanza este circuito? |
|---|---|
| Que encienda de golpe, en un punto exacto | No: hay que **comparar** con un límite ([taller 3](../t3-incendio/leccion.md)) |
| Que encienda solo si está oscuro **y** hay alguien | No: hay que juntar dos condiciones, con compuertas |
| Que la luz cambie de color según la hora | No: ya conviene un Arduino |

## Retos

- **Explorador:** hagan una pantalla de papel para el LED y busquen dónde ponerlo en el cuarto.
- **Constructor:** cambien de lugar la LDR con la resistencia de 22 kΩ y el potenciómetro. Predigan primero: ¿cuándo encenderá ahora?
- **Mentor:** midan el voltaje entre base y emisor con el LED apagado, a medias y encendido. ¿Alguna vez pasa mucho de 0.7 V?
- **Detectives:** de noche, la luz se enciende, se debilita y vuelve a encenderse sola. Nadie toca nada. ¿Qué está viendo la LDR?

```respuesta
**Constructor:** al revés, encenderá con **luz** y se apagará a oscuras. No quiten la de 22 kΩ: es la que limita la corriente de la base.

**Mentor:** no. Entre base y emisor hay una unión parecida a un diodo, que se queda cerca de 0.7 V.

**Detectives:** está viendo **su propio LED**. Al encender, la ilumina y se apaga; al apagarse, vuelve la oscuridad. Se arregla separándolos o poniendo un cartón entre los dos.
```

````profundizar
### ¿Cuánta luz hace falta?

El LED empieza a encender cuando la base llega a unos 0.6 V. La LDR y la resistencia de arriba (`Ra` = 22 kΩ más lo que ponga el potenciómetro) forman un divisor:

`5 × LDR / (Ra + LDR) = 0.6`, así que `LDR = Ra × 0.6 / 4.4`

| Ra | El LED se apaga si la LDR baja de |
|---|---|
| 22 kΩ | 3 kΩ |
| 32 kΩ (potenciómetro al máximo) | 4.4 kΩ |
| 47 kΩ | 6.4 kΩ |

### ¿El transistor abre del todo?

Con la LDR a oscuras (unos 20 kΩ) y `Ra` = 22 kΩ, vista desde la base:

1. `Vth = 5 × 20 / 42 = 2.4 V` y `Rth = 20 ∥ 22 = 10.5 kΩ`.
2. `Ib = (2.4 − 0.65) / 10.5 kΩ ≈ 0.17 mA`.
3. Con ganancia 100 podría pasar hasta 17 mA, pero el LED con 330 Ω solo pide unos 8.5 mA.

Como puede dar más de lo que se le pide, el transistor queda **saturado**: funciona como un interruptor cerrado. La ganancia cambia de un transistor a otro, por eso se deja un margen.

La lección 7 del plan lo explicará a fondo, con el relé.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 204 y 205 | Células fotoconductoras (LDR) | ¿Entre qué valores cambió la LDR que midió el autor? |
| 249 y 250 | El transistor saturado y el encendido de un LED | En el circuito del libro, ¿el LED enciende con el interruptor abierto o cerrado? ¿Por qué? |

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 40 a 42 | Transistores: corte, activo y saturación | Cuando el LED queda a medias, ¿en cuál de los tres modos está? |

**Para Mentor, en inglés:** Platt, *Make: Electronics* (2021), experimento 10, desde la página 87. Usa 9 V y otro transistor: lean la idea, no copien el circuito.

**Otras fuentes:** [luz de noche en Build Electronic Circuits](https://www.build-electronic-circuits.com/night-light-circuit/) (en inglés), con la misma idea y otros valores. Hojas de datos de onsemi: [PN2222A](https://www.onsemi.com/pdf/datasheet/pn2222a-d.pdf) y [P2N2222A](https://www.onsemi.com/pdf/datasheet/p2n2222a-d.pdf).

## ¿Cómo sé que lo aprendí?

- [ ] Encontré C, B y E de mi transistor en su hoja de datos.
- [ ] Puedo explicar qué hace la LDR de día y de noche.
- [ ] Ajusté el potenciómetro para que encienda cuando yo quiero.
