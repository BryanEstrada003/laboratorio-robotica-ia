// La pantalla de los simuladores. Las cuentas están en circuitos-calculo.js.
import { alarma, comparador, escalon, inicial, paseo, resolver, seguir, TIEMPOS } from "./circuitos-calculo.js";

const ohm = document.getElementById("sim-ohm");
if (ohm) {
  const $ = (s) => ohm.querySelector(s);
  const valorR = (r) => (r >= 1000 ? `${+(r / 1000).toFixed(2)} kΩ` : `${+r.toFixed(1)} Ω`);
  const mA = (i) => `${(i * 1000).toFixed(3)} mA`;
  const V = (v) => `${v.toFixed(3)} V`;
  const dibujar = () => {
    const voltaje = +$("#ohm-v").value;
    const rs = [...ohm.querySelectorAll("select")].map((s) => +s.value);
    const modo = $("input[name=modo]:checked").value;
    const { partes, total, equivalente } = resolver(voltaje, rs, modo);
    $("#ohm-v-texto").textContent = `${voltaje.toFixed(1)} V`;
    $("#ohm-tabla").innerHTML = partes.map((p, k) =>
      `<tr><th scope="row">R${k + 1} (${valorR(p.r)})</th><td>${V(p.v)}</td><td>${mA(p.i)}</td><td>${(p.p * 1000).toFixed(2)} mW</td></tr>`).join("");
    $("#ohm-total").textContent = `Resistencia total: ${valorR(equivalente)}. La fuente entrega ${mA(total)}.`;
    $("#ohm-corrientes").textContent = modo === "serie"
      ? `Ley de corrientes: hay un solo camino, así que por las tres pasa la misma: ${mA(total)}.`
      : `Ley de corrientes: ${partes.map((p) => (p.i * 1000).toFixed(3)).join(" + ")} = ${mA(total)}.`;
    $("#ohm-voltajes").textContent = modo === "serie"
      ? `Ley de voltajes: ${partes.map((p) => p.v.toFixed(3)).join(" + ")} = ${V(partes.reduce((s, p) => s + p.v, 0))}, lo mismo que la fuente.`
      : `Ley de voltajes: cada resistencia forma su propio lazo con la fuente, así que cada una recibe ${V(voltaje)}.`;
    for (const d of ohm.querySelectorAll("[data-modo]")) d.hidden = d.dataset.modo !== modo;
  };
  ohm.addEventListener("input", dibujar);
  $(".sim-controles").hidden = false;
  dibujar();
}

const sim = document.getElementById("sim-alarma");
if (sim) {
  const $ = (s) => sim.querySelector(s);
  const vista = {
    DESARMADA: ["#2fd36b", "Verde fijo", "En silencio"],
    SALIENDO: ["#3b8bff", "Azul parpadeando", "En silencio: tienen tiempo de alejarse"],
    ARMADA: ["#3b8bff", "Azul fijo", "En silencio, vigilando"],
    AVISO: ["#ffd23f", "Amarillo", "Pitidos cortos: último momento para desarmar"],
    SONANDO: ["#ff4b3e", "Rojo parpadeando", "¡Sirena!"],
  };
  let a = inicial();
  const pintar = () => {
    const [color, luz, sonido] = vista[a.estado];
    const resto = TIEMPOS[a.estado === "SALIENDO" ? "salida" : "aviso"] - a.t;
    const cuenta = ["SALIENDO", "AVISO"].includes(a.estado) ? ` (${Math.ceil(resto)} s)` : "";
    $("#al-estado").textContent = a.estado + cuenta;
    $("#al-luz").style.setProperty("--luz", color);
    $("#al-luz").classList.toggle("parpadea", a.estado === "SALIENDO" || a.estado === "SONANDO");
    $("#al-texto").textContent = `Luz: ${luz}. Sonido: ${a.estado === "SONANDO" && a.t >= TIEMPOS.sirena ? "se apaga tras 3 minutos" : sonido}.`;
    $("#al-mensaje").textContent = a.mensaje;
    $("#al-ventana").textContent = a.abierta ? "Cerrar la ventana" : "Abrir la ventana";
    $("#al-pin").textContent = a.abierta ? "Ventana abierta: el pin 2 lee HIGH" : "Ventana cerrada: el pin 2 lee LOW";
    for (const li of sim.querySelectorAll("[data-estado]")) li.toggleAttribute("aria-current", li.dataset.estado === a.estado);
  };
  const enviar = (evento, s) => { a = alarma(a, evento, s); pintar(); };
  $("#al-corto").addEventListener("click", () => enviar("corto"));
  $("#al-largo").addEventListener("click", () => enviar("largo"));
  $("#al-ventana").addEventListener("click", () => enviar("ventana"));
  setInterval(() => { if (a.estado !== "DESARMADA" && a.estado !== "ARMADA") enviar("tiempo", 0.25); }, 250);
  $(".sim-controles").hidden = false;
  pintar();
}

const subir = document.getElementById("sim-escalera");
if (subir) {
  const $ = (s) => subir.querySelector(s);
  const pintar = () => {
    const pedidos = [...subir.querySelectorAll("input:checked")].map((c) => c.value);
    const { nivel, porque, nota } = escalon(pedidos);
    for (const li of subir.querySelectorAll("[data-nivel]")) {
      const n = +li.dataset.nivel;
      li.toggleAttribute("aria-current", n === nivel);
      li.classList.toggle("sobra", n > nivel);
    }
    $("#es-nivel").textContent = `Escalón ${nivel}: ${$(`[data-nivel="${nivel}"] strong`).textContent}`;
    $("#es-arduino").textContent = nivel < 6 ? "¿Arduino? No hace falta." : nivel === 8 ? "¿Arduino? Aquí conviene un ESP32." : "¿Arduino? Sí, vale la pena.";
    $("#es-porque").textContent = porque;
    $("#es-nota").textContent = nota;
  };
  subir.addEventListener("change", pintar);
  $("#es-borrar").addEventListener("click", () => {
    for (const c of subir.querySelectorAll("input")) c.checked = false;
    pintar();
  });
  $(".sim-controles").hidden = false;
  pintar();
}

const umbral = document.getElementById("sim-umbral");
if (umbral) {
  const $ = (s) => umbral.querySelector(s);
  let encendido = false;
  const ANCHO = 600, ALTO = 190, BANDA = 26;
  const pintar = () => {
    const t = +$("#um-t").value, limite = +$("#um-limite").value, h = +$("#um-h").value;
    encendido = comparador(t, limite, h, encendido);
    $("#um-t-texto").textContent = `${t.toFixed(1)} °C`;
    $("#um-limite-texto").textContent = `${limite.toFixed(1)} °C`;
    $("#um-h-texto").textContent = h ? `${h.toFixed(1)} °C` : "ninguno";
    $("#um-luz").style.setProperty("--luz", encendido ? "#ff4b3e" : "#5b2a28");
    $("#um-estado").textContent = encendido ? "LED encendido: ¡calor!" : "LED apagado";
    $("#um-porque").textContent = t >= limite ? "La temperatura llegó al límite."
      : encendido ? `Ya bajó del límite, pero sigue encendido hasta bajar de ${(limite - h).toFixed(1)} °C.`
      : "Está por debajo del límite.";

    const serie = paseo(limite), { estados, cambios } = seguir(serie, limite, h);
    const x = (i) => (i / serie.length) * ANCHO, y = (v) => 10 + ((limite + 4 - v) / 9) * (ALTO - 20);
    const paso = ANCHO / serie.length;
    const linea = (v, clase, texto, x0, dy) => `<path d="M0 ${y(v)}H${ANCHO}" class="${clase}"/><text x="${x0}" y="${y(v) + dy}">${texto}</text>`;
    $("#um-grafico").innerHTML = `<title>Temperatura que sube y baja, y estado del LED</title>
${linea(limite, "g-limite", "se enciende", 4, -6)}${h ? linea(limite - h, "g-limite bajo", "se apaga", 270, 18) : ""}
<path d="M${serie.map((v, i) => `${x(i).toFixed(1)} ${y(v).toFixed(1)}`).join("L")}" class="g-temp"/>
<rect x="0" y="${ALTO}" width="${ANCHO}" height="${BANDA}" class="g-apagado"/>
${estados.map((e, i) => (e ? `<rect x="${x(i).toFixed(1)}" y="${ALTO}" width="${(paso + 0.3).toFixed(1)}" height="${BANDA}" class="g-encendido"/>` : "")).join("")}
<text x="4" y="${ALTO + BANDA + 16}">Franja amarilla: LED encendido</text>`;
    $("#um-cambios").textContent = `El LED cambió ${cambios} veces. ${cambios === 2 ? "Se encendió una vez y se apagó una vez: así se quiere." : "Está parpadeando cerca del límite."}`;
  };
  umbral.addEventListener("input", pintar);
  $(".sim-controles").hidden = false;
  pintar();
}
