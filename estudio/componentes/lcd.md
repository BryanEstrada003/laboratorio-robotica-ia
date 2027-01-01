# Pantalla LCD 16x2

Cristales líquidos que se oscurecen con la electricidad y dibujan letras.

```ficha
lcd
```

## Cómo se conecta

Se usa la librería *LiquidCrystal*, que ya viene con el Arduino IDE. En su ejemplo *HelloWorld* están los pines.

**El error más común:** pensar que está dañada porque se ve vacía o con cuadros negros: casi siempre es el contraste.

## Pruébenlo

La pata **A** no lleva cable en el dibujo: si quieren luz de fondo, únanla al riel + **a través de 330 Ω**.

Suban este programa:

```cpp
#include <LiquidCrystal.h>
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

void setup() {
  lcd.begin(16, 2);
  lcd.print("Funciona!");
}

void loop() {}
```

```circuito
p-lcd
```

- **Si funciona:** se lee `Funciona!`.
- **Si no:** si se ven cuadros negros o nada, pongan **V0** al centro del potenciómetro (extremos a 5 V y GND) y giren.
