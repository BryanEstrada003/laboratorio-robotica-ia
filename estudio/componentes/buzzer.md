# Buzzer

Tiene una lámina que se mueve con la electricidad. Si se mueve muchas veces por segundo, el aire vibra y lo escuchamos.

```ficha
buzzer
```

## Véanlo funcionar

```pieza
buzzer
```

## Cómo se conecta

La pata **+** al pin 6 y la otra a GND. Una resistencia de 100 Ω en el camino cuida el pin; a cambio, suena un poco más bajo. En el programa: `tone(6, 440)`.

**El error más común:** creer que está dañado porque no suena con 5 V fijos. Si es **pasivo**, es normal.

## ¿Está buena?

Con 100 Ω en serie, conéctenlo a 5 V **solo un instante**. Si pita, es activo. Si hace "clic", es pasivo: desconéctenlo y pruébenlo con `tone()`.
