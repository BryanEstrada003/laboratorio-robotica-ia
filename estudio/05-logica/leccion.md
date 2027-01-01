# Lección 5. Binario y compuertas

Al terminar sabrán cómo se deciden cosas con solo **sí** y **no**, y harán que un circuito **recuerde**.

## Pregunta para empezar

Una máquina arranca con un botón verde y se detiene con uno rojo. Sueltan el verde y **sigue** andando. ¿Cómo se acuerda? Anoten su idea.

## Las tres operaciones

En binario solo hay **0** (no, 0 V) y **1** (sí, 5 V). Una tabla que dice qué sale con cada combinación es una **tabla de verdad**:

| A | B | A **Y** B | A **O** B | **NO** A |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 |

Prueben cada una:

```pieza
compuertas
```

En C++: **Y** es `&&`, **O** es `||` y **NO** es `!`. Los chips que hacen lo mismo sin programa son las [compuertas](../componentes/compuertas.md): las usarán en el [taller 4](../t4-compuertas/leccion.md).

## Armen: marcha y paro

```piezas
l5-memoria
```

```circuito
l5-memoria
```

```cpp
const int PIN_LED = 11;
const int PIN_MARCHA = 7;
const int PIN_PARO = 4;
bool andando = false;

void setup() {
  pinMode(PIN_LED, OUTPUT);
  pinMode(PIN_MARCHA, INPUT_PULLUP);
  pinMode(PIN_PARO, INPUT_PULLUP);
}

void loop() {
  bool marcha = digitalRead(PIN_MARCHA) == LOW;
  bool paro = digitalRead(PIN_PARO) == LOW;
  andando = (marcha || andando) && !paro;
  digitalWrite(PIN_LED, andando);
}
```

**Lean antes de subir:** ¿qué pasa si aprietan los dos a la vez? Léanlo en voz alta: "anda si aprietan marcha **o** ya estaba andando, **y no** aprietan paro".

## La idea clave

`andando` usa su propio valor anterior. Esa vuelta de la salida a la entrada es una **memoria**. Sin ella, el LED solo estaría encendido mientras aprietan.

Una memoria de sí o no guarda **un bit**. Con 8 bits se hace un **byte**, que cuenta de 0 a 255: por eso `analogWrite` llega hasta 255.

## Preguntas

**1.** ¿Cuánto es el número binario `101`?

```respuesta
**5**: 1×4 + 0×2 + 1×1.
```

**2.** ¿Qué pasa al apretar los dos botones?

```respuesta
Se apaga. `!paro` es falso, y con un **Y** basta un falso para que todo sea falso. En máquinas reales se quiere así: parar gana.
```

## Retos

- **Explorador:** cuenten de 0 a 31 con los dedos de una mano, usando cada dedo como un bit.
- **Constructor:** muestren en el [RGB](../componentes/rgb.md) verde si anda y rojo si está detenido.
- **Mentor:** un cable de paro roto no se nota hasta que lo necesitan. Cambien el circuito y el programa para que un cable cortado **detenga** la máquina.
- **Detectives:** el LED enciende solo al subir el programa y no se apaga. ¿Qué revisarían?

```respuesta
**Mentor:** usen un contacto que esté **cerrado** mientras no se toca (por ejemplo, un cable a GND que se quita para parar). Con pull-up, cortado se lee `HIGH`: tomen `HIGH` como "parar".

**Detectives:** el botón de marcha puesto en dos patas que ya están unidas: se lee apretado siempre. Usen dos patas en diagonal.
```

````profundizar
### Con contactos en lugar de chips

Dos interruptores en **serie** hacen un **Y**; en **paralelo**, un **O**. Ya lo vieron en el [taller 1](../t1-ventana/leccion.md).

### De estados a memoria

La alarma del proyecto 1 es esto mismo en grande: en lugar de un bit recuerda en cuál de cinco estados está.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 471 a 475 | Puertas lógicas | ¿En qué se diferencia la suma lógica de la suma de siempre? |

**Para Mentor, en inglés:** Platt, *Make: Electronics* (2021), experimento 19, p. 186 a 195. Alimenta los chips desde 9 V con un regulador: ustedes usen los 5 V.

## ¿Cómo sé que lo aprendí?

- [ ] Puedo escribir la tabla de verdad de Y, O y NO sin mirar.
- [ ] Hice que el circuito recuerde y puedo explicar cómo.
- [ ] Convertí un número binario de 3 cifras.
