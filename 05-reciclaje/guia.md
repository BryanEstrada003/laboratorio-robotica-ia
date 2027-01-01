# 5. Clasificador de reciclaje

**Meta:** la cámara reconoce tapa, papel o vacío y una compuerta manda cada objeto a su caja.
**Nuevo:** redes neuronales para imágenes y pasar la IA de la PC a una placa.

## ¿Necesito IA para esto?

Hagan su apuesta antes de mirar.

```respuesta
**Con una cámara, sí.** ¿Cómo escribirían la regla de "papel arrugado"? Cada vez se ve distinto, pero ustedes lo reconocen en un parpadeo.

Pero cambien la pregunta: si solo quisieran separar **metal** de papel, alcanzaría con ver si deja pasar la corriente, como el aluminio de la alarma. Antes de usar IA, busquen si hay algo más simple que medir.
```

## Preparación

El [robot del proyecto 2](../02-robot-que-te-sigue/guia.md), con una rampa de cartón y el servo moviendo una compuerta: **tapa a 40°, reposo a 90° y papel a 140°**. La cámara mira desde arriba, fija, siempre al mismo lugar.

## Paso 1: tomar fotos

```bash
uv run python 05-reciclaje/capturar.py
```

**1** papel, **2** tapa, **3** vacío. Unas 25 fotos de cada uno por sesión y **al menos 3 sesiones** (cerrar y volver a ejecutar) cambiando luz, fondo y objetos. Solo objetos: nada de caras ni manos.

**Miren sus datos antes de entrenar.** Abran la carpeta `05-reciclaje/datos` y pasen las fotos una por una. Borren las movidas, las vacías que dicen "tapa" y las que tienen una mano. ¿Todas las tapas son rojas? Entonces la IA puede aprender "rojo" en vez de "tapa".

## Paso 2: entrenar

```bash
uv run python 05-reciclaje/entrenar.py
```

Se llama **transferencia de aprendizaje**: MobileNet ya sabe ver formas y texturas; ustedes solo le enseñan las tres categorías. Es como enseñarle un juego nuevo a alguien que ya sabe leer.

El examen se hace con sesiones completas que no vio.

## Paso 3: clasificar

```bash
uv run python 05-reciclaje/clasificar.py --simulado
uv run python 05-reciclaje/clasificar.py
```

Si está poco segura, **no hace nada**. Una buena IA también sabe decir "no sé".

**Intenten engañarla:** una tapa blanca, papel arrugado, un juguete. Anoten qué la confunde.

## Paso 4 (avanzado): la IA dentro de la ESP32-CAM

Lo dirige quien tenga el rol de Mentor. Antes, miren la ficha de la [ESP32-CAM](../estudio/componentes/esp32cam.md).

**Preparar el Arduino IDE** (libera varios GB antes):
1. *Preferencias > URL adicionales:* `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
2. *Gestor de placas:* instala **esp32 by Espressif, versión 2.0.17**. Con la 3.x hay [errores reportados](https://forum.edgeimpulse.com/t/fix-for-compilation-error-when-using-arduino-esp32-core-v3-x/12220) al compilar modelos de Edge Impulse.
3. Placa: *AI Thinker ESP32-CAM*.

**Entrenar en [Edge Impulse](https://edgeimpulse.com):**
1. La cuenta [exige 18 años](https://edgeimpulse.com/legal/terms-of-service): debe ser de un adulto. Llamen `reciclaje` al proyecto y déjenlo privado.
2. Suban las fotos de `05-reciclaje/datos` con *Infer from filename*: la etiqueta es la parte anterior al primer punto.
3. Impulso: imagen de **96x96**, bloque *Image* y *Transfer Learning (Images)* con un MobileNet de los más pequeños.
4. Revisen la memoria estimada y la precisión del modelo **int8**. Eso es **cuantizar**: guardar los números con menos detalle para que quepan.
5. *Deployment > Arduino library*, y en el IDE: *Programa > Incluir biblioteca > Añadir .ZIP*.

**Cargar y conectar:**
1. Suban `reciclaje_esp32cam.ino`. Si su proyecto tiene otro nombre, cambien el primer `#include`.
2. Prueben en el Monitor Serie (115200): debe escribir `SERVO 40`, `COLOR AZUL`...
3. Con todo desconectado, unan las placas:

| ESP32-CAM | Va a |
|---|---|
| U0T (GPIO1) | Pin 0 (RX) del UNO |
| GND | GND del UNO |
| 5V | Fuente de 5 V estable (ideal, 2 A) |

```circuito
05-esp32cam
```

- La ESP32-CAM envía las mismas órdenes que la PC, así que `robot_base.ino` no cambia.
- **Desconecten el pin 0** cada vez que suban un programa al UNO.
- **Nunca** conecten el pin 1 (TX, 5 V) del UNO a la ESP32-CAM: trabaja a 3.3 V y puede dañarse.
- No alimenten la ESP32-CAM desde el pin de 3.3 V del UNO.

## ¿Cómo sé que funciona?

- [ ] Tenemos fotos de 3 sesiones distintas.
- [ ] La compuerta manda bien al menos 8 de 10 tapas y 8 de 10 papeles.
- [ ] Encontramos un objeto que la confunde y lo anotamos.

| | PC | ESP32-CAM |
|---|---|---|
| Aciertos con 10 tapas | | |
| Aciertos con 10 papeles | | |
| ¿Funciona sin la PC? | No | |

## Si algo falla

| Pasa esto | Prueben |
|---|---|
| Acierta en el examen pero no en vivo | La cámara o la luz cambió: agreguen otra sesión |
| Siempre dice "vacio" | El objeto debe ocupar buena parte del cuadro |
| La ESP32-CAM se reinicia sola | Casi siempre es la alimentación: otro cable o fuente |
| No entra en modo de carga | GPIO0 a GND y presionar RESET (si no usan la base USB) |

## Lean en el libro

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 277 a 279 | Los servomotores | La compuerta empuja objetos: ¿por qué eso cambia cuánta corriente pide el servo? |

**Para Mentor, en inglés:** Warden, P. y Situnayake, D. (2020). *TinyML*. O'Reilly. Usa otra placa: lean las ideas, no copien el código.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 397 y 398 | Miren los datos (*Look at the Data*) | Según el autor, ¿en qué se va más tiempo: en los datos o en el diseño de la red? |
| 404 y 405 | Cuantizar (*Quantization*) | Al guardar los pesos en 8 bits, ¿cuánto se achica el modelo? |


## Retos

- **Explorador:** mejora la rampa para que nada se atasque.
- **Constructor:** cuenta cuántos objetos fueron a cada caja y muéstralo en pantalla.
- **Mentor:** compara la red completa de la PC con la versión int8 de la placa en precisión, tamaño y velocidad.
