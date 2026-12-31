# Joystick

Son dos [potenciómetros](potenciometro.md) cruzados, uno para cada dirección, y un [botón](boton.md) debajo de la palanca.

```ficha
joystick
```

## Cómo se conecta

Los dos ejes van a entradas analógicas. El botón, a un pin digital con `INPUT_PULLUP`.

**El error más común:** creer que en reposo da exactamente 512. Cada uno tiene su propio centro: mídanlo.
