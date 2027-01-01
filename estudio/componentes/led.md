# LED

Es una puerta de un solo sentido que brilla cuando la corriente pasa por ella.

```ficha
led
```

## Véanlo funcionar

```pieza
led
```

## Cómo se conecta

La pata larga hacia 5 V o el pin, la corta hacia GND, y **siempre** una resistencia en el camino. La cuenta: `R = (5 − 2) / corriente`. Con 330 Ω pasan unos 9 mA.

**El error más común:** conectarlo sin resistencia. Nada frena la corriente: se quema, o daña el pin del Arduino.

## ¿Está buena?

Prueben con 330 Ω y la fuente de 5 V. Si no enciende, denlo vuelta antes de pensar que está quemado.

## Pruébenlo

```circuito
p-led
```

- **Si funciona:** enciende.
- **Si no:** denlo vuelta y revisen que las patas estén en columnas distintas. Si tampoco así, está quemado.
