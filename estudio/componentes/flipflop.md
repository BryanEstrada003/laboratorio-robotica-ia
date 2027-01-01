# Chip 74HC74

Dos memorias de un bit. Cada una mira su **dato** solo en el instante en que el **reloj** sube, y lo guarda hasta la próxima vez. Se llaman **flip-flops D**.

```ficha
flipflop
```

## Véanlo funcionar

```pieza
flipflop
```

## Cómo se conecta

Pata **14** a 5 V y **7** a GND, con 100 nF cerca. Las patas **1, 4, 10 y 13** (borrar y fijar) a 5 V si no se usan.

| | Dato | Reloj | Q | No Q |
|---|---|---|---|---|
| Primera mitad | 2 | 3 | 5 | 6 |
| Segunda mitad | 12 | 11 | 9 | 8 |

**El error más común:** dejar al aire las patas 1, 4, 10 o 13: el chip se borra solo.

## ¿Está buena?

Hagan la prueba de abajo con cada mitad.

## Pruébenlo

```circuito
p-flipflop
```

- **Si funciona:** el LED copia lo que hay en la pata 2, pero **solo al apretar** el botón.
- **Si no:** revisen las patas 1, 4, 7 y 14 y la muesca.

[Hoja de datos](https://www.ti.com/lit/gpn/sn74hc74) (en inglés). Se usa en el [taller 6](../t6-semaforo/leccion.md).
