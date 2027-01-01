# Sensor de inclinación SW-520D

Una bolita de metal une dos patas cuando está derecho. Al volcarlo, rueda y las suelta.

```ficha
inclinacion
```

## Cómo se conecta

Igual que un [botón](boton.md): una pata a un pin digital con `INPUT_PULLUP` y la otra a GND.

**El error más común:** leerlo mientras se mueve: la bolita rebota y da muchos sí y no seguidos.

## Pruébenlo

```circuito
p-inclinacion
```

- **Si funciona:** el LED se apaga al volcarlo.
- **Si no:** den un golpecito suave: la bolita puede estar trabada.
