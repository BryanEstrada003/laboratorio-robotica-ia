# Fuente MB102

Toma la energía del USB o de un adaptador y la entrega ordenada en los rieles de la protoboard. Así un circuito funciona sin Arduino.

```ficha
fuente
```

## Véanlo funcionar

```pieza
fuente
```

## Cómo se conecta

Se encaja en una punta de la protoboard, con los + y − sobre los rieles que correspondan. Revisen el **puente** de cada lado: 5V o 3.3V.

**El error más común:** dejar el puente en 3.3V, o encajarla al revés y que el + quede en el riel azul.

## ¿Está buena?

Sin nada más conectado, midan con el multímetro entre los rieles: cerca de 5 V.

> Si un circuito se calienta o huele raro, apáguenla primero y piensen después.

## Pruébenlo

```circuito
p-fuente
```

- **Si funciona:** el LED enciende y el puente está en 5V.
- **Si no:** revisen la entrada de energía, el botón de encendido y que el + caiga en el riel rojo.
