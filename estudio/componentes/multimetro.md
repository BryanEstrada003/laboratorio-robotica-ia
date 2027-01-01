# Multímetro

Es el detective del laboratorio: dice cuánto voltaje, corriente o resistencia hay, y si dos puntos están unidos.

```ficha
multimetro
```

## Véanlo funcionar

```pieza
multimetro
```

## Cómo se conecta

Punta negra en **COM** y roja en **VΩmA**. Primero se gira la perilla y después se toca el circuito.

**El error más común:** medir voltaje con la perilla en corriente (A o mA). En ese modo es casi un cable: hace un **corto** y puede quemar su fusible.

## ¿Está buena?

Pónganlo en continuidad y junten las dos puntas: debe pitar. Después midan una pila AA nueva: cerca de 1.5 V.

En casa se usa solo con pilas, USB y la fuente de 5 V. **Nunca en los tomacorrientes.**

## Pruébenlo

```circuito
p-multimetro
```

- **Si funciona:** marca cerca de 5.0 V.
- **Si no:** si marca negativo, las puntas están al revés; si no marca nada, cambien la pila del multímetro.
