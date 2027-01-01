# Compuertas 74HC08 y 74HC32

Cada una mira dos entradas y responde con una salida: sí (5 V) o no (0 V). No tienen programa.

```ficha
compuertas
```

## Véanlo funcionar

```pieza
compuertas
```

## Cómo se conecta

Pata **14** a 5 V y pata **7** a GND, con un capacitor de 100 nF cerca. Las cuatro compuertas del chip: entradas **1 y 2** → salida **3**; **4 y 5** → **6**; **9 y 10** → **8**; **12 y 13** → **11**.

**El error más común:** dejar una entrada sin conectar. Capta ruido y la salida cambia sola.

## ¿Está buena?

Prueben una compuerta: pongan sus dos entradas en GND o en 5 V, en las cuatro combinaciones, y comparen la salida con la tabla de verdad.

## Pruébenlo

```circuito
p-compuertas
```

- **Si funciona:** el LED enciende **solo** con las dos entradas en el riel +.
- **Si no:** revisen las patas 14 y 7 y la muesca.
