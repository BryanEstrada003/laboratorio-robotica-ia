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
