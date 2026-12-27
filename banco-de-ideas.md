# Banco de ideas

Para cambiar un proyecto de la ruta o seguir después. Elijan por votación: una idea por persona y dos votos cada quien.

## Fáciles (1 o 2 sesiones)

**1. Simón dice / duelo de reflejos.** *4 LED, 4 botones, buzzer.*
Primer paso: guardar una secuencia al azar en un arreglo y mostrarla. En el duelo, gana quien presiona primero cuando se enciende la luz.

**2. Caja fuerte con clave de joystick.** *Joystick, servo, caja de cartón.*
Primer paso: convertir la palanca en una letra (I, D, A, B) y comparar 4 letras seguidas con la clave. El servo es el pestillo.

## Medias (2 o 3 sesiones)

**3. Instrumento invisible.** *PC con cámara, buzzer.*
La altura de la mano cambia la nota. Primer paso: tomar `DetectorManos` del proyecto 3 y convertir la altura en una nota de la escala con `robot.nota()`.

**4. Contador de sentadillas.** *PC con cámara, buzzer, RGB.*
Primer paso: usar *Pose Landmarker* de MediaPipe y medir el ángulo de la rodilla. Cuenta una al bajar de 100° y volver a subir de 160°.

**5. Semáforo inteligente.** *PC con cámara, LED, autos de juguete.*
Da más tiempo de verde a la calle con más autos. Primer paso: cámara desde arriba y restar la foto de la calle vacía para contar manchas con OpenCV.

**6. Alarma con foto.** *Proyecto 1 y ESP32-CAM.*
Primer paso: que un script de Python lea los estados de la alarma por USB y pida `/foto.jpg` al ver `AVISO`. De noche necesita una luz encendida.

**7. Guardián de mascotas.** *Cámara, PC, buzzer suave.*
Avisa si la mascota sube al sofá. Primer paso: reutilizar el proyecto 5 con las clases `sofa_vacio` y `mascota`. El sonido, bajito: no queremos asustarla.

## Difíciles (un mes)

**8. Brazo de cartón que imita tu mano.** *2 o 3 servos y fuente de 5 V aparte, con los GND unidos.*
Primer paso: un solo servo que siga la distancia entre el pulgar y el índice.

**9. Carrito que sigue un color.** *Comprar chasis, 2 motores, controlador (L298N o similar) y baterías.*
Primer paso: avanzar y girar sin cámara. Luego detectar una pelota por color en HSV. Los motores no van directo a los pines del Arduino.

**10. Su propio mini LLM en español.** *PC con GPU o Google Colab. Nivel Mentor.*
Primer paso: reunir cuentos infantiles cortos en español que se puedan usar libremente y seguir la guía de entrenamiento de [llama2.c](https://github.com/karpathy/llama2.c). Para la ESP32-CAM debe quedar cerca de 260 mil parámetros.

## ¿Y los sensores del kit?

| Si trae... | Se puede hacer |
|---|---|
| Ultrasonido | Sonar con servo que dibuja un radar en la PC |
| DHT11 y LCD | Estación del clima que aprende a predecir la temperatura |
| MPU6050 | Varita de verdad o detector de caídas |
| RFID | Caja fuerte con tarjeta |
| PIR | Luz nocturna automática |
| Sensor de sonido | Encender luces con aplausos |
