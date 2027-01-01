# 2. Robot que te sigue

**Meta:** la cabeza del robot gira hacia tu cara.
**Nuevo:** la PC y el Arduino conversan; una imagen se convierte en un ángulo.

## ¿Necesito IA para esto?

Hagan su apuesta antes de mirar.

```respuesta
**Para encontrar la cara, sí. Para girar, no.**

Intenten escribir la regla: "hay una cara si…". ¿Si hay dos ojos? ¿Y con lentes, de perfil o con poca luz? Ustedes reconocen una cara en un parpadeo, pero no pueden explicar la regla. Ahí la IA ayuda.

En cambio, girar la cabeza es una cuenta: más a la derecha, más ángulo. Para eso alcanza una fórmula.

**La regla:** si pueden escribirla, prográmenla. Si la reconocen de inmediato pero no saben explicarla, prueben con IA. (Idea de *TinyML*, de Warden y Situnayake, 2020, p. 395; en inglés, para Mentor.)
```

## El cuerpo (sirve para los proyectos 2, 3, 5 y 6)

Reutilicen la cabeza de robot del curso (semana 4 de *Robótica con movimiento*).

| Pieza | Va a |
|---|---|
| [Servo](../estudio/componentes/servo.md), cable amarillo o naranja | Pin 7 |
| Servo, cable rojo | 5 V |
| Servo, cable café | GND del Arduino |
| [Buzzer](../estudio/componentes/buzzer.md) (+) / (−) | Pin 6 / GND |
| [RGB](../estudio/componentes/rgb.md) rojo, verde, azul (cada uno con 330 Ω) | Pines 11, 10, 9 |
| RGB, pata larga | GND |

## Armado paso a paso

Los números del dibujo son los pasos.

```piezas
02-robot
```

```circuito
02-robot
```

## Pasos

1. Suban `comun/robot_base/robot_base.ino` al [Arduino](../estudio/componentes/arduino.md).
2. **Sean ustedes el cerebro.** En el Monitor Serie (115200, *Nueva línea*) escriban:
   ```
   COLOR AZUL
   SERVO 40
   NOTA 440 300
   ```
   El Arduino responde `OK` o `ERROR`. Prueben `SERVO 500`: ¿por qué lo rechaza?
3. **Cierren el Monitor Serie** (solo un programa puede usar el puerto) y prueben desde Python:
   ```bash
   uv run python comun/robot.py
   ```
4. Primero sin robot y luego con él:
   ```bash
   uv run python 02-robot-que-te-sigue/seguir_cara.py --simulado
   uv run python 02-robot-que-te-sigue/seguir_cara.py
   ```
   Si gira al lado contrario, agreguen `--invertir`. Se sale con **Q**.

La cámara queda **fija** junto al robot, no montada sobre la cabeza.

## Cómo funciona

1. Una red neuronal dibuja una caja alrededor de la cara.
2. El centro de la caja es un número: 0 es la izquierda y 1 la derecha.
3. `ángulo = 90 + (x − 0.5) × 100`
4. Suavizamos: el robot avanza solo una parte del camino cada vez.

**Detectar no es reconocer:** sabe que hay una cara, no de quién es. No guarda imágenes.

## Experimento

| `SUAVIDAD` | ¿Tiembla? | ¿Llega tarde? |
|---|---|---|
| 0.05 | | |
| 0.25 | | |
| 1 | | |

## ¿Cómo sé que funciona?

- [ ] Sigue una cara de lado a lado sin temblar.
- [ ] Ojos verdes al centro, azules a los lados y rojos si no hay nadie.
- [ ] Prueben con gorra, con lentes, de perfil y con poca luz. ¿Dónde falla? Anótenlo.

## Si algo falla

| Pasa esto | Revisen |
|---|---|
| "No puedo abrir el puerto" | Cierren el Monitor Serie |
| "No responde LISTO" | Falta subir `robot_base.ino` |
| El Arduino se reinicia al mover el servo | El servo pide mucha corriente: prueben otro puerto USB, o una fuente de 5 V solo para el servo con los GND unidos |
| No abre la cámara | `--camara 1`, o usen la [ESP32-CAM](../estudio/componentes/esp32cam.md) (abajo) |

## Sin webcam: usar la ESP32-CAM

1. En `comun/camara_wifi`, copien `secretos.ejemplo.h` como `secretos.h` y complétenlo con su WiFi de 2.4 GHz y una clave inventada.
2. Suban `camara_wifi.ino` con la placa *AI Thinker ESP32-CAM* (instalación en la [guía 5](../05-reciclaje/guia.md)).
3. Copien la dirección que aparece en el Monitor Serie:
   ```bash
   uv run python 02-robot-que-te-sigue/seguir_cara.py --camara "http://192.168.1.50/foto.jpg?clave=LA_TUYA"
   ```

Irá más lento que una webcam. Quien esté en su WiFi y sepa la clave puede ver la cámara: desconéctenla al terminar.

## Lean en el libro

Torrente, Ó. (2013). *Arduino. Curso práctico de formación*.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 178 y 179 | Recibir datos por el puerto serie | Antes de leer una orden, ¿qué pregunta el programa con `Serial.available()`? |
| 277 a 279 | Los servomotores | ¿Cuánto dura el pulso que deja el eje en 90°? ¿Cuándo recomienda una fuente aparte? |
| 283 y 284 | La librería Servo | ¿En qué se diferencian `write()` y `writeMicroseconds()`? |

**Para Mentor, en inglés:** Warden, P. y Situnayake, D. (2020). *TinyML*. O'Reilly. Usa otra placa: lean las ideas, no copien el código.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 221 y 222 | Detectar personas con una cámara | ¿Qué ventaja tiene para la privacidad que la imagen no salga del aparato? |


## Retos

- **Explorador:** dale personalidad al robot: orejas, cejas, antenas.
- **Constructor:** haz que salude con un sonido cuando aparece alguien, pero solo una vez.
- **Mentor:** monta la cámara sobre la cabeza. Ahora el ángulo se *corrige* en lugar de calcularse: es un control en lazo cerrado. ¿Qué pasa si corriges demasiado?
