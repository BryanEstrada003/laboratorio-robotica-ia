# Lección 8. Capacitores y fuentes

Al terminar sabrán cómo se "guarda tiempo" con una resistencia y un capacitor.

## Pregunta para empezar

Si llenan un vaso con un chorro cada vez más débil, ¿cuándo se llena? Anoten su idea.

## Armen primero

El capacitor de 100 µF tiene **polaridad**: la franja al −.

```piezas
l8-carga
```

```circuito
l8-carga
```

```cpp
const int PIN_CARGA = 8;
const int PIN_MEDIR = A0;

void setup() {
  pinMode(PIN_CARGA, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  digitalWrite(PIN_CARGA, (millis() / 5000) % 2);   // 5 s carga, 5 s descarga
  Serial.println(analogRead(PIN_MEDIR));
  delay(100);
}
```

Abran **Herramientas > Serial Plotter**. Antes de mirar, dibujen en papel la forma que esperan.

## La idea clave

El [capacitor](../componentes/capacitor.md) se llena rápido al principio y cada vez más despacio. El ritmo lo da `t = R × C`, la **constante de tiempo**:

`10 000 Ω × 0.0001 F = 1 segundo`

En ese tiempo llega al **63 %** (unos 3.2 V). En cinco tiempos, está casi lleno.

```pieza
capacitor
```

## Para qué sirve

- **Esperar:** el [temporizador 555](../componentes/ne555.md) mide cuánto tarda en llenarse (lección 9).
- **Alisar:** junto a un chip entrega corriente de golpe y quita los bajones (taller 4).
- **Fuentes:** después de los diodos, rellena los huecos de la corriente.

## Preguntas

**1.** Con 100 kΩ en lugar de 10 kΩ, ¿qué cambia?

```respuesta
Tarda diez veces más: la constante pasa a 10 segundos. Con 5 segundos de carga ya no se llena.
```

**2.** ¿Qué lee A0 tras una constante de tiempo?

```respuesta
El 63 % de 1023: cerca de **645**.
```

## Retos

- **Explorador:** cambien los 5 segundos por 2 y miren cómo cambia el dibujo.
- **Constructor:** midan con `millis()` cuánto tarda en llegar a 645 y comparen con `R × C`.
- **Mentor:** calculen la capacidad real de su capacitor a partir del tiempo medido. ¿Cuánto se aleja de 100 µF?

````profundizar
### La curva

`V = 5 × (1 − e^(−t / RC))`. Al descargar, `V = V₀ × e^(−t / RC)`.

Los capacitores reales pueden diferir bastante de lo que dicen, y más los electrolíticos.
````

## Lean en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 104 a 112 | Condensadores | ¿En qué unidad se mide la capacidad? |
| 208 a 211 | Fuentes de alimentación | ¿Qué bloques tiene una fuente? |

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 36 a 39 | Condensadores | ¿Qué es un condensador de filtro? |

**Para Mentor, en inglés:** Platt, *Make: Electronics* (2021), experimento 9, p. 79 a 86.

## ¿Cómo sé que lo aprendí?

- [ ] Dibujé la curva antes de verla.
- [ ] Sé calcular una constante de tiempo.
- [ ] Puse el electrolítico con la franja al lado correcto.
