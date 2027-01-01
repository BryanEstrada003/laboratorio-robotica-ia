# Potenciómetro

Es una resistencia larga con un contacto que se mueve. Al girar la perilla, el centro queda más cerca de un extremo o del otro, y su voltaje cambia.

```ficha
potenciometro
```

## Véanlo funcionar

```pieza
potenciometro
```

## Cómo se conecta

Un extremo a 5 V, el otro a GND y el **centro** a donde quieran llevar el voltaje, por ejemplo al pin A0.

**El error más común:** conectar 5 V o GND en el centro. Al girar hasta un extremo se puede hacer un corto y quemar el potenciómetro.

## ¿Está buena?

Midan en Ω entre el centro y un extremo, sin nada conectado. Al girar, el número debe cambiar suave de 0 a 10 kΩ, sin saltos.

## Pruébenlo

```circuito
p-potenciometro
```

- **Si funciona:** el brillo cambia suave, sin saltos.
- **Si no:** si no cambia, revisen que el cable amarillo salga de la pata **del centro**.
