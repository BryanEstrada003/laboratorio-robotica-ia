# Lección 6. Diodos y LED

Al terminar sabrán por qué un LED puesto al revés no enciende, y qué pieza protege a un circuito de sus propios motores.

## Pregunta para empezar

Si dan vuelta a una resistencia, no pasa nada. ¿Y si dan vuelta a un LED? Anoten su apuesta.

## Armen primero

```piezas
l6-diodo
```

```circuito
l6-diodo
```

Anoten:

| Franja del diodo | ¿El LED enciende? |
|---|---|
| Hacia el − | |
| Hacia el + | |

## La idea clave

Un [diodo](../componentes/diodo.md) deja pasar la corriente solo de **ánodo** a **cátodo** (el lado de la franja). A favor se llama **polarización directa**; en contra, **inversa**, y es como un interruptor abierto.

```pieza
diodo
```

Al conducir se queda con unos **0.7 V**. Por eso el LED se ve un poco más débil con el diodo en el camino.

Un [LED](../componentes/led.md) es un diodo que da luz y se queda con unos 2 V:

`I = (5 − 2 − 0.7) / 330 ≈ 7 mA`

## Preguntas

**1.** Sin el diodo, ¿cuánta corriente pasaba?

```respuesta
`(5 − 2) / 330 ≈ 9 mA`.
```

**2.** ¿Para qué sirve un camino de un solo sentido?

```respuesta
Para que una pila puesta al revés no dañe nada, para convertir corriente alterna en continua y para apagar el golpe de voltaje de motores y relés (lección 7).
```

## Retos

- **Explorador:** busquen un aparato viejo **desenchufado y sin pilas** donde se vea un diodo, sin abrirlo si es de pared.
- **Constructor:** con dos LED al revés uno del otro, hagan un probador que diga para qué lado va la corriente.
- **Mentor:** midan con el multímetro el voltaje sobre el diodo, la resistencia y el LED. ¿Suman 5 V?

````profundizar
### De alterna a continua

La corriente de la pared va y viene. Con diodos se deja pasar solo una dirección, y un capacitor rellena los huecos. **No lo armen con la pared:** se estudia en el libro.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 199 a 201 | El diodo, directa e inversa | ¿Cuánto es el voltaje umbral típico? |

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 34 y 35 | Diodos y LED | ¿Cómo se sabe cuál es el terminal negativo? |

## ¿Cómo sé que lo aprendí?

- [ ] Predije qué pasaba al dar vuelta el diodo.
- [ ] Sé identificar la franja y el cátodo.
- [ ] Calculé la corriente con el diodo en serie.
