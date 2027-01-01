// "Véanlo funcionar": un control por componente. Las cuentas están en circuitos-calculo.js.
import { bandas, buzzer, carga, comparador, compuerta, parpadeo555, semaforo, corrienteLed, divisor, lectura, ldr, ntc, pinBoton, pulso, transistor } from "./circuitos-calculo.js";

const COLORES = [["negro", "#1a1a1a"], ["café", "#7a4a21"], ["rojo", "#d3342a"], ["naranja", "#ef7d1a"], ["amarillo", "#f2cf1d"],
  ["verde", "#2e9e4f"], ["azul", "#2463c2"], ["violeta", "#8a45b5"], ["gris", "#8b8b8b"], ["blanco", "#ffffff"]];
const ohm = (r) => (r >= 1e6 ? `${+(r / 1e6).toFixed(1)} MΩ` : r >= 1000 ? `${+(r / 1000).toFixed(1)} kΩ` : `${Math.round(r)} Ω`);
const v = (x) => `${x.toFixed(2)} V`;

// Dibujos pequeños: todos en un cuadro de 200 x 90.
const foco = (color, brillo) => `<circle cx="100" cy="45" r="36" class="p-apagado"/><circle cx="100" cy="45" r="36" fill="${color}" opacity="${brillo.toFixed(3)}"/><circle cx="100" cy="45" r="36" class="p-borde"/>`;
const barra = (parte, izquierda, derecha) => `<rect x="10" y="30" width="180" height="26" rx="5" class="p-apagado"/><rect x="10" y="30" width="${(180 * Math.max(0, Math.min(1, parte))).toFixed(1)}" height="26" rx="5" fill="var(--menos)"/><rect x="10" y="30" width="180" height="26" rx="5" class="p-borde"/><text x="10" y="76">${izquierda}</text><text x="190" y="76" text-anchor="end">${derecha}</text>`;

const rango = (texto, min, max, paso, valor, ver = (x) => x) => ({ texto, min, max, paso, valor, ver });
const lista = (texto, opciones, valor) => ({ texto, opciones, valor });
const casilla = (texto, valor = false) => ({ texto, casilla: true, valor });

// Protoboard en miniatura: qué agujeros están unidos.
const GRUPOS = {
  mas: ["Riel +", "Toda la línea roja está unida.", (x, y) => y === 0],
  arriba: ["Una columna de arriba", "Estos 5 agujeros son un solo punto. La columna de al lado es otro.", (x, y) => x === 3 && y >= 1 && y <= 5],
  abajo: ["La misma columna, abajo del canal", "No está unida con la de arriba: el canal las separa. Por eso los chips van montados ahí.", (x, y) => x === 3 && y >= 6 && y <= 10],
  menos: ["Riel −", "Toda la línea azul está unida.", (x, y) => y === 11],
};
const ZONAS = {
  digital: ["Pines 0 a 13", "Leen o entregan solo dos valores: 0 V (LOW) o 5 V (HIGH). Dejen libres el 0 y el 1: los usa el USB.", "digitalWrite(13, HIGH)"],
  pwm: ["Pines con ~ : 3, 5, 6, 9, 10 y 11", "Encienden y apagan tan rápido que un LED parece brillar a medias.", "analogWrite(11, 128)"],
  analogico: ["A0 a A5", "Miden un voltaje de 0 a 5 V y lo convierten en un número de 0 a 1023.", "analogRead(A0)"],
  energia: ["5V, 3.3V y GND", "Dan energía al circuito. GND es el camino de vuelta: todo circuito termina ahí.", "No se programan"],
};
const MEDIR = {
  voltaje: ["Voltaje", "V DC", "Encendido", "Toquen los dos lados de la pieza, sin desarmar nada (en paralelo)."],
  corriente: ["Corriente", "mA DC", "Encendido", "Abran el circuito y háganla pasar por el multímetro (en serie). Nunca entre el + y el −: es un corto."],
  resistencia: ["Resistencia", "Ω", "Apagado", "Saquen la pieza, o al menos una de sus patas, y toquen sus dos lados."],
  continuidad: ["Continuidad", "la del símbolo de sonido", "Apagado", "Toquen dos puntos: si pita, están unidos. Sirve para encontrar cables rotos."],
};
const opciones = (grupo) => Object.entries(grupo).map(([clave, [nombre]]) => [clave, nombre]);

const PIEZAS = {
  resistencia: {
    controles: { r: lista("Valor", [100, 220, 330, 1000, 4700, 10000, 22000, 39000, 100000, 1e6].map((r) => [r, ohm(r)]), 330) },
    pintar: ({ r }) => {
      const b = bandas(+r);
      return [`${b.map((c) => COLORES[c][0]).join(", ")}`, `${b[0]} y ${b[1]}, y después ${b[2]} ${b[2] === 1 ? "cero" : "ceros"}: ${+r} Ω. La dorada solo dice cuánto puede fallar.`,
        `<path d="M5 45h190" class="p-pata"/><rect x="35" y="22" width="130" height="46" rx="18" fill="#d9bd8b" class="p-borde2"/>${b.map((c, i) => `<rect x="${58 + i * 24}" y="22" width="12" height="46" fill="${COLORES[c][1]}"/>`).join("")}<rect x="140" y="22" width="9" height="46" fill="#c9a227"/>`];
    },
  },
  protoboard: {
    controles: { g: lista("Mostrar", opciones(GRUPOS), "arriba") },
    pintar: ({ g }) => {
      let puntos = "";
      for (let y = 0; y < 12; y++) for (let x = 0; x < 16; x++) {
        const alto = 6 + y * 6.6 + (y > 0 ? 3 : 0) + (y > 5 ? 5 : 0) + (y > 10 ? 3 : 0), si = GRUPOS[g][2](x, y);
        puntos += `<circle cx="${25 + x * 10}" cy="${alto.toFixed(1)}" r="${si ? 3 : 1.7}" fill="${si ? (g === "menos" ? "var(--menos)" : "var(--mas)") : "var(--suave)"}"/>`;
      }
      return [GRUPOS[g][0], GRUPOS[g][1], `<rect x="14" y="0" width="172" height="90" rx="4" class="p-borde"/>${puntos}`];
    },
  },
  potenciometro: {
    controles: { p: rango("Giro de la perilla", 0, 100, 1, 50, (x) => `${x} %`) },
    pintar: ({ p }) => { const x = (5 * p) / 100; return [`El centro entrega ${v(x)}`, `analogRead(A0) lee cerca de ${lectura(x)}.`, barra(p / 100, "0 V", "5 V")]; },
  },
  boton: {
    controles: { a: casilla("Botón apretado"), p: casilla("Usar INPUT_PULLUP", true) },
    pintar: ({ a, p }) => {
      const r = pinBoton(p, a);
      return [r === "?" ? "El pin lee… cualquier cosa" : `El pin lee ${r}`,
        r === "?" ? "Suelto y sin pull-up, el cable queda en el aire: el número cambia solo, como una antena."
          : a ? "El botón une el pin con GND: 0 V." : "Una resistencia que ya está dentro del Arduino lo mantiene en 5 V.",
        `<path d="M10 60h60M130 60h60" class="p-pata"/><path d="M66 ${a ? 57 : 38}h68" class="p-linea"/><path d="M100 ${a ? 57 : 38}V${a ? 27 : 12}" class="p-linea"/><circle cx="70" cy="60" r="5"/><circle cx="130" cy="60" r="5"/><text x="10" y="82">pin 4</text><text x="190" y="82" text-anchor="end">GND</text>`];
    },
  },
  ldr: {
    controles: { l: rango("Luz", -1, 3, 0.1, 2, (x) => { const lux = 10 ** x; return lux < 1 ? "casi a oscuras" : lux < 30 ? "luz tenue" : lux < 400 ? "cuarto iluminado" : "junto a la ventana"; }) },
    pintar: ({ l }) => {
      const r = ldr(10 ** l), x = divisor(r, 10000);
      return [`La LDR mide unos ${ohm(r)}`, `Con la LDR arriba y 10 kΩ abajo, a A0 llegan ${v(x)}: lee cerca de ${lectura(x)}. La suya puede dar otros números.`, foco("#ffd23f", (+l + 1) / 4)];
    },
  },
  ntc: {
    controles: { t: rango("Temperatura", 0, 60, 1, 25, (x) => `${x} °C`) },
    pintar: ({ t }) => {
      const r = ntc(+t), x = divisor(r, 4700);
      return [`La NTC mide unos ${ohm(r)}`, `Con 4.7 kΩ hacia GND, como en el taller 3, el voltaje es ${v(x)}. Más calor, más voltaje.`, barra(t / 60, "0 °C", "60 °C")];
    },
  },
  led: {
    controles: { r: lista("Resistencia", [[0, "ninguna"], [100, "100 Ω"], [220, "220 Ω"], [330, "330 Ω"], [1000, "1 kΩ"], [4700, "4.7 kΩ"], [10000, "10 kΩ"]], 330) },
    pintar: ({ r }) => {
      const i = corrienteLed(+r) * 1000;
      if (!Number.isFinite(i)) return ["No lo hagan: se quema", "Sin resistencia, nada frena la corriente.", foco("#4a555c", 1)];
      return [`Pasan ${i.toFixed(1)} mA`, i > 20 ? "Es demasiado para un LED común y para el pin del Arduino." : i > 4 ? "Brilla bien y sin peligro." : "Enciende, pero se ve débil.", foco("#ff4b3e", Math.min(1, Math.sqrt(i / 20)))];
    },
  },
  rgb: {
    controles: { r: rango("Rojo (pin 11)", 0, 255, 1, 255), g: rango("Verde (pin 10)", 0, 255, 1, 120), b: rango("Azul (pin 9)", 0, 255, 1, 0) },
    pintar: ({ r, g, b }) => [`analogWrite: ${r}, ${g}, ${b}`, "0 es apagado y 255 es todo el brillo. ¿Cómo harían un amarillo? ¿Y un blanco?", foco(`rgb(${r} ${g} ${b})`, 1)],
  },
  buzzer: {
    controles: { t: lista("Tipo de buzzer", [["activo", "Activo"], ["pasivo", "Pasivo"]], "pasivo"), s: lista("Qué recibe", [["fija", "5 V fijos"], ["tone", "tone(6, 440)"]], "fija") },
    pintar: ({ t, s }) => {
      const r = buzzer(t, s);
      const ondas = { suena: 3, raro: 2, clic: 0, nota: 3 }[r];
      return [{ suena: "Pita siempre igual", raro: "Suena, pero raro", clic: "Solo hace \"clic\"", nota: "Toca la nota La" }[r],
        { suena: "Trae su propio circuito que lo hace vibrar.", raro: "Ya vibra solo: tone() lo interrumpe y no sale la nota.", clic: "La lámina se movió una vez y se quedó ahí. Desconéctenlo: puede calentarse.", nota: "tone() mueve la lámina 440 veces por segundo." }[r],
        `<circle cx="60" cy="45" r="30" fill="#232a30" class="p-borde2"/><circle cx="60" cy="45" r="7" fill="#8a979e"/>${Array.from({ length: ondas }, (_, i) => `<path d="M${105 + i * 24} ${28 - i * 6}q14 ${17 + i * 6} 0 ${34 + i * 12}" class="p-linea"/>`).join("")}`];
    },
  },
  servo: {
    controles: { a: rango("Ángulo", 0, 180, 5, 90, (x) => `${x}°`) },
    pintar: ({ a }) => [`miservo.write(${a})`, `Recibe un pulso de unos ${pulso(+a).toFixed(2)} ms, 50 veces por segundo. Cada modelo varía un poco.`,
      `<rect x="70" y="52" width="60" height="34" rx="4" fill="#2463c2" class="p-borde2"/><path d="M100 56h44" transform="rotate(${-a} 100 56)" stroke="var(--tinta)" stroke-width="9" stroke-linecap="round"/><circle cx="100" cy="56" r="7" fill="#c4ccd0" class="p-borde2"/>`],
  },
  transistor: {
    controles: { i: rango("Corriente en la base", 0, 0.2, 0.005, 0.04, (x) => `${(+x).toFixed(3)} mA`) },
    pintar: ({ i }) => {
      const { colector, modo } = transistor(+i);
      return [`Por el LED pasan ${colector.toFixed(1)} mA`, { corte: "Cerrado: sin corriente en la base, no pasa nada.", activo: "A medias: pasa unas 100 veces la corriente de la base.", saturado: "Abierto del todo: ahora la que limita es la resistencia del LED." }[modo], foco("#ff4b3e", colector / 8.5)];
    },
  },
  diodo: {
    controles: { s: lista("Cómo está puesto", [["d", "Franja hacia el −"], ["i", "Franja hacia el +"]], "d") },
    pintar: ({ s }) => [s === "d" ? "Pasa la corriente" : "No pasa nada", s === "d" ? "Directa: el LED enciende, un poco menos porque el diodo se queda con 0.7 V." : "Inversa: es como un interruptor abierto.", foco("#ff4b3e", s === "d" ? 0.8 : 0)],
  },
  rele: {
    controles: { a: casilla("Corriente en la bobina") },
    pintar: ({ a }) => [a ? "Clic: COM toca NO" : "COM toca NC", a ? "El imán jala la lámina. Los contactos pueden encender otro circuito." : "Sin corriente, un resorte la mantiene en su sitio.",
      `<path d="M20 60h60" class="p-pata"/><path d="M80 60L150 ${a ? 30 : 66}" class="p-linea"/><circle cx="80" cy="60" r="5"/><circle cx="154" cy="28" r="5"/><circle cx="154" cy="68" r="5"/><text x="166" y="33">NO</text><text x="166" y="74">NC</text><text x="8" y="82">COM</text>`],
  },
  ne555: {
    controles: { r: lista("R2", [[4700, "4.7 kΩ"], [10000, "10 kΩ"], [47000, "47 kΩ"], [100000, "100 kΩ"]], 47000), c: lista("Capacitor", [[1, "1 µF"], [10, "10 µF"], [100, "100 µF"]], 10) },
    pintar: ({ r, c }) => {
      const f = parpadeo555(10000, +r, c * 1e-6);
      return [`${f.toFixed(2)} veces por segundo`, `Con R1 de 10 kΩ. ${f > 25 ? "Tan rápido que se ve encendido fijo." : "Más resistencia o más capacitor: más lento."}`, barra(Math.log10(f * 100) / 4, "lento", "rápido")];
    },
  },
  flipflop: {
    controles: { n: rango("Pulsos del reloj", 0, 8, 1, 0, (x) => x) },
    pintar: ({ n }) => {
      const { a, b, luz } = semaforo(+n);
      return [`B A = ${b} ${a}: luz ${luz}`, "Dos mitades del 74HC74 cuentan los pulsos. Después de 3 vuelve a 0.", foco({ verde: "#2fd36b", amarillo: "#ffd43b", rojo: "#ff4b3e" }[luz], 1)];
    },
  },
  capacitor: {
    controles: { r: lista("Resistencia", [[10000, "10 kΩ"], [100000, "100 kΩ"]], 100000), c: lista("Capacitor", [[10, "10 µF"], [100, "100 µF"]], 100), t: rango("Tiempo desde que se conectó", 0, 30, 0.5, 5, (x) => `${x} s`) },
    pintar: ({ r, c, t }) => {
      const x = carga(+t, +r, c * 1e-6);
      return [`El capacitor tiene ${v(x)}`, `R × C = ${+(r * c * 1e-6).toFixed(1)} s. Al pasar ese tiempo lleva cerca de dos tercios de la carga.`, barra(x / 5, "0 V", "5 V")];
    },
  },
  compuertas: {
    controles: { g: lista("Compuerta", [["y", "Y (74HC08)"], ["o", "O (74HC32)"], ["no", "NO (74HC04)"]], "y"), a: casilla("Entrada A en 1"), b: casilla("Entrada B en 1") },
    pintar: ({ g, a, b }) => {
      const s = compuerta(g, a, b);
      return [`La salida es ${s ? 1 : 0}`, g === "no" ? "NO da lo contrario de A. No mira a B." : g === "y" ? "Y pide las dos a la vez." : "O se conforma con una.", foco("#ff4b3e", s ? 1 : 0)];
    },
  },
  lm358: {
    controles: { s: rango("Entrada + (el sensor)", 0, 3.5, 0.05, 1.6, (x) => v(+x)), l: rango("Entrada − (el límite)", 0, 3.5, 0.05, 2.1, (x) => v(+x)) },
    pintar: ({ s, l }) => {
      const sube = comparador(+s, +l + 0.001, 0, false);
      return [sube ? "Gana el sensor: LED encendido" : "Gana el límite: LED apagado", sube ? "La salida sube a unos 3.5 V." : "La salida baja casi a 0 V.", foco("#ff4b3e", sube ? 1 : 0)];
    },
  },
  arduino: {
    controles: { z: lista("Grupo de pines", opciones(ZONAS), "digital") },
    pintar: ({ z }) => {
      const luz = (si) => (si ? "var(--led)" : "#1a1a1a");
      const arriba = Array.from({ length: 14 }, (_, i) => { const n = 13 - i; return `<rect x="${52 + i * 9.5}" y="6" width="7" height="9" fill="${luz(z === "digital" || (z === "pwm" && [3, 5, 6, 9, 10, 11].includes(n)))}"/><text x="${55.5 + i * 9.5}" y="25" class="p-chico" text-anchor="middle">${n}</text>`; }).join("");
      const abajo = ["3.3", "5V", "GND", "", "A0", "A1", "A2", "A3", "A4", "A5"].map((n, i) => (n ? `<rect x="${72 + i * 11.5}" y="75" width="8" height="9" fill="${luz(n[0] === "A" ? z === "analogico" : z === "energia")}"/><text x="${76 + i * 11.5}" y="70" class="p-chico" text-anchor="middle">${n}</text>` : "")).join("");
      return [ZONAS[z][0], `${ZONAS[z][1]} Ejemplo: ${ZONAS[z][2]}.`, `<rect x="14" y="2" width="176" height="86" rx="6" fill="#1d7a99" class="p-borde2"/><rect x="4" y="14" width="30" height="24" fill="#c4ccd0" class="p-borde2"/>${arriba}${abajo}`];
    },
  },
  fuente: {
    controles: { p: lista("Posición del puente", [["5", "5V"], ["3.3", "3.3V"], ["0", "OFF"]], "5") },
    pintar: ({ p }) => [`El riel recibe ${p} V`, { 5: "Es lo que usan nuestros talleres.", 3.3: "Es para piezas delicadas, como el lector RFID. Un LED se verá más débil.", 0: "Ese lado queda apagado. Un circuito que no enciende puede ser solo esto." }[p], barra(p / 5, "0 V", "5 V")],
  },
  multimetro: {
    controles: { m: lista("Quiero medir", opciones(MEDIR), "voltaje") },
    pintar: ({ m }) => [`Perilla en ${MEDIR[m][1]}`, `Circuito ${MEDIR[m][2].toLowerCase()}. ${MEDIR[m][3]}`,
      m === "corriente" ? `<path d="M10 70V20h60M130 20h60v50" class="p-linea"/><circle cx="100" cy="20" r="16" fill="#f2b01d" class="p-borde2"/><text x="100" y="25" text-anchor="middle" fill="#1a1a1a">A</text><path d="M70 20h14M116 20h14" class="p-linea"/><rect x="70" y="60" width="60" height="20" class="p-borde"/><path d="M10 70h60M130 70h60" class="p-linea"/>`
        : `<path d="M10 70h60M130 70h60" class="p-linea"/><rect x="70" y="60" width="60" height="20" class="p-borde"/><path d="M50 70V20h34M150 70V20h-34" stroke="var(--mas)" stroke-width="3" fill="none"/><circle cx="100" cy="20" r="16" fill="#f2b01d" class="p-borde2"/><text x="100" y="25" text-anchor="middle" fill="#1a1a1a">${{ voltaje: "V", resistencia: "Ω", continuidad: "♪" }[m]}</text>`],
  },
};
export const nombres = Object.keys(PIEZAS);

for (const caja of typeof document === "undefined" ? [] : document.querySelectorAll("[data-pieza]")) {
  const { controles, pintar } = PIEZAS[caja.dataset.pieza];
  const valores = {}, vistas = [];
  const zona = document.createElement("div");
  for (const [clave, c] of Object.entries(controles)) {
    valores[clave] = c.valor;
    const campo = document.createElement("label");
    campo.className = c.casilla ? "campo marcar" : "campo";
    const texto = document.createElement("span"), valor = document.createElement("strong");
    const control = document.createElement(c.opciones ? "select" : "input");
    texto.textContent = c.casilla ? c.texto : `${c.texto}: `;
    if (c.opciones) for (const [k, nombre] of c.opciones) control.add(new Option(nombre, k, false, String(k) === String(c.valor)));
    else if (c.casilla) { control.type = "checkbox"; control.checked = c.valor; }
    else Object.assign(control, { type: "range", min: c.min, max: c.max, step: c.paso, value: c.valor });
    if (c.ver) { texto.append(valor); vistas.push(() => (valor.textContent = c.ver(control.value))); }
    c.casilla ? campo.append(control, texto) : campo.append(texto, control);
    control.addEventListener("input", () => { valores[clave] = c.casilla ? control.checked : control.value; mostrar(); });
    zona.append(campo);
  }
  const panel = document.createElement("div");
  panel.className = "pieza-panel";
  panel.innerHTML = '<svg viewBox="0 0 200 90" aria-hidden="true"></svg><div aria-live="polite"><p class="mensaje"></p><p></p></div>';
  const [titulo, detalle] = panel.querySelectorAll("p"), dibujo = panel.querySelector("svg");
  const mostrar = () => {
    for (const ver of vistas) ver();
    const [a, b, svg] = pintar(valores);
    titulo.textContent = a; detalle.textContent = b; dibujo.innerHTML = svg;
  };
  caja.replaceChildren(panel, zona);
  mostrar();
}
