# 0. Inventario: ¿qué tenemos?

La factura dice "kit starter Arduino R3", pero no qué trae. Hoy lo averiguan.

## Pasos

1. Saquen todo sobre una mesa clara y agrupen lo que se parece.
2. Tomen **una foto general** y otra de cada módulo por los dos lados: casi siempre tienen el nombre impreso.
3. Marquen la tabla.
4. Separen lo que no reconozcan en un frasco "misterio".

## Lo que necesitan los proyectos

Toquen una pieza para ver qué hace, cómo se conecta y cómo saber si funciona.

| Pieza | Cantidad | Proyectos | ¿Tenemos? |
|---|---|---|---|
| Arduino UNO y cable USB | 1 | 1 al 6 |Sí, como 4 placas; revisar cables USB |
| Protoboard y jumpers | 1 | 1 al 6 |Sí, varios tipos |
| LED RGB de cátodo común | 1 | 1 al 6 |Sí; revisar que sea de cátodo común |
| Resistencias de 330 Ω (naranja-naranja-café) | 3 | 1 al 6 |Sí |
| Buzzer | 1 | 1 al 6 |Sí, 2 |
| Botón | 1 | 1 |Sí, 5 |
| Servomotor pequeño (SG90) | 1 | 2 al 6 |Sí, 4 |
| Joystick | 1 | 4 |Sí, 3 |
| ESP32-CAM y su base USB | 1 | 5 y 6 |ESP32-CAM sí; falta la base |
| Cartón, cinta, papel aluminio, sorbetes | | todos | |

## Módulos que tal vez trae el kit

| Cómo se ve | Qué es | Para qué serviría |
|---|---|---|
| Dos "ojos" metálicos redondos | Ultrasonido HC-SR04 | Medir distancia |
| Cúpula blanca de plástico | PIR HC-SR501 | Detectar personas que se mueven |
| Cajita azul o blanca con rejilla | DHT11 | Temperatura y humedad |
| Tubito de vidrio con dos láminas | Sensor magnético (reed) | Reemplaza el aluminio en la alarma |
| Placa con un chip pequeño, dice MPU6050 | Acelerómetro | Una varita mágica de verdad |
| Placa azul grande con tarjeta y llavero | RFID RC522 | Abrir una caja fuerte con tarjeta |
| Pantalla verde o azul de 2 líneas | LCD 16x2 | Mostrar mensajes y marcadores |
| Teclado de 4x4 | Teclado | Clave para la alarma |
| Caja azul con tornillos | Relé | **Guardar.** No conectar a la pared |

## ¿La ESP32-CAM tiene USB?

- **Con base que tiene conector USB (ESP32-CAM-MB):** se conecta directo.
- **Sin base:** hace falta un adaptador USB-serie, y unir GPIO0 con GND solo al cargar el programa. Conseguir la base es mucho más cómodo.

## ¿Terminamos?

- [ ] Cada pieza de la primera tabla está marcada.
- [ ] Hay fotos de todos los módulos. Con ellas se pueden elegir más proyectos.
- [ ] El LED "L" del Arduino parpadea al cargar *Archivo > Ejemplos > 01.Basics > Blink*.
