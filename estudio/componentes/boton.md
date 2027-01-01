# Botón

Es un puente que se levanta solo: mientras lo aprietan, la corriente pasa; al soltarlo, se corta.

```ficha
boton
```

## Véanlo funcionar

```pieza
boton
```

## Cómo se conecta

Con Arduino: una pata a un pin digital y la de la **diagonal** a GND. En el programa, `pinMode(4, INPUT_PULLUP)`. Así, apretado se lee `LOW`.

**El error más común:** usar dos patas que ya están unidas por dentro: el Arduino cree que está siempre apretado. En **diagonal** nunca pasa.

## ¿Está buena?

Con el multímetro en continuidad, busquen dos patas que piten **solo** al apretar. Las que pitan siempre son el mismo par.

## Pruébenlo

```circuito
p-boton
```

- **Si funciona:** el LED enciende solo mientras aprietan.
- **Si no:** si nunca enciende, giren el botón un cuarto de vuelta.
