# Arduino UNO

Lee sus entradas, sigue las instrucciones del programa y cambia sus salidas, miles de veces por segundo.

```ficha
arduino
```

## Véanlo funcionar

```pieza
arduino
```

## Cómo se conecta

Primero armen el circuito con el **USB desconectado**. Todos los GND van unidos. Recién al final, conecten el USB.

**El error más común:** pedirle fuerza a un pin. Alcanza para un LED con su resistencia; un motor o un relé suelto necesitan un transistor.

## ¿Está buena?

Carguen *Archivo > Ejemplos > 01.Basics > Blink*: la luz "L" de la placa debe parpadear.

**¿Hace falta uno?** No siempre. Miren [la escalera](../escalera.md).

## Pruébenlo

```circuito
p-arduino
```

- **Si funciona:** la luz **L** parpadea una vez por segundo.
- **Si no:** revisen el puerto y la placa elegidos en el Arduino IDE, y prueben otro cable USB.
