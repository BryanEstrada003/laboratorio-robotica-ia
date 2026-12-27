# 3. Piedra, papel o tijera contra el robot

**Meta:** entrenar su propia IA y jugar contra ella.
**Nuevo:** crear datos, entrenar y tomarle un examen justo.

## Preparación

El mismo robot del proyecto 2. En un cartón, dibujen un tablero en semicírculo y peguen una flecha al servo: **piedra a 30°, papel a 90° y tijera a 150°**.

## Paso 1: crear los datos

```bash
uv run python 03-piedra-papel-tijera/capturar.py --persona ana
```

Mantengan **1** (piedra), **2** (papel) o **3** (tijera) mientras mueven un poco la mano. Suelten, cambien de posición y repitan: **mínimo 6 tomas de cada gesto por persona**. Usen apodos.

No se guardan fotos, solo 21 puntos de la mano. El programa les resta la posición y el tamaño: así da igual si la mano está cerca o lejos.

## Paso 2: entrenar y examinar

```bash
uv run python 03-piedra-papel-tijera/entrenar.py
uv run python 03-piedra-papel-tijera/entrenar.py --probar-con ana
```

El segundo comando entrena **sin** Ana y la usa como examen.

| Examen | Aciertos |
|---|---|
| Normal | |
| Probando con ____ | |
| Probando con ____ | |

**Conversen:** si baja con alguien, ¿la mano está "mal" o faltaban datos? Eso es el **sesgo**: la IA solo conoce lo que le mostramos.

¿Por qué el examen usa tomas enteras que la IA no vio? Porque dos imágenes seguidas son casi iguales: sería copiar en la prueba.

## Paso 3: jugar

```bash
uv run python 03-piedra-papel-tijera/jugar.py --simulado
uv run python 03-piedra-papel-tijera/jugar.py
```

**ESPACIO** empieza y **Q** sale. El robot elige **antes** de ver tu mano. Búsquenlo en el código para comprobarlo.

## ¿Cómo sé que funciona?

- [ ] La IA pasó el examen con una persona que no vio al entrenar.
- [ ] Acierta al menos 8 de 10 intentos de cada gesto.
- [ ] Jugamos un torneo completo contra el robot.

Hagan 10 intentos de cada gesto y anoten:

| Hice | Dijo piedra | Dijo papel | Dijo tijera | No supo |
|---|---|---|---|---|
| Piedra | | | | |
| Papel | | | | |
| Tijera | | | | |

Es una **matriz de confusión**, igual a la que imprime `entrenar.py`.

## Si algo falla

| Pasa esto | Prueben |
|---|---|
| "Graba más tomas" | Suelten la tecla más de 1 segundo entre tomas |
| Confunde dos gestos | Más datos de esos dos, con la mano girada |
| "No vi bien tu mano" | Más luz y la mano completa en la imagen |

## Retos

- **Explorador:** organiza un torneo familiar y lleva la tabla.
- **Constructor:** haz que el robot festeje distinto si gana o pierde.
- **Mentor:** crea un modo tramposo que gane siempre. Después, uno que *prediga* la próxima jugada según el historial: ¿supera al azar en 50 rondas?
