// Las cuentas de las demos, separadas de la cámara y de la pantalla.

export const COLORES = {
  ROJO: "#ff4b3e", VERDE: "#2fd36b", AZUL: "#3b8bff", AMARILLO: "#ffd23f",
  CIAN: "#2fd9e0", MORADO: "#c05cff", BLANCO: "#ffffff", APAGADO: "#3a4a55",
};
export const ANGULO_MIN = 10;
export const ANGULO_MAX = 170;
export const GESTOS = ["piedra", "papel", "tijera"];

export const limitar = (v, min, max) => Math.max(min, Math.min(max, v));

/** Proyecto 2: posición de la cara (0 a 1) -> ángulo del servo, sin temblores. */
export class Seguidor {
  constructor({ giro = 100, suavidad = 0.25, zonaQuieta = 3 } = {}) {
    Object.assign(this, { giro, suavidad, zonaQuieta, suave: 90, angulo: 90, invertir: false });
  }
  actualizar(x) {
    const meta = 90 + (this.invertir ? -1 : 1) * (x - 0.5) * this.giro;
    this.suave += this.suavidad * (meta - this.suave);
    if (Math.abs(this.suave - this.angulo) >= this.zonaQuieta) this.angulo = Math.round(this.suave);
    return this.angulo;
  }
}

/** Proyecto 3: 21 puntos [x, y] -> 42 números. Igual que normalizar() en manos.py. */
export function normalizar(puntos, izquierda = false) {
  const [x0, y0] = puntos[0];
  const p = puntos.map(([x, y]) => [(izquierda ? -1 : 1) * (x - x0), y - y0]);
  const tamano = Math.max(...p.map(([x, y]) => Math.hypot(x, y)));
  return p.flat().map((v) => (tamano > 0 ? v / tamano : v));
}

/** Clasificador por vecinos: busca los ejemplos más parecidos y los deja votar. */
export class Vecinos {
  constructor(k = 5) {
    this.k = k;
    this.ejemplos = [];
  }
  agregar(numeros, gesto, toma) {
    this.ejemplos.push({ numeros, gesto, toma });
  }
  predecir(numeros) {
    if (!this.ejemplos.length) return { gesto: null, seguridad: 0 };
    const cercanos = this.ejemplos
      .map((e) => ({ gesto: e.gesto, d: e.numeros.reduce((s, v, i) => s + (v - numeros[i]) ** 2, 0) }))
      .sort((a, b) => a.d - b.d)
      .slice(0, this.k);
    const { gesto, veces } = masRepetido(cercanos.map((c) => c.gesto));
    return { gesto, seguridad: veces / cercanos.length };
  }
  tomasDe(gesto) {
    return [...new Set(this.ejemplos.filter((e) => e.gesto === gesto).map((e) => e.toma))];
  }
  /** Aparta la última toma de cada gesto, aprende del resto y se examina. */
  examen() {
    if (GESTOS.some((g) => this.tomasDe(g).length < 2)) return null;
    const apartadas = new Set(GESTOS.map((g) => this.tomasDe(g).at(-1)));
    const alumno = new Vecinos(this.k);
    alumno.ejemplos = this.ejemplos.filter((e) => !apartadas.has(e.toma));
    const prueba = this.ejemplos.filter((e) => apartadas.has(e.toma));
    const tabla = Object.fromEntries(GESTOS.map((g) => [g, Object.fromEntries(GESTOS.map((h) => [h, 0]))]));
    let bien = 0;
    for (const e of prueba) {
      const { gesto } = alumno.predecir(e.numeros);
      tabla[e.gesto][gesto]++;
      if (gesto === e.gesto) bien++;
    }
    return { aciertos: bien / prueba.length, total: prueba.length, tabla };
  }
}

function masRepetido(lista) {
  const cuenta = new Map();
  for (const g of lista) cuenta.set(g, (cuenta.get(g) ?? 0) + 1);
  let mejor = { gesto: null, veces: 0 };
  for (const [gesto, veces] of cuenta) if (veces > mejor.veces) mejor = { gesto, veces };
  return mejor;
}

/** La jugada es lo que más se vio; null si no hay una mayoría clara. */
export function votar(lecturas, minimo = 5) {
  if (lecturas.length < minimo) return null;
  const { gesto, veces } = masRepetido(lecturas);
  return veces > lecturas.length / 2 ? gesto : null;
}

const GANA_A = { piedra: "tijera", papel: "piedra", tijera: "papel" };
export function quienGana(persona, robot) {
  if (persona === robot) return "empate";
  return GANA_A[persona] === robot ? "persona" : "robot";
}

// Las mismas órdenes que entiende robot_base.ino.
export const orden = {
  servo: (a) => `SERVO ${Math.round(limitar(a, ANGULO_MIN, ANGULO_MAX))}`,
  color: (c) => {
    if (!Object.hasOwn(COLORES, c)) throw new Error(`No conozco el color ${c}`);
    return `COLOR ${c}`;
  },
  nota: (f, ms) => `NOTA ${Math.round(limitar(f, 100, 5000))} ${Math.round(limitar(ms, 1, 2000))}`,
};
