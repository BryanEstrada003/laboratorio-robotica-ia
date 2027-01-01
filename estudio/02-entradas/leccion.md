# Lección 2. Entradas digitales y pull-up

Al terminar sabrán cómo se entera el Arduino de que apretaron un botón, y por qué la [alarma de ventana](../../01-alarma-ventana/guia.md) usa `INPUT_PULLUP`.

## Pregunta para empezar

Si un pin del Arduino no está conectado a **nada**, ¿lee 0, lee 1 u otra cosa? Anoten su apuesta.

## Armen primero

```piezas
l2-boton
```

```circuito
l2-boton
```

## Experimento 1: el pin en el aire

Saquen del botón el cable que viene del pin 7 y déjenlo suelto. Suban este programa, abran el Monitor Serie (115200) y toquen con el dedo la punta metálica del cable.

```cpp
const int PIN_LED = 11;
const int PIN_BOTON = 7;

void setup() {
  pinMode(PIN_LED, OUTPUT);
  pinMode(PIN_BOTON, INPUT);
  Serial.begin(115200);
}

void loop() {
  int lectura = digitalRead(PIN_BOTON);
  digitalWrite(PIN_LED, lectura);
  Serial.println(lectura);
  delay(200);
}
```

¿Qué vieron? Ahora cambien `INPUT` por `INPUT_PULLUP` y repitan. Al terminar, vuelvan a conectar el cable al botón.

## La idea clave

Un pin de entrada casi no deja pasar corriente: solo **mira** el voltaje. Si no está conectado a nada, no hay quién decida y lee cualquier cosa. A eso se le dice que está **al aire** o **flotando**.

Una resistencia **pull-up** tira el pin suavemente hacia 5 V. El botón, al apretarlo, lo une directo a GND y gana:

| Botón | Voltaje en el pin | `digitalRead` |
|---|---|---|
| Suelto | 5 V, por la pull-up | `HIGH` |
| Apretado | 0 V, por el botón | `LOW` |

El Arduino ya trae esa resistencia adentro. `INPUT_PULLUP` la enciende. Por eso el circuito no lleva ninguna.

```pieza
boton
```

## Experimento 2: que se entienda

Con `INPUT_PULLUP` el LED está encendido y se **apaga** al apretar. Suban esto:

```cpp
const int PIN_LED = 11;
const int PIN_BOTON = 7;

void setup() {
  pinMode(PIN_LED, OUTPUT);
  pinMode(PIN_BOTON, INPUT_PULLUP);
}

void loop() {
  if (digitalRead(PIN_BOTON) == LOW) {
    digitalWrite(PIN_LED, HIGH);
  } else {
    digitalWrite(PIN_LED, LOW);
  }
}
```

**Lean antes de subir:** ¿qué creen que hará? En mBlock sería: *por siempre, si ¿pin 7 está en bajo? entonces encender, si no apagar*. El `if` es su bloque *si / si no*.

## Preguntas

**1.** ¿Por qué apretado se lee `LOW`?

```respuesta
Porque el botón une el pin con GND, que es 0 V. La pull-up no puede competir con un camino directo.
```

**2.** ¿Y si quisieran que apretado sea `HIGH`?

```respuesta
Se usa una resistencia **pull-down**: 10 kΩ del pin a GND, y el botón entre 5 V y el pin. Con `INPUT`, suelto lee `LOW` y apretado `HIGH`. El Arduino UNO no trae pull-down adentro.
```

**3.** ¿Qué pasa si el botón une 5 V con GND directamente, sin resistencia?

```respuesta
Un **corto**: pasa muchísima corriente. La resistencia de pull-up o pull-down existe para que eso no ocurra.
```

## Retos

- **Explorador:** hagan un timbre: mientras aprietan, suena el [buzzer](../componentes/buzzer.md) en el pin 6.
- **Constructor:** un toque enciende y otro toque apaga. Pista: guarden cómo estaba el botón en la vuelta anterior.
- **Mentor:** **botón invisible.** Una tira de papel aluminio puede detectar el dedo sin apretar nada. Lean en Torrente, p. 342 a 347: necesita una resistencia de 1 MΩ o más y la librería `CapacitiveSensor`.
- **Detectives:** contando toques, a veces un toque cuenta como tres. ¿Por qué?

```respuesta
**Detectives:** las láminas del botón **rebotan** unos milisegundos antes de quedarse quietas, y el Arduino es tan rápido que ve cada rebote. Una solución: después de un cambio, esperar unos 30 ms antes de volver a mirar.
```

````profundizar
### ¿Cuánta corriente gasta la pull-up?

La del Arduino UNO mide entre 20 y 50 kΩ. Con el botón apretado, `I = 5 V / 20 kΩ = 0.25 mA` como mucho. Casi nada.

### Señal digital y analógica

Un botón solo tiene dos estados: es **digital**. La luz o la temperatura cambian poco a poco: son **analógicas**, y para ellas existen los pines A0 a A5 (lección 4).
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 448 | Señales analógicas y digitales | Den un ejemplo de cada una que haya en su casa. |

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 16 y 17 | Resistencias pull-up y pull-down | ¿Por qué no se conecta la entrada directo a tierra, sin resistencia? |
| 303 a 310 | Entradas digitales con pulsadores | Con pull-up, ¿qué se lee al pulsar? |

## ¿Cómo sé que lo aprendí?

- [ ] Vi un pin al aire leyendo valores sin sentido.
- [ ] Puedo explicar por qué con INPUT_PULLUP apretado es LOW.
- [ ] Cambié el programa para que haga algo distinto y predije el resultado.
