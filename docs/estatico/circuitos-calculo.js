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
