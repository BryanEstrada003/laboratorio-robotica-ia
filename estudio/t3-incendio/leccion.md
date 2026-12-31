# Taller 3. Alarma de incendio en una maqueta

**Escalón 3** de [la escalera](../escalera.md).

## El problema

Tienen una casita de cartón. Si adentro hace **demasiado** calor, debe encenderse una luz roja. "Demasiado" lo deciden ustedes con una perilla.

> **Sin fuego.** Prueben con el calor de los dedos o con aire tibio de un secador, a un palmo de distancia y con una persona adulta. Esto es una maqueta para aprender: **no reemplaza a un detector de humo**.

## ¿Necesito un Arduino para esto?

Piensen en el taller 2: la luz de noche encendía poco a poco. ¿Sirve eso para una alarma?

```respuesta
**No hace falta un Arduino**, pero tampoco alcanza con el transistor solo. Una alarma a medias no ayuda: tiene que decidir en un punto claro. Para eso existe el **comparador**.
```

## La idea nueva: comparar con un límite

Un comparador mira dos voltajes y responde una sola cosa: ¿cuál es mayor?

| Entrada del [LM358](../componentes/lm358.md) | Qué recibe |
|---|---|
| **+** (pata 3) | El voltaje del sensor. Sube cuando hace más calor |
| **−** (pata 2) | El límite, que ustedes eligen con el potenciómetro |

Si el sensor supera al límite, la salida (pata 1) sube y enciende el LED. Si no, baja.

El sensor es una **[NTC](../componentes/ntc.md)**: una resistencia que **disminuye** cuando se calienta.

### El problema del parpadeo

Una temperatura real siempre tiembla un poquito. Justo en el límite, el comparador diría sí, no, sí, no… La solución es usar **dos** límites: se enciende en uno y se apaga un poco más abajo. Esa separación se llama **histéresis**.

Pongan la separación en 0 y miren la franja amarilla. Después súbanla de a poco.

```simulador
umbral
```

## Piezas

```piezas
t3-incendio
```

## Armado

El chip tiene una **muesca** o un puntito que marca el lado de la pata 1. Las patas se cuentan dando la vuelta: del 1 al 4 bajando por la izquierda y del 5 al 8 subiendo por la derecha. **Si lo conectan al revés, se calienta y se daña:** revisen dos veces las patas 8 y 4.

```circuito
t3-incendio
```

Donde dos cables se cruzan en el dibujo no se tocan: están unidos solo donde hay un punto.

## Prueben y anoten

1. **Ajusten el límite.** Giren el potenciómetro hasta que el LED se encienda y vuelvan **apenas** hasta que se apague. Ese punto queda un poco por encima de la temperatura del cuarto.
2. **Calienten la NTC** apretándola entre los dedos.
3. **Suelten** y cuenten cuánto tarda en apagarse.
4. Recién entonces hagan el paso 6 y repitan.

| | Sin la de 100 kΩ | Con la de 100 kΩ |
|---|---|---|
| ¿Parpadea cerca del límite? | | |
| Segundos hasta que se apaga | | |

**Si con la de 100 kΩ ya no se apaga nunca:** suban un poco el límite.

### Llévenlo a la maqueta

- Pongan la NTC **cerca del techo**: el aire caliente sube.
- Usen cables largos, para que la protoboard quede fuera de la casita.
- Dejen el LED en la fachada, donde se vea.

## ¿Y si además…?

| Ahora quieren… | ¿Alcanza este circuito? |
|---|---|
| Que también suene | Sí, con un transistor como en el taller 2 (vean el reto Constructor) |
| Que avise solo si está activada, o que tenga botón de prueba | No: hay que juntar condiciones, con **compuertas** |
| Que muestre los grados en una pantalla | No: ya hay números, conviene un Arduino |
| Que avise al celular si no hay nadie en casa | No: hace falta red, un ESP32 |

## Retos

- **Explorador:** decoren la casita y busquen el mejor lugar para el sensor. ¿En qué lugar reacciona más rápido?
- **Constructor:** agreguen un [buzzer](../componentes/buzzer.md). La pata 1 no tiene fuerza para moverlo: usen un [2N2222](../componentes/transistor.md), con 1 kΩ entre la pata 1 y la base.
- **Mentor:** conviértanla en alarma de **frío**. Predigan qué dos piezas hay que intercambiar.
- **Detectives:** alguien armó todo, pero su LED está encendido con el cuarto fresco y se apaga al calentar la NTC. ¿Qué cables cambió?

```respuesta
**Constructor:** del riel + a una resistencia de 100 Ω, de ahí al buzzer (+), del buzzer (−) al colector, y el emisor al riel −. Si solo hace "clic", es de tipo **pasivo**: desconéctenlo, porque puede calentarse. Necesita una señal que suba y baje, y este circuito no la da. Usen otro LED, con su resistencia de 330 Ω.

**Mentor:** basta con intercambiar la NTC y la resistencia de 4.7 kΩ. Así el voltaje de la pata 3 sube cuando hace **frío**. No crucen las patas 2 y 3: la de 100 kΩ dejaría de dar histéresis.

**Detectives:** justamente las patas **2 y 3**: el límite y el sensor están cruzados.
```

````profundizar
### El sensor en números

La NTC (10 kΩ a 25 °C, con una constante B supuesta de 3950) y la de 4.7 kΩ forman un divisor. Sin la de 100 kΩ, `V = 5 × 4.7 / (NTC + 4.7)`.

| Temperatura | NTC | Voltaje en la pata 3 |
|---|---|---|
| 25 °C | 10 kΩ | 1.60 V |
| 35 °C | 6.5 kΩ | 2.10 V |
| 45 °C | 4.4 kΩ | 2.60 V |

Su NTC puede ser distinta: por eso el límite se ajusta con la perilla y no con esta tabla.

### ¿De dónde salen los 2 °C?

La salida del LM358 no llega a 5 V: con esta fuente sube hasta cerca de 3.5 V. La de 100 kΩ devuelve una parte pequeña de ese voltaje a la pata 3:

1. Cerca de 35 °C, la NTC y la de 4.7 kΩ equivalen a `Rth = 6.5 ∥ 4.7 ≈ 2.7 kΩ`.
2. La salida empuja la pata 3 en `3.5 × 2.7 / (2.7 + 100) ≈ 0.09 V`.
3. En esa zona, el divisor cambia unos 0.05 V por grado, así que `0.09 / 0.05 ≈ 2 °C`.

Con 470 kΩ la separación sería de unos 0.4 °C. ¿Qué valor daría unos 4 °C? (Respuesta: cerca de 47 kΩ.)

### Para usar bien el LM358

- Funciona con una sola fuente de 5 V. Muchos libros, como el nuestro en la página 341, explican los operacionales con fuente **doble** (+ y −), que otros modelos sí necesitan.
- Sus entradas trabajan bien hasta unos 3.5 V con esta fuente. No pongan el límite pegado al riel +.
- El chip trae **dos** amplificadores. En un montaje definitivo, el que no se usa no se deja al aire: se une la pata 6 con la 7 y la 5 se lleva al riel −.
- Un comparador "de verdad", como el LM393, hace lo mismo más rápido, pero su salida solo sabe bajar: necesita una resistencia hacia el riel +. El módulo [sensor de sonido](../componentes/sonido.md) del kit trae uno, con su propio potenciómetro.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 203 y 204 | Termistores: NTC y PTC | ¿Qué pasaría en esta alarma si usan una PTC en lugar de la NTC? |
| 340 | Lazo abierto, lazo cerrado y realimentación | La de 100 kΩ va a la entrada +. ¿Es realimentación positiva o negativa? |
| 354 | Sensor de temperatura con NTC | ¿Para qué usa el autor el potenciómetro? |

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 423 a 425 | Termistores | ¿Por qué hace falta otra resistencia para que un Arduino pueda leer la NTC? |

**Para Mentor, en inglés:** *Encyclopedia of Electronic Components*, vol. 3, desde la página 147.

Estos libros no explican la histéresis. Para eso: Texas Instruments, [Comparator with Hysteresis Reference Design](https://www.ti.com/lit/pdf/tidu020) (en inglés).

**Otras fuentes:** [hoja de datos del LM358](https://www.ti.com/lit/gpn/LM358-N) y [termostato analógico con NTC, de Elektor](https://www.elektormagazine.com/articles/build-ntc-based-analog-thermostat), que usa la misma idea para mover un relé. La maqueta es un diseño propio de este laboratorio.

## ¿Cómo sé que lo aprendí?

- [ ] Puedo decir qué recibe la pata 2 y qué recibe la pata 3.
- [ ] Vi (o intenté ver) el parpadeo y sé cómo se quita.
- [ ] Mi maqueta avisa con aire tibio y vuelve sola a la calma.
