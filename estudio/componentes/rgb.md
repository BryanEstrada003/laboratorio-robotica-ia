# LED RGB

Son tres LED en una sola cápsula. Mezclando cuánto brilla cada uno salen los demás colores, como en una pantalla.

```ficha
rgb
```

## Véanlo funcionar

```pieza
rgb
```

## Cómo se conecta

La pata **más larga** a GND y las otras tres, cada una con **su** resistencia de 330 Ω, a los pines 11, 10 y 9.

**El error más común:** una sola resistencia en la pata larga para los tres colores: al mezclar, el brillo de uno cambia el de los otros.

## ¿Está buena?

Con 330 Ω, toquen con 5 V cada pata corta, teniendo la larga en GND: debe encender un color por vez. Si no enciende ninguno, puede ser de **ánodo común**: la larga va a 5 V.

## Pruébenlo

```circuito
p-rgb
```

- **Si funciona:** cada pata enciende un color.
- **Si no:** si no enciende ninguno, puede ser de **ánodo común**: pongan la pata larga en el riel + y toquen las cortas desde el riel −, con la resistencia.
