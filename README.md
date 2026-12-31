# Laboratorio de robótica + IA

Seis proyectos para aprender en familia o en equipo con un Arduino UNO y una ESP32-CAM.

**Página web con demos:** <https://bryanestrada003.github.io/laboratorio-robotica-ia/>

**La PC es el cerebro, el Arduino es el cuerpo**, y poco a poco metemos parte del cerebro dentro de las placas.

## La ruta (6 semanas)

Dos sesiones fijas de 60-90 minutos por semana y una de colchón, por si algo no sale a la primera.

| Sem. | Proyecto | Sesión A | Sesión B |
|---|---|---|---|
| 1 | [Inventario](00-inventario/guia.md) y [Alarma de ventana](01-alarma-ventana/guia.md) | Identificar piezas y armar el circuito | Código, pruebas e instalación |
| 2 | [Robot que te sigue](02-robot-que-te-sigue/guia.md) | Cuerpo del robot y órdenes a mano | Visión y ajuste |
| 3 | [Piedra, papel o tijera](03-piedra-papel-tijera/guia.md) | Crear los datos y entrenar | Examen, tablero y torneo |
| 4 | [Varita mágica](04-varita-magica/guia.md) | Grabar gestos y entrenar | IA dentro del Arduino |
| 5 | [Clasificador de reciclaje](05-reciclaje/guia.md) | Fotos y modelo en la PC | Compuerta; ESP32-CAM si alcanza |
| 6 | [Robot asistente](06-robot-asistente/guia.md) | Reglas contra LLM | Mini LLM y demo familiar |

¿Quieren cambiar algo? Está el [banco de ideas](banco-de-ideas.md). Copien [la plantilla](bitacora.plantilla.md) como `bitacora.md` y anoten todo ahí.

## Plan de estudio

Cada semana tiene tres pasos, siempre en este orden:

1. **Aprende:** una lección explica la idea, con simulador y práctica.
2. **Practica:** un taller corto la usa en un circuito pequeño, casi siempre sin Arduino.
3. **Construye:** el proyecto de robótica de la semana.

| Sem. | 1. Aprende | 2. Practica | 3. Construye |
|---|---|---|---|
| Antes | [Inventario](00-inventario/guia.md) | [¿Necesito un Arduino para esto?](estudio/escalera.md) | |
| 1 | [Voltaje, corriente y resistencia](estudio/01-ohm/leccion.md) | [La ventana que avisa](estudio/t1-ventana/leccion.md) | [Alarma de ventana](01-alarma-ventana/guia.md) |
| 2 | En preparación | [Luz de noche](estudio/t2-luz-noche/leccion.md) | [Robot que te sigue](02-robot-que-te-sigue/guia.md) |
| 3 | En preparación | [Alarma de incendio en maqueta](estudio/t3-incendio/leccion.md) | [Piedra, papel o tijera](03-piedra-papel-tijera/guia.md) |
| 4 a 6 | En preparación | En preparación | Varita mágica, reciclaje y robot asistente |

Si un paso está en preparación, sigan con el que viene. Lo que falta comprar está en la [lista de compras](estudio/compras.md).

Para agregar una lección: creen `estudio/NN-tema/leccion.md` y pongan la carpeta en `LECCIONES`, en `web/construir.py`. Dentro del texto se pueden usar bloques `piezas`, `circuito` (definidos en `web/circuitos.py`), `simulador`, `respuesta` y `profundizar`.

Para agregar un taller: creen `estudio/tN-tema/leccion.md` y pongan la carpeta en `TALLERES`. Si el circuito no lleva Arduino, en `web/circuitos.py` usen `"fuente": "5v"`. Una sola idea nueva y máximo 6 pasos.

Para agregar un componente: un dibujo en `ICONOS` (`web/dibujos.py`), sus datos en `COMPONENTES` (`web/componentes.py`) y el texto en `estudio/componentes/<pieza>.md`. Las tarjetas y los dibujos de los circuitos lo enlazan solos; en el texto, enlácenlo la primera vez que aparece. "Se usa en" se llena solo.

Pruebas de los dibujos, las fichas y las cuentas:

```bash
python3 web/pruebas/probar_circuitos.py
uv run --group web python web/pruebas/probar_componentes.py
node web/pruebas/probar_calculos.mjs
```

## Roles

| Rol | Qué hace | Nivel sugerido para empezar |
|---|---|---|
| Circuito | Conecta, construye en cartón, revisa antes de encender | Explorador |
| Código | Carga el programa, cambia números, busca errores | Constructor |
| Datos e IA | Ejecuta Python, dirige las pruebas, explica el porqué | Mentor |

Cada guía termina con un reto por nivel: **Explorador** (primeros pasos), **Constructor** (ya cambia código) y **Mentor** (sabe programar y guía al resto).

**Roten en cada proyecto.** Regla de oro: quien sabe la respuesta hace una pregunta antes de decirla.

## Seguridad

1. Solo USB o 5 V. **Nunca** la corriente de la pared.
2. Desconecten el USB antes de mover un cable. Otra persona revisa antes de encender.
3. Si algo se calienta, huele o el Arduino se apaga: desconectar y revisar.
4. La cámara se usa con permiso de quienes aparecen y se desconecta al terminar.
5. No escribir nombres completos ni claves de WiFi en fotos, videos ni archivos que se compartan.

## Preparar la computadora

**Python 3.11 o 3.12**, con [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

Todos los comandos se ejecutan **desde esta carpeta**. Prueba sin Arduino:

```bash
uv run python comun/robot.py --simulado
```

**Arduino IDE 2:** descárgalo de [arduino.cc/en/software](https://www.arduino.cc/en/software). Para el UNO basta con la biblioteca `Servo`.

> **Espacio en disco:** el entorno de Python ocupa unos 700 MB. El paquete de ESP32 (proyecto 5) necesita varios GB libres.

**mBlock:** los manuales lo usan en Windows. Aquí pasamos a C++; la [guía 1](01-alarma-ventana/guia.md) trae una tabla de bloques a código.

## Qué hay en cada carpeta

- `comun/robot_base/`: el programa del Arduino que usan los proyectos 2, 3, 5 y 6.
- `comun/robot.py`, `camara.py`, `modelos.py`: piezas de Python compartidas.
- `comun/camara_wifi/`: convierte la ESP32-CAM en cámara WiFi, por si la PC no tiene webcam.
- `modelos/`: redes ya entrenadas por Google (cara, mano, imagen). Si faltan, se descargan solas.
- `web/` y `docs/`: la página web. Las guías `.md` son la fuente; después de editarlas:
  `uv run --group web python web/construir.py`

## Qué está probado y qué no

- **Probado sin hardware:** la lógica de los programas del UNO en un simulador hecho en C++, y los scripts de Python con cámara, Arduino y LLM simulados.
- **Sin probar:** compilar en el Arduino IDE, los circuitos reales, los dos programas de la ESP32-CAM y un LLM de verdad. Si algo falla al compilar, copien el primer mensaje de error.
- `04-varita-magica/varita/modelo.h` es una demostración con gestos inventados: entrenen el suyo.
