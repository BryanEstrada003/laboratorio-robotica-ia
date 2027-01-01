# Diodo

Es una calle de un solo sentido para la corriente. El LED es un diodo que además da luz.

```ficha
diodo
```

## Véanlo funcionar

```pieza
diodo
```

## Cómo se conecta

El lado **sin franja** va hacia el +, y el de la **franja** hacia el −. Para proteger una bobina va al revés a propósito: la franja hacia el +.

**El error más común:** ponerlo al revés en la bobina del relé. Queda como un cable: corto circuito.

## ¿Está buena?

Con el multímetro en el modo diodo, marca cerca de 0.6 V en un sentido y nada en el otro. Si pita en los dos, está dañado.

## Pruébenlo

```circuito
p-diodo
```

- **Si funciona:** el LED enciende en un sentido y no en el otro.
- **Si no:** si enciende en los dos, el diodo está en corto; si no enciende en ninguno, prueben antes el LED solo.
