# Lección 9. El temporizador 555

Al terminar sabrán hacer parpadear un LED **sin programa**, y elegir cada cuánto.

## Pregunta para empezar

¿Cómo harían parpadear un LED sin Arduino? Anoten su idea.

## Armen

```piezas
l9-555
```

Los dos capacitores no son iguales: el de **10 µF** es un cilindro con franja; el de **100 nF**, una lentejita.

```circuito
l9-555
```

Donde un cable pasa por encima de otro dejando un corte, no se tocan.

## La idea clave

El [555](../componentes/ne555.md) mira el voltaje del capacitor:

1. El capacitor se **llena** por las dos resistencias. La salida está encendida.
2. Al llegar a dos tercios de 5 V, el chip lo **vacía** por la de 47 kΩ. La salida se apaga.
3. Al bajar a un tercio, vuelve a empezar.

`veces por segundo = 1.44 / ((R1 + 2 × R2) × C)`

```pieza
ne555
```

Antes de cambiar una pieza, **calculen** qué va a pasar.

| R2 | C | Calculado | Contado en 30 s |
|---|---|---|---|
| 47 kΩ | 10 µF | | |
| 10 kΩ | 10 µF | | |
| 47 kΩ | 100 µF | | |

## Preguntas

**1.** Con R2 de 47 kΩ y 10 µF, ¿cuántas veces por segundo?

```respuesta
`1.44 / (104 000 × 0.00001) ≈ 1.4`.
```

**2.** ¿Cuándo convendría un Arduino en lugar de un 555?

```respuesta
Cuando hay varios tiempos, horarios, números en pantalla o reglas que cambian. Para un solo ritmo fijo, el 555 alcanza.
```

## Retos

- **Explorador:** hagan un faro para una maqueta.
- **Constructor:** reemplacen R2 por el potenciómetro, dejando 4.7 kΩ en serie, para cambiar el ritmo con la perilla.
- **Mentor:** suban el ritmo hasta oírlo con el [buzzer](../componentes/buzzer.md) pasivo. ¿Qué R2 y C necesitan para 440 veces por segundo?

````profundizar
### Después del 555

Los **amplificadores operacionales**, como el LM358 del [taller 3](../t3-incendio/leccion.md), comparan y amplifican. Con resistencias y capacitores también forman **filtros**, que dejan pasar unos ritmos y frenan otros.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 317 a 321 | Circuitos integrados y el 555 | ¿Qué es un montaje astable? |

**Para Mentor, en inglés:** Platt, *Make: Electronics* (2021), experimento 15, desde la página 141. Usa 9 V: adapten a 5 V.

Hoja de datos: [NE555 de Texas Instruments](https://www.ti.com/lit/gpn/ne555).

## ¿Cómo sé que lo aprendí?

- [ ] Calculé el ritmo antes de encender y acerté de forma aproximada.
- [ ] Puedo explicar qué hace el capacitor en el parpadeo.
- [ ] Sé cuándo preferir un 555 a un Arduino.
