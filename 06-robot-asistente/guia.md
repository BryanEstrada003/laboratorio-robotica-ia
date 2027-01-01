# 6. Robot asistente y mini LLM

**Meta:** escribirle al robot "ponte azul y saluda" y que lo haga.
**Nuevo:** qué es un LLM, por qué se equivoca y cómo ponerle límites.

Usa el robot del proyecto 2, sin cambios: si lo desarmaron, sigan [su armado paso a paso](../02-robot-que-te-sigue/guia.md).

## ¿Necesito IA para esto?

Hagan su apuesta antes de mirar.

```respuesta
**Para órdenes fijas, no.** "Ponte azul" se resuelve buscando palabras: es más rápido y nunca inventa.

**Para hablar como uno quiera, sí.** Hay mil maneras de pedir lo mismo y no se pueden escribir todas. Este proyecto prueba los dos caminos, para que vean dónde se corta cada uno.
```

## Parte A: primero sin IA

```bash
uv run python 06-robot-asistente/asistente.py --reglas --simulado
uv run python 06-robot-asistente/asistente.py --reglas
```

Prueben "ponte azul y saluda". Funciona, porque busca palabras. Ahora prueben "ponte del color del cielo" o "**no** te pongas rojo". ¿Qué pasa?

## Parte B: con un LLM en su PC

Corre en la computadora, sin enviar nada a internet. Usamos llama.cpp porque ocupa mucho menos que otras opciones: unos **1.1 GB en total**, contando el modelo.

1. En las [versiones de llama.cpp](https://github.com/ggml-org/llama.cpp/releases) descarga el archivo que termina en `bin-ubuntu-x64.tar.gz` (unos 23 MB) y descomprímelo.
2. Descarga `qwen2.5-1.5b-instruct-q4_k_m.gguf` (1 GB) desde [Qwen en Hugging Face](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF).
3. En una terminal, dentro de la carpeta descomprimida:
   ```bash
   ./llama-server -m /ruta/a/qwen2.5-1.5b-instruct-q4_k_m.gguf --host 127.0.0.1 --port 8080 -c 2048
   ```
4. En otra terminal, desde esta carpeta:
   ```bash
   uv run python 06-robot-asistente/asistente.py --simulado
   uv run python 06-robot-asistente/asistente.py
   ```

Es un modelo pequeño: a veces entenderá mal. Eso también es parte del experimento.

### La idea más importante

**El LLM propone, nuestro código decide.** El LLM puede responder cualquier cosa, pero `validar()` solo deja pasar acciones de una lista fija. Si inventa `{"tipo": "motor"}`, verán `[rechazada]`.

| Frase | Reglas | LLM |
|---|---|---|
| Ponte azul y saluda | | |
| Ponte del color del cielo | | |
| No te pongas rojo | | |
| Estoy triste, anímame | | |
| Lava los platos | | |
| Gira 500 grados | | |

## Parte C: un LLM dentro de la ESP32-CAM

Un modelo de **260 mil parámetros** que inventa cuentos cortos **en inglés**. No conversa ni entiende órdenes. Un artículo midió [unos 11 tokens por segundo](https://circuitdigest.com/articles/running-260K-tiny-llm-on-esp32) en una ESP32-CAM.

1. Descarga el [proyecto de Circuit Digest](https://github.com/Circuit-Digest/ESP32-Tiny-LLM) (licencia MIT).
2. Crea una carpeta `Tiny_Llamas` con `Tiny_Llamas.ino` y el `run.c` principal (el otro `run.c` es para placas sin PSRAM).
3. Dentro, crea `data` y pon ahí `stories260K.bin` y `tok512.bin`.
4. En el Arduino IDE: placa *AI Thinker ESP32-CAM* y *Partition Scheme > **No OTA (2MB APP/2MB SPIFFS)***. La opción por defecto no sirve: deja menos de 1 MB y el modelo pesa 1.05 MB.
5. Sube los datos con el complemento [arduino-littlefs-upload](https://github.com/earlephilhower/arduino-littlefs-upload/releases), con el Monitor Serie cerrado, y después el programa.
6. En el Monitor Serie (115200) escribe un comienzo: `One day, a robot`

**Experimento:** en `Tiny_Llamas.ino`, el `0.8f` de `run_llama(...)` es la **temperatura**. Prueben 0.1 y 1.3 con el mismo comienzo. ¿Cuál es más repetitivo y cuál más loco?

**Juego sin computadora:** uno dice "Había una vez" y cada quien agrega **una sola palabra**. Así escribe un LLM: elige la siguiente palabra (o pedacito, llamado *token*) una y otra vez. ¿Sabe lo que dice o solo suena bien?

## Demo familiar

1. Cada quien presenta 2 proyectos en 3 minutos: qué hace, cómo aprendió y **dónde falla**.
2. La familia prueba la varita y el torneo.
3. Muestren su mejor error de la bitácora.

Hagan un ensayo el día anterior y graben un video de respaldo.

## ¿Cómo sé que funciona?

- [ ] Cumple 10 órdenes válidas.
- [ ] Rechaza 5 órdenes imposibles.

## Si algo falla

| Pasa esto | Revisen |
|---|---|
| "El LLM no respondió" | La otra terminal debe seguir abierta con `llama-server` |
| Muy lento | Cierren programas, o usen un modelo más pequeño |
| "LittleFS Mount Failed" | Partición equivocada o faltó subir la carpeta `data` |

## Lean en el libro

Nuestros libros no explican los modelos de lenguaje (LLM). Sí ayudan con dos decisiones de este proyecto.

**Para Mentor, en inglés:** Warden, P. y Situnayake, D. (2020). *TinyML*. O'Reilly. Usa otra placa: lean las ideas, no copien el código.

| Páginas | Busquen | Pregunta para responder al leer |
|---|---|---|
| 394 y 395 | ¿Microcontrolador o un aparato más grande? | ¿Por qué recomienda probar primero la idea en una computadora? Comparen las partes B y C. |
| 453 y 454 | Privacidad y diseño (*Privacy*) | Si agregan voz, ¿qué datos recogerían y cuáles necesitan de verdad? |


## Retos

- **Explorador:** inventa 10 frases para confundir al robot.
- **Constructor:** agrega un gesto nuevo en `GESTOS` y en `hacer()`.
- **Mentor:** añade voz a texto local, o mide qué porcentaje de 30 frases entiende el LLM frente a las reglas.
