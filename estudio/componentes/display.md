# Display de 7 segmentos

Siete rayitas que se encienden por separado. Con ellas se dibuja cualquier número.

```ficha
display
```

## Cómo se conecta

Cada segmento lleva su resistencia de 330 Ω a un pin. Los comunes van a GND.

**El error más común:** poner una sola resistencia en el común: cada número brilla distinto.

## Pruébenlo

```circuito
p-display
```

- **Si funciona:** cada pata enciende una rayita (y la 5, el punto).
- **Si no:** lean el modelo impreso: el de cuatro cifras (5461AS) tiene otras patas.
