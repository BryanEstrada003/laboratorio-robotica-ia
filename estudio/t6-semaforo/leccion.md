# Taller 6. Semáforo: ¿compuertas o Arduino?

Van a hacer el mismo semáforo dos veces y decidir cuál conviene.

## El problema

Tres luces que se turnan solas: **verde**, **amarillo**, **rojo**, y otra vez.

## ¿Necesito un Arduino para esto?

Anoten su respuesta antes de seguir.

```respuesta
**No es obligatorio.** Es un orden fijo que se repite. Hace falta algo que marque el tiempo, algo que **recuerde** en qué turno va y algo que decida qué luz toca. Las compuertas solas no recuerdan nada: por eso se suma un [flip-flop](../componentes/flipflop.md).
```

## Primero con Arduino

Es lo que ya conocen, y sirve para saber cómo debe verse.

```piezas
t6-arduino
```

```circuito
t6-arduino
```

```cpp
const int ROJO = 11, AMARILLO = 10, VERDE = 9;

void luz(int pin, int ms) {
  digitalWrite(pin, HIGH);
  delay(ms);
  digitalWrite(pin, LOW);
}

void setup() {
  pinMode(ROJO, OUTPUT);
  pinMode(AMARILLO, OUTPUT);
  pinMode(VERDE, OUTPUT);
}

void loop() {
  luz(VERDE, 4000);
  luz(AMARILLO, 2000);
  luz(ROJO, 2000);
}
```

## Ahora sin Arduino

Son tres piezas, una para cada trabajo:

| Trabajo | Quién lo hace |
|---|---|
| Marcar el tiempo | [555](../componentes/ne555.md): un pulso cada 2 segundos |
| Recordar el turno | [74HC74](../componentes/flipflop.md): cuenta 0, 1, 2, 3 |
| Decidir la luz | [74HC08](../componentes/compuertas.md): compuertas Y |

El contador tiene dos bits, **B** y **A**:

| B | A | Luz | Por qué |
|---|---|---|---|
| 0 | 0 | Verde | no B |
| 0 | 1 | Verde | no B |
| 1 | 0 | Amarillo | B **y** no A |
| 1 | 1 | Rojo | B **y** A |

Armen **una etapa a la vez** y no sigan hasta que funcione. Apaguen la fuente antes de cambiar cables.

### Etapa 1: el reloj

```piezas
t6-reloj
```

```circuito
t6-reloj
```

El LED debe encender y apagar cada 2 segundos, más o menos.

### Etapa 2: contar

Dejen armado el 555. En el dibujo aparece resumido como "555, pata 3". Pueden quitar su LED.

```piezas
t6-contador
```

```circuito
t6-contador
```

Anoten lo que ven en A y B después de cada pulso. ¿Coincide con las dos primeras columnas de la tabla?

### Etapa 3: las tres luces

Quiten los LED A y B. Los cables del contador se quedan.

```piezas
t6-semaforo
```

```circuito
t6-semaforo
```

## Si no avanza

- **El contador no cuenta:** revisen las patas 1, 4, 10 y 13, y que el 555 parpadee.
- **Cuenta raro o salta:** revisen el 100 nF. Pueden probar una resistencia de 4.7 kΩ de la pata 3 del 555 al riel +.
- **Dos luces a la vez:** un cable de las compuertas está en otra pata.

## Preguntas

**1.** ¿Por qué no bastan las compuertas?

```respuesta
Su salida depende solo de lo que hay **ahora** en las entradas. Para turnarse hay que recordar en qué paso va, y eso lo hace el flip-flop.
```

**2.** Quieren que el verde dure el doble. ¿Qué cambian en cada versión?

```respuesta
Con Arduino, un número. Con chips hay que cambiar la lógica o contar hasta más, con otro flip-flop.
```

## Comparen

| | Arduino | Chips |
|---|---|---|
| Cables | | |
| Minutos para cambiar los tiempos | | |
| Si se va la luz, ¿cómo vuelve? | | |

¿Cuál usarían en una maqueta? ¿Por qué?

## Retos

- **Explorador:** hagan el semáforo más rápido cambiando solo el capacitor del 555.
- **Constructor:** añadan un buzzer que suene solo con el rojo.
- **Mentor:** un **cruce de dos calles**. Diseñen primero la tabla de las seis luces: cuando una calle tiene verde o amarillo, la otra está en rojo.

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 471 a 476 | Compuertas lógicas | ¿Qué hace cada una? |
| 317 a 321 | El 555 | ¿De qué depende el ritmo? |

## ¿Cómo sé que lo aprendí?

- [ ] Armé el semáforo con Arduino y sin él.
- [ ] Expliqué qué recuerda el flip-flop y qué deciden las compuertas.
- [ ] Elegí una versión y di una razón.
