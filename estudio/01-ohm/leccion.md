# Lección 1. Voltaje, corriente y resistencia

Al terminar sabrán por qué el LED de la [alarma de ventana](../../01-alarma-ventana/guia.md) lleva una resistencia de 330 Ω.

## Pregunta para empezar

Si conectan tres resistencias distintas a los mismos 5 V, ¿por cuál pasa más corriente? Anoten su apuesta.

## La idea clave

Imaginen agua en mangueras:

| Electricidad | Se mide en | En el agua sería | Qué es |
|---|---|---|---|
| **Voltaje** (V) | voltios, V | la presión | El empujón que mueve las cargas. Siempre se mide **entre dos puntos** |
| **Corriente** (I) | amperios, A (o mA) | el caudal | Cuántas cargas pasan cada segundo |
| **Resistencia** (R) | ohmios, Ω | una parte angosta | Cuánto se opone al paso |

**Ley de Ohm:** `I = V / R`. Más voltaje, más corriente. Más resistencia, menos corriente.

> La analogía tiene límites. Un cable cortado no derrama nada: sin camino de vuelta, no circula corriente en ninguna parte del circuito. Y las cargas ya están dentro del cable: la fuente no las fabrica, las empuja.

**Leyes de Kirchhoff:**

- **De corrientes:** lo que entra a una unión es igual a lo que sale.
- **De voltajes:** al recorrer un camino cerrado, las caídas suman lo mismo que la fuente.

## Experimenten

Antes de mover algo, digan qué creen que va a pasar.

```simulador
ohm
```

## Práctica A: en paralelo

Basada en la práctica de Ley de Ohm y Kirchhoff de un curso de Fundamentos de Electricidad, adaptada de 10 V a los 5 V del Arduino.

```piezas
01-ohm-paralelo
```

Si no tienen la de 39 kΩ, usen otra y calculen con su valor.

```circuito
01-ohm-paralelo
```

**Primero calculen y después midan.**

| Resistencia | Voltaje calculado | Voltaje medido | Corriente calculada | Corriente medida |
|---|---|---|---|---|
| 1 kΩ | | | | |
| 4.7 kΩ | | | | |
| 39 kΩ | | | | |

### Cómo medir sin romper nada

Si es la primera vez, miren la ficha del [multímetro](../componentes/multimetro.md).

| Quiero medir | Perilla | Cómo se conecta |
|---|---|---|
| Voltaje | V DC | **En paralelo:** las puntas tocan las dos patas de la pieza, sin desarmar nada |
| Corriente | mA DC | **En serie:** se abre el circuito y la corriente pasa *por dentro* del multímetro |

> **Cuidado:** en modo corriente, el multímetro es casi un cable. Si lo ponen en paralelo (una punta al riel + y otra al riel −) hacen un **corto**. Desconecten el USB, cambien la conexión y vuelvan a encender.

## Práctica B: en serie

```circuito
01-ohm-serie
```

| Resistencia | Voltaje calculado | Voltaje medido |
|---|---|---|
| 1 kΩ | | |
| 4.7 kΩ | | |
| 39 kΩ | | |
| **Suma** | | |

### Sin multímetro: el Arduino como voltímetro

Con el cable del último paso, suban este programa y abran el Monitor Serie a 115200:

```cpp
void setup() { Serial.begin(115200); }

void loop() {
  int lectura = analogRead(A0);              // 0 a 1023
  Serial.println(lectura * 5.0 / 1023.0);    // voltios
  delay(500);
}
```

A0 mide contra GND, o sea, el voltaje que queda sobre la de 39 kΩ. **Nunca** le den más de 5 V ni menos de 0 V.

## ¿Y el LED de la alarma?

Un [LED](../componentes/led.md) se queda con unos 2 V (cambia un poco según el color). Los 3 V restantes caen en la [resistencia](../componentes/resistencia.md):

`I = (5 − 2) / 330 ≈ 0.009 A = 9 mA`

Es suficiente para verlo y seguro para el LED y el pin. Sin resistencia, nada limitaría la corriente.

## Preguntas

**1.** En paralelo, ¿por cuál resistencia pasa más corriente?

```respuesta
Por la de **1 kΩ**, la más pequeña: 5 / 1000 = 5 mA. Por la de 39 kΩ pasan solo 0.13 mA.
```

**2.** En serie, ¿sobre cuál cae más voltaje?

```respuesta
Sobre la de **39 kΩ**: unos 4.36 V. La corriente es la misma en las tres, así que cae más donde hay más resistencia.
```

**3.** Si agregan otra resistencia en paralelo, ¿la fuente entrega más o menos corriente? ¿Y en serie?

```respuesta
En paralelo, **más**: se abre un camino nuevo. En serie, **menos**: el único camino se vuelve más difícil.
```

## Retos

- **Explorador:** lean los colores de cinco resistencias del kit y ordénenlas de menor a mayor.
- **Constructor:** muestren en el Monitor Serie el voltaje y la corriente por la de 39 kΩ.
- **Mentor:** combinen las tres para lograr una resistencia total cercana a 5 kΩ. Predigan cada voltaje antes de medir.
- **Detectives:** alguien escribió "la corriente de cada resistencia en paralelo depende de la corriente máxima que entrega la fuente". ¿Está bien? Diseñen una medición que lo demuestre.

````profundizar
### Divisor de voltaje

En serie la corriente es una sola: `I = V / (R1 + R2 + R3)`. El voltaje en una resistencia es `I × Rk`, así que:

`Vk = V × Rk / (R1 + R2 + R3)`

### Divisor de corriente

En paralelo todas comparten `V`. Con dos resistencias, `V = I_total × (R1 × R2) / (R1 + R2)`, y dividiendo para `R1`:

`I1 = I_total × R2 / (R1 + R2)`

Arriba va la **otra** resistencia: por eso la pequeña se lleva más.

### Thévenin

Cualquier red de fuentes y resistencias, vista desde dos puntos, se comporta como una fuente `Vth` en serie con una resistencia `Rth`.

**Ejercicio resuelto.** Un divisor de 5 V con 1 kΩ arriba y 4.7 kΩ abajo alimenta una carga de 39 kΩ conectada a la de abajo.

1. Sin la carga: `Vth = 5 × 4.7 / 5.7 = 4.12 V`.
2. Fuente reemplazada por un cable: `Rth = 1 ∥ 4.7 = 0.825 kΩ`.
3. Con la carga: `V = 4.12 × 39 / (39 + 0.825) = 4.04 V`.

**Para practicar:** repitan el cálculo con una carga de 1 kΩ. ¿Por qué el voltaje cae tanto? (Respuesta: 2.26 V.)
````

## Lee en el libro

Hermosa Donate, A. (2013). *Electrónica aplicada*. Alfaomega / Marcombo.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 25 a 33 | Medidas y uso del polímetro (multímetro) | ¿Qué pasa si eligen una escala menor que lo que van a medir? |
| 37 a 46 | Resistencias y código de colores | ¿Para qué sirve la cuarta banda? |
| 81 a 93 | Ley de Ohm, serie, paralelo y mixtos | ¿Por qué la resistencia total en paralelo es menor que la más pequeña? |
| 94 a 103 | Kirchhoff y Thévenin | ¿Qué es un nudo y qué es una malla? |

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*. Explica lo mismo pensando ya en el Arduino.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 12 a 16 | Serie, paralelo y divisor de tensión | ¿En cuál de los dos la corriente es la misma en todas las piezas? |
| 57 a 60 | Uso del multímetro digital | ¿Para qué sirve probar la continuidad en una protoboard vieja? |

## ¿Cómo sé que lo aprendí?

- [ ] Predije los tres voltajes en serie antes de medir y acerté dentro de 0.2 V.
- [ ] Puedo explicar por qué medir corriente en paralelo es peligroso.
- [ ] Sé calcular la resistencia de un LED con otro voltaje.
