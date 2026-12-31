# Taller 1. La ventana que avisa, sin programar

**Escalón 1** de [la escalera](../escalera.md).

## El problema

Quieren mirar una luz y saber si la ventana quedó bien cerrada. Nada más.

## ¿Necesito un Arduino para esto?

Hablen un momento y hagan su apuesta: ¿sí o no?, ¿por qué?

```respuesta
**No.** Solo hay una pregunta (¿abierta o cerrada?) y una respuesta (luz sí o luz no). Con un camino que se corta y se une alcanza: el papel aluminio es el interruptor.
```

## La idea nueva: circuito abierto y cerrado

La corriente necesita un camino completo: sale del **+**, pasa por las piezas y vuelve al **−**. Si el camino se corta en cualquier parte, no circula en ninguna.

- **Ventana cerrada:** las dos tiras de aluminio se tocan, el camino está completo y el [LED](../componentes/led.md) enciende.
- **Ventana abierta:** el camino se corta y el LED se apaga.

## Piezas

```piezas
t1-ventana
```

> **La fuente:** la [MB102](../componentes/fuente.md) se encaja en la [protoboard](../componentes/protoboard.md). Revisen que su puente (la piecita que elige el voltaje) esté en **5V** y no en 3.3V. Si no la tienen a mano, usen los pines **5V** y **GND** de un Arduino: sin programa que haga algo, solo es una fuente.

## Armado

```circuito
t1-ventana
```

## Prueben y anoten

| Prueba | ¿Qué creen que pasará? | ¿Qué pasó? |
|---|---|---|
| Ventana cerrada | | |
| Ventana abierta | | |
| LED puesto al revés | | |
| Una hoja de papel entre las tiras | | |

El LED al revés no se daña con 5 V y la resistencia puesta: simplemente no deja pasar corriente.

## ¿Y si además…?

| Ahora quieren… | ¿Alcanza este circuito? |
|---|---|
| Que la luz se encienda al **abrir**, no al cerrar | No: hay que invertir la señal. Con un transistor se puede ([taller 2](../t2-luz-noche/leccion.md)) |
| Que siga avisando aunque cierren la ventana | No: este circuito **no recuerda** nada |
| 10 segundos para salir y una clave para apagarla | No: hay varios tiempos y estados. **Ahí el Arduino sí vale la pena**, y por eso el [proyecto 1](../../01-alarma-ventana/guia.md) usa uno |

## Retos

- **Explorador:** cambien el aluminio por otro interruptor casero: dos monedas, un clip, un botón.
- **Constructor:** pongan dos ventanas de modo que el LED encienda solo si **las dos** están cerradas. ¿Van en serie o en paralelo?
- **Mentor:** calculen la corriente con 330 Ω y con 1 kΩ, suponiendo 2 V en el LED. Comparen el brillo.
- **Detectives:** la ventana está cerrada y el LED no enciende. Escriban cuatro causas posibles y en qué orden las revisarían.

```respuesta
**Constructor:** en **serie**, una después de la otra: si cualquiera se abre, el camino se corta.

**Mentor:** (5 − 2) / 330 ≈ 9 mA y (5 − 2) / 1000 = 3 mA.

**Detectives:** la fuente apagada o en 3.3 V, el LED al revés, el aluminio que no toca, o dos patas en filas distintas de la protoboard. Conviene empezar por lo más fácil de mirar.
```

````profundizar
### Las dos ventanas ya son lógica

Digan que una ventana cerrada vale **1** y que el LED encendido vale **1**.

- En serie, el LED vale 1 solo si ventana A **y** ventana B valen 1. Es la función **AND**.
- En paralelo, basta con que A **o** B valgan 1. Es la función **OR**.

Las compuertas de la semana 4 hacen lo mismo, pero con transistores en vez de aluminio.

### ¿Por qué no usar esto como alarma de verdad?

Porque la luz encendida significa "todo bien". Es una buena costumbre: si se corta un cable o se acaba la batería, la luz se apaga y uno se entera. Muchas alarmas reales vigilan así, con un circuito que normalmente está cerrado.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 454 y 455 | Sistemas cableados | ¿Por qué este taller es un sistema cableado? |

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 42 a 44 | Pulsadores | Nuestro aluminio, ¿se parece más a un botón normalmente abierto o normalmente cerrado? |

## ¿Cómo sé que lo aprendí?

- [ ] Puedo seguir con el dedo el camino de la corriente, del + al −.
- [ ] Encontré una falla sin mover cables al azar.
- [ ] Puedo decir dos cosas que este circuito no puede hacer.
