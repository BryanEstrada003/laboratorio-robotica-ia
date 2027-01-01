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

**¿Activo o pasivo?** Un activo trae adentro un circuito que lo hace vibrar solo. Un pasivo necesita que el Arduino lo haga vibrar.

1. Conecten la pata **−** del buzzer a `GND` del Arduino.
2. En la pata **+** pongan una resistencia de 100 Ω.
3. Con el Arduino encendido, toquen el pin `5V` con la otra punta de la resistencia, **solo un segundo**.

| Escuchan | Es | Qué significa |
|---|---|---|
| Un pitido mientras tocan | **Activo** | Suena con `digitalWrite(6, HIGH)` |
| Solo un "clic" | **Pasivo** | Necesita `tone(6, 440)`, y puede tocar melodías |

No lo dejen conectado: un pasivo con 5 V fijos puede calentarse.
