# Protoboard

Es un tablero con caminos de metal escondidos. Dos patas en agujeros unidos quedan conectadas, sin soldar.

```ficha
protoboard
```

## Véanlo funcionar

```pieza
protoboard
```

## Cómo se conecta

Lleven 5 V al riel **+** y GND al riel **−**. Cada pata de una pieza va en una columna **distinta**.

**El error más común:** poner las dos patas de una pieza en la misma columna: la corriente pasa de largo por el metal y la pieza no hace nada.

## ¿Está buena?

Con el multímetro en continuidad, toquen dos agujeros de la misma columna: debe pitar. Prueben también el riel de punta a punta, porque en algunas protoboards está cortado a la mitad.

## Pruébenlo

Armen el LED y muévanlo, con sus cables, a otras columnas y a la otra mitad de los rieles.

```circuito
p-protoboard
```

- **Si funciona:** enciende en todas partes.
- **Si no:** si no enciende en una mitad del riel, está cortado a la mitad: unan las dos partes con un cable.
