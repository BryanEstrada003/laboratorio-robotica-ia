# Qué comprar y para qué

Con el kit ya pueden hacer casi todos los proyectos, la lección 1 y el taller 1. Todo lo de esta lista está **por comprar**: consigan solo lo que van a usar pronto.

## Primero: talleres 2 y 3

| Pieza | Cuántas | Para qué |
|---|---|---|
| Multímetro | 1 | Lección 1 y encontrar fallas en todo lo demás. Uno sencillo alcanza |
| Transistor 2N2222 (PN2222A o P2N2222A) | 5 | Taller 2 y más adelante el relé. Son delicados: conviene tener repuesto |
| LM358, de 8 patas para protoboard (DIP) | 2 | Taller 3 |

## Después: lógica y regadera

| Pieza | Cuántas | Para qué |
|---|---|---|
| Compuertas 74HC08 (AND), 74HC32 (OR) y 74HC04 (NOT), DIP | 1 de cada una | Taller 4 y lección 5 |
| Temporizador 555, DIP | 2 | Taller 5 y lección 9 |
| Capacitores de 100 nF y 100 µF | 5 de cada uno | Talleres 4 y 5, lección 8 |
| Sensor de humedad de suelo | 1 | Taller 5 |
| Bomba pequeña de 5 V, con manguera | 1 | Taller 5. Primero se prueba todo con un LED |

Para el relé, que viene suelto, hace falta además un **diodo 1N4007** (compren 2). Lo usarán en el taller 5.

## Al final: comunicación y red

| Pieza | Cuántas | Para qué |
|---|---|---|
| ESP32 DevKit, con conector USB | 1 | Taller 8. Es más cómodo que la ESP32-CAM: tiene más pines libres y USB propio |
| Base USB para la ESP32-CAM (ESP32-CAM-MB) | 1 | Proyecto 5, parte avanzada |

## Antes de pagar

1. Miren si ya está en el [inventario](../00-inventario/guia.md) o en el frasco "misterio".
2. Pidan los chips en formato **DIP**: los de patas largas, que entran en la protoboard. Los SMD son diminutos y no sirven para esto.
3. Anoten qué modelo exacto les dieron. Lo van a necesitar para encontrar la hoja de datos.

## Averígüenlo en la mesa

No hay que comprar nada para esto, pero nos ayuda a elegir bien los próximos talleres:

- [ ] El buzzer: ¿suena al conectarlo a 5 V, o solo hace "clic"?
- [ ] La NTC: ¿cuántos ohmios mide a temperatura ambiente? Suele rondar los 10 kΩ.
- [ ] El relé: ¿viene montado en una placa o es solo la caja azul?

> **Para probar el [buzzer](componentes/buzzer.md):** pongan una resistencia de 100 Ω en serie y conéctenlo **solo un instante**. Si es pasivo no va a sonar seguido, y dejarlo conectado puede calentarlo.
