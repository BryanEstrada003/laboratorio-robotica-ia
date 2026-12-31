// La pantalla de los simuladores. Las cuentas están en circuitos-calculo.js.
import { alarma, inicial, resolver, TIEMPOS } from "./circuitos-calculo.js";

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
