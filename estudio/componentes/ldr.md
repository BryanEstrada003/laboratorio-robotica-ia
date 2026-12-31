# LDR (sensor de luz)

Es un ojo muy simple. Cuando recibe luz deja pasar más corriente; a oscuras, casi nada.

```ficha
ldr
```

## Véanlo funcionar

```pieza
ldr
```

## Cómo se conecta

El Arduino mide voltaje, no resistencia. Por eso va con otra resistencia, en un **divisor**: LDR de 5 V al pin A0, y 10 kΩ de A0 a GND. Con más luz, el número sube.

**El error más común:** conectarla sola al pin A0, sin la otra resistencia: la lectura no significa nada.

## ¿Está buena?

Con el multímetro en Ω, tápenla y destápenla. Debe cambiar muchísimo.

> **Cuiden el ambiente:** contiene sulfuro de cadmio, que es tóxico. No la rompan ni la tiren a la basura común: llévenla a un punto de reciclaje de electrónicos.
