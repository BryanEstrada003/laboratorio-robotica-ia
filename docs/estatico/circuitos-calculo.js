// Cuentas y reglas de los simuladores, sin pantalla.

/** Ley de Ohm y Kirchhoff para resistencias en serie o en paralelo. Voltios, ohmios y amperios. */
export function resolver(voltaje, resistencias, modo) {
  let partes, total, equivalente;
  if (modo === "serie") {
    equivalente = resistencias.reduce((s, r) => s + r, 0);
    total = voltaje / equivalente;
    partes = resistencias.map((r) => ({ r, i: total, v: total * r }));
  } else {
    partes = resistencias.map((r) => ({ r, v: voltaje, i: voltaje / r }));
    total = partes.reduce((s, p) => s + p.i, 0);
    equivalente = 1 / resistencias.reduce((s, r) => s + 1 / r, 0);
  }
  for (const p of partes) p.p = p.v * p.i;
  return { partes, total, equivalente };
}

/** Las mismas reglas que alarma_ventana.ino. */
export const TIEMPOS = { salida: 10, aviso: 5, sirena: 180 };

export const inicial = () => ({ estado: "DESARMADA", abierta: false, t: 0, mensaje: "" });

const ir = (a, estado) => ({ ...a, estado, t: 0, mensaje: "" });

export function alarma(a, evento, segundos = 0) {
  if (evento === "ventana") {
    const b = { ...a, abierta: !a.abierta, mensaje: "" };
    return b.estado === "ARMADA" && b.abierta ? ir(b, "AVISO") : b;
  }
  if (evento === "largo") return a.estado === "DESARMADA" ? a : ir(a, "DESARMADA");
  if (evento === "corto") {
    if (a.estado !== "DESARMADA") return a;
    return a.abierta ? { ...a, mensaje: "Cierra la ventana primero" } : ir(a, "SALIENDO");
  }
  if (evento === "tiempo") {
    const b = { ...a, t: a.t + segundos };
    if (b.estado === "SALIENDO" && b.t >= TIEMPOS.salida) return ir(b, b.abierta ? "AVISO" : "ARMADA");
    if (b.estado === "AVISO" && b.t >= TIEMPOS.aviso) return ir(b, "SONANDO");
    return b;
  }
  return a;
}

/** Lo que puede pedir un problema: el escalón mínimo que lo resuelve y por qué. */
export const REQUISITOS = {
  avisar: [1, "Encender una luz cuando algo se cierra solo pide un interruptor."],
  medir: [2, "Luz, calor o humedad cambian poco a poco: hace falta un sensor, y un transistor para que mueva algo."],
  limite: [3, "Para reaccionar en un punto exacto y ajustable hay que comparar contra un límite."],
  combinar: [4, "Juntar varias condiciones de sí o no es trabajo de las compuertas."],
  esperar: [5, "Un tiempo fijo lo da un temporizador 555."],
  cambiar: [6, "Si las reglas cambian o hay que contar, conviene cambiar un programa y no los cables."],
  numeros: [6, "Mostrar números o mover un servo pide un microcontrolador."],
  repartir: [7, "Dos placas que se reparten el trabajo necesitan ponerse de acuerdo: comunicación."],
  lejos: [8, "Verlo desde el celular pide red: un ESP32 ya trae WiFi."],
};

export function escalon(pedidos) {
  const elegidos = Object.keys(REQUISITOS).filter((k) => pedidos.includes(k));
  if (!elegidos.length) return { nivel: 0, porque: "Si no hay que medir ni avisar, quizá no haga falta electrónica.", nota: "" };
  const [nivel, porque] = elegidos.map((k) => REQUISITOS[k]).reduce((a, b) => (b[0] > a[0] ? b : a));
  const chips = ["limite", "combinar", "esperar"].filter((k) => elegidos.includes(k)).length;
  const nota = nivel < 6 && chips === 3
    ? "Se puede sin programar, pero ya son tres chips distintos. Comparen piezas y cables con un solo Arduino: puede salir más simple."
    : nivel >= 6 ? "Subir de escalón no borra los de abajo: el sensor, el transistor y las resistencias siguen haciendo falta." : "";
  return { nivel, porque, nota };
}

/** Comparador: se enciende al llegar al límite y se apaga recién al bajar "histeresis" grados. */
export function comparador(temperatura, limite, histeresis, encendido) {
  if (temperatura >= limite) return true;
  return temperatura < limite - histeresis ? false : histeresis > 0 && encendido;
}

/** Sube y baja despacio alrededor del límite, con el temblor normal de una medición real. */
export function paseo(limite, puntos = 160) {
  return Array.from({ length: puntos }, (_, i) => {
    const suave = limite - 4 + 7 * Math.sin((Math.PI * i) / (puntos - 1));
    return suave + 0.35 * Math.sin(i * 2.1) + 0.25 * Math.sin(i * 3.7 + 1);
  });
}

/** Estado del LED en cada punto y cuántas veces cambió. */
export function seguir(temperaturas, limite, histeresis) {
  let encendido = false, cambios = 0;
  const estados = temperaturas.map((t) => {
    const nuevo = comparador(t, limite, histeresis, encendido);
    if (nuevo !== encendido) cambios++;
    return (encendido = nuevo);
  });
  return { estados, cambios };
}

// --- Cuentas de las fichas de componentes ---

/** Bandas de una resistencia: dos cifras y cuántos ceros. */
export function bandas(ohmios) {
  let ceros = 0, v = Math.round(ohmios);
  while (v >= 100) { v = Math.floor(v / 10); ceros++; }
  return [Math.floor(v / 10), v % 10, ceros];
}

/** Lo que lee analogRead() con 5 V de referencia. */
export const lectura = (voltios) => Math.max(0, Math.min(1023, Math.round((voltios / 5) * 1023)));

/** Voltaje entre dos resistencias puestas de 5 V a GND. */
export const divisor = (arriba, abajo, fuente = 5) => (fuente * abajo) / (arriba + abajo);

/** Corriente de un LED rojo (2 V) a 5 V. Sin resistencia, nada la limita. */
export const corrienteLed = (ohmios) => (ohmios > 0 ? 3 / ohmios : Infinity);

/** LDR GL5528, según su hoja de datos: unos 14 kΩ a 10 lux, gamma 0.7 y 1 MΩ a oscuras. */
export const ldr = (lux) => Math.min(1e6, 14000 * (lux / 10) ** -0.7);

/** NTC de 10 kΩ a 25 °C y B = 3950, la más común. */
export const ntc = (grados) => 10000 * Math.exp(3950 * (1 / (grados + 273.15) - 1 / 298.15));

/** Transistor con ganancia 100 que enciende un LED con 330 Ω. Corrientes en mA. */
export function transistor(base, ganancia = 100, maximo = 8.5) {
  const colector = Math.min(base * ganancia, maximo);
  return { colector, modo: base <= 0 ? "corte" : colector < maximo ? "activo" : "saturado" };
}

/** Duración del pulso de un servo, en milisegundos. */
export const pulso = (angulo) => 1 + Math.max(0, Math.min(180, angulo)) / 180;

/** Lo que lee un pin con un botón hacia GND. Sin pull-up y suelto, nadie decide. */
export const pinBoton = (pullup, apretado) => (apretado ? "LOW" : pullup ? "HIGH" : "?");

export const buzzer = (tipo, senal) => ({
  "activo fija": "suena", "activo tone": "raro", "pasivo fija": "clic", "pasivo tone": "nota",
})[`${tipo} ${senal}`];

/** Voltaje de un capacitor que se carga desde 0 a través de una resistencia. */
export const carga = (segundos, ohmios, faradios, fuente = 5) => fuente * (1 - Math.exp(-segundos / (ohmios * faradios)));

/** Compuertas: Y, O y NO. */
export const compuerta = (tipo, a, b) => (tipo === "y" ? a && b : tipo === "o" ? a || b : !a);

/** 555 como parpadeo (astable): veces por segundo, según la hoja de datos. */
export const parpadeo555 = (r1, r2, faradios) => 1.44 / ((r1 + 2 * r2) * faradios);

/** Semáforo: después de n pulsos, el contador vale B A y de ahí sale la luz. */
export const semaforo = (pulsos) => {
  const a = pulsos % 2, b = Math.floor(pulsos / 2) % 2;
  return { a, b, luz: !b ? "verde" : a ? "rojo" : "amarillo" };
};
