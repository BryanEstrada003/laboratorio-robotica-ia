# Transistor 2N2222

Una corriente chiquita en la **base** deja pasar una mucho más grande entre el **colector** y el **emisor**.

```ficha
transistor
```

## Véanlo funcionar

```pieza
transistor
```

## Cómo se conecta

La pieza que quieren mover va entre el **+** y el colector. El emisor, al **−**. La base recibe la orden, siempre a través de una resistencia (1 kΩ desde un pin del Arduino).

**El error más común:** confundir las patas. Hay dos "2222" con el orden **al revés**: lean lo que dice impreso y busquen su hoja de datos.

## ¿Está buena?

Muchos multímetros traen un zócalo **hFE** con E, B y C: un 2N2222 suele marcar entre 100 y 300. Si marca casi 0, prueben con las patas al revés.

Hojas de datos: [PN2222A](https://www.onsemi.com/pdf/datasheet/pn2222a-d.pdf) y [P2N2222A](https://www.onsemi.com/pdf/datasheet/p2n2222a-d.pdf) (en inglés). Se usa por primera vez en el [taller 2](../t2-luz-noche/leccion.md).

## Pruébenlo

El orden de las patas del dibujo es de ejemplo: **lean el modelo impreso** y miren arriba cuál es el emisor.

```circuito
p-transistor
```

- **Si funciona:** el LED enciende solo al apretar.
- **Si no:** si queda siempre encendido, colector y emisor están cambiados o el transistor está en corto.
