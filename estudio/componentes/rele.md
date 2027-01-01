# Relé SRD-05VDC

Un imán eléctrico mueve un interruptor de verdad. Así una señal pequeña enciende algo más grande.

```ficha
rele
```

## Cómo se conecta

**El nuestro viene suelto:** la caja azul, sin placa. Así necesita un transistor y un diodo: su bobina pide más de lo que da un pin.

**El error más común:** conectar la bobina directo a un pin. O usarlo con la corriente de la pared: **aquí no se hace**.

## Véanlo funcionar

```pieza
rele
```

## ¿Está buena?

Con el multímetro: entre las dos patas de la bobina marca unos 70 Ω. Sin corriente, COM pita con la pata **NC**. Denle 5 V a la bobina: suena "clic" y ahora pita con la **NO**.

**Suelto en la protoboard:** sus patas no calzan bien. Usen cables con punta hembra, o pidan a una persona adulta que suelde cables.

## Pruébenlo

```circuito
p-rele
```

- **Si funciona:** suena el clic y el LED enciende con él.
- **Si no:** si hay clic pero no luz, cambien el cable de **NO** a la otra pata del mismo lado.
