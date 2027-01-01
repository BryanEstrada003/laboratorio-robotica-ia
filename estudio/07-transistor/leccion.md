# Lección 7. Transistor y relé

Al terminar sabrán cómo una señal pequeña, como la de un pin, mueve algo que pide mucha corriente.

## Pregunta para empezar

Un pin entrega unos 20 mA y la bobina de un relé pide cerca de 70 mA. ¿Cómo lo harían? Anoten su idea.

> **Solo 5 V.** El relé sirve para cosas grandes, pero aquí **nunca** se conecta nada a la corriente de la pared.

## Armen

El relé suelto **no calza bien en la protoboard**: usen cables con punta hembra, o pidan a una persona adulta que suelde cables.

```piezas
l7-rele
```

```circuito
l7-rele
```

Antes de armar, identifiquen con el multímetro las patas del [relé](../componentes/rele.md): la bobina marca unos 70 Ω, y **NC** pita con COM sin corriente. La otra es **NO**.

## La idea clave

Son tres circuitos encadenados:

1. El botón manda una corriente pequeña a la **base**.
2. El [transistor](../componentes/transistor.md) deja pasar la corriente grande de la **bobina**.
3. El imán de la bobina mueve el **contacto**, que enciende otra cosa.

```pieza
transistor
```

`I base = (5 − 0.7) / 1000 ≈ 4 mA`. Con ganancia de 100 podría pasar 400 mA, mucho más de lo que pide la bobina: el transistor queda **saturado**, abierto del todo.

## El diodo no es adorno

Al cortar la corriente, la bobina se resiste y produce un golpe de voltaje que puede quemar el transistor. El [diodo](../componentes/diodo.md) le da un camino para apagarse.

```pieza
rele
```

## Con el Arduino

Apaguen. Quiten el botón, lleven la resistencia de 1 kΩ al **pin 8** y unan el **GND** del Arduino con el riel −. Después:

```cpp
const int PIN_RELE = 8;

void setup() { pinMode(PIN_RELE, OUTPUT); }

void loop() {
  digitalWrite(PIN_RELE, HIGH);
  delay(2000);
  digitalWrite(PIN_RELE, LOW);
  delay(2000);
}
```

**Lean antes de subir:** ¿cuántos clics oirán en diez segundos?

## Preguntas

**1.** ¿Por qué el GND del Arduino tiene que unirse al de la fuente?

```respuesta
La corriente de la base necesita un camino de vuelta. Sin GND común, el transistor no recibe la orden.
```

**2.** ¿Qué pasa si el diodo queda con la franja hacia el colector?

```respuesta
Conduce directo: **corto circuito** a través del transistor. Por eso se revisa antes de encender.
```

## Retos

- **Explorador:** escuchen el relé y cuenten cuántos clics por minuto hace su programa.
- **Constructor:** enciendan un LED por el contacto NC y otro por el NO.
- **Mentor:** hagan que el relé se quede activado solo, usando su propio contacto, y que un segundo botón lo suelte.

````profundizar
### ¿Relé o transistor?

El transistor es rápido y silencioso, pero los dos circuitos comparten GND. El relé es lento y suena, pero su contacto está **aislado** de la bobina.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 232 a 250 | El transistor bipolar | ¿Cómo se llaman sus tres patas y qué es la saturación? |

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 40 a 42 | Transistores | ¿En qué modos actúa como un interruptor? |

**Para Mentor, en inglés:** Platt, *Make: Electronics* (2021), experimento 7, p. 61 a 65. Su relé es de 9 V: lean la idea, usen los 5 V.

## ¿Cómo sé que lo aprendí?

- [ ] Identifiqué las patas del relé con el multímetro.
- [ ] Puedo explicar para qué está el diodo.
- [ ] Hice que el Arduino mueva el relé.
