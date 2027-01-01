# Receptor infrarrojo y control

El control envía destellos que no vemos. El receptor los convierte en un código, distinto para cada tecla.

```ficha
infrarrojo
```

## Cómo se conecta

S a un pin digital. El orden de las patas cambia según la marca: **lean lo impreso**. En el programa hace falta una librería.

**El error más común:** probarlo al sol: tiene muchísima luz infrarroja y lo confunde.

## Pruébenlo

El orden de las patas cambia según la placa: **lean lo impreso**. No hace falta librería.

Suban este programa:

```cpp
void setup() { pinMode(2, INPUT); pinMode(13, OUTPUT); }

void loop() {
  digitalWrite(13, !digitalRead(2));
}
```

```circuito
p-infrarrojo
```

- **Si funciona:** la luz 13 parpadea al apretar una tecla del control.
- **Si no:** revisen la pila del control y quiten la lámina de plástico si es nuevo.
