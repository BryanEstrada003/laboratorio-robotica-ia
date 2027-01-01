# ESP32-CAM

Tiene cámara, WiFi y un procesador mucho más rápido que el del UNO. Puede correr una IA pequeña.

```ficha
esp32cam
```

## Cómo se conecta

Aliméntenla con 5 V estables. Para hablar con el UNO: su U0T al pin 0 y los GND unidos.

**El error más común:** unir el pin 1 (TX) del UNO a la ESP32-CAM: son 5 V y ella aguanta 3.3 V.

## Pruébenlo

Sin su base USB (**ESP32-CAM-MB**, está en [compras](../compras.md)) no hay una forma sencilla de cargarle un programa. Este es el cableado con el que trabaja; la prueba completa es la del [proyecto 5](../../05-reciclaje/guia.md).

```circuito
p-esp32cam
```

- **Si funciona:** con su base y el programa de la cámara, se ve la imagen en el navegador.
- **Si no:** revisen la fuente: con poca corriente se reinicia sola.
