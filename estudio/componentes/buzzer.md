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

**¿Activo o pasivo?** Un activo trae adentro un circuito que lo hace vibrar solo. Un pasivo necesita que el Arduino lo haga vibrar. La prueba de abajo lo dice.

## Pruébenlo

```circuito
p-buzzer
```

| Escuchan | Es | Qué significa |
|---|---|---|
| Un pitido mientras tocan | **Activo** | Suena con `digitalWrite(6, HIGH)` |
| Solo un "clic" | **Pasivo** | Necesita `tone(6, 440)`, y puede tocar melodías |
| Nada | Puede estar al revés o dañado | Cambien las patas y repitan |

- **Si funciona:** pita o hace clic.
- **Si no:** revisen la pata **+** y el riel −.

No lo dejen conectado: un pasivo con 5 V fijos puede calentarse.
