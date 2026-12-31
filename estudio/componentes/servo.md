# Servomotor SG90

Es un motor que obedece: le dicen un ángulo, va hasta ahí y se queda. Por dentro tiene un potenciómetro que le avisa en qué posición está.

```ficha
servo
```

## Véanlo funcionar

```pieza
servo
```

## Cómo se conecta

Naranja al pin 7, rojo a 5 V, café a GND. Para uno solo suele alcanzar el Arduino. Con más de uno, o si se reinicia, usen otra fuente de 5 V **con los GND unidos**.

**El error más común:** girarlo con la mano, a la fuerza, mientras está conectado: se rompen los engranajes, que son de plástico.

## ¿Está buena?

Suban el ejemplo *Servo > Sweep* del Arduino IDE (cambien el pin a 7): debe ir y volver sin trabarse. Si tiembla, casi siempre es falta de corriente.
