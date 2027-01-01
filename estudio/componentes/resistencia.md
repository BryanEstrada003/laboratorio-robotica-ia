# Resistencia

Es la parte angosta de la manguera: deja pasar menos corriente. Protege a las piezas delicadas, como el LED.

```ficha
resistencia
```

## Véanlo funcionar

```pieza
resistencia
```

## Cómo se conecta

Va **en el camino** de la pieza que protege, antes o después: da igual, porque la corriente es la misma en todo el camino.

**El error más común:** leer mal los colores. Busquen la banda dorada y pónganla a la **derecha**; se lee desde la izquierda: dos cifras y cuántos ceros. Si tiene cinco bandas, son tres cifras y los ceros.

## ¿Está buena?

Con el multímetro en Ω y la resistencia **suelta**, debe marcar casi su valor. La banda dorada avisa que puede variar un 5 %: una de 330 Ω está bien entre 314 y 346 Ω.

## Pruébenlo

Pongan en ese lugar la resistencia que quieran probar, **desde 220 Ω**.

```circuito
p-resistencia
```

- **Si funciona:** el LED enciende: más débil cuantos más ohmios.
- **Si no:** si no enciende ni débil, la resistencia está cortada o es muy grande para verlo.
