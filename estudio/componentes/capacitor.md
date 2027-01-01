# Capacitor

Es como un vaso pequeño de electricidad: se llena poco a poco y después se vacía.

```ficha
capacitor
```

## Véanlo funcionar

```pieza
capacitor
```

## Cómo se conecta

El **cerámico** de 100 nF va pegado a cada chip, entre su alimentación y GND, para que no lo alteren los pequeños bajones de voltaje. El **electrolítico** tiene polaridad: la franja y la pata corta van al −.

**El error más común:** poner el electrolítico al revés. Puede hincharse o reventar.

## ¿Está buena?

Con el multímetro en ohmios, sobre un electrolítico descargado, el número sube solo mientras se carga. Si marca 0 fijo, está en corto. Los de 100 nF cargan tan rápido que así no se nota.

## Pruébenlo

El electrolítico tiene polaridad: la franja al −.

```circuito
p-capacitor
```

- **Si funciona:** el LED da un destello que se apaga poco a poco.
- **Si no:** si no brilla nada, revisen la franja y el LED. Si brilla muy débil, mírenlo con poca luz.
