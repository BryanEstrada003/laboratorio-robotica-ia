# Motor DC

Un imán y una bobina que se empujan todo el tiempo. Es el de los carritos y ventiladores.

```ficha
motor
```

## Cómo se conecta

Con un transistor gira en un sentido. Para que vaya y vuelva se usa el chip L293D, con otra fuente y los GND unidos.

**El error más común:** conectarlo directo a un pin: el pin puede dañarse.

## Pruébenlo

```circuito
p-motor
```

- **Si funciona:** gira, y al cruzar los cables gira al revés.
- **Si no:** denle un empujoncito al eje. Si no, revisen la fuente.
