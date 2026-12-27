import { GESTOS, Vecinos, normalizar, quienGana, votar } from "./logica.js";
import { Robot, prepararConexion } from "./robot.js";
import { crearDetectorManos, prepararCamara } from "./vision.js";

const $ = (id) => document.getElementById(id);
const ANGULOS = { piedra: 30, papel: 90, tijera: 150 };
const DIBUJOS = { piedra: "✊", papel: "✋", tijera: "✌️" };

const robot = new Robot($("robot"));
prepararConexion(robot, $("conectar"), $("estado-arduino"));

let ia = new Vecinos();
let numeros = null; // la mano que se ve ahora
let encendida = false;
let grabando = null; // { gesto, toma }
let toma = 0;
let lecturas = null; // se llena solo durante el "¡Ya!"
let jugando = false;
const marcador = { persona: 0, robot: 0, empate: 0 };

// ---- Paso 1: ejemplos ----
function actualizarBotones() {
  for (const g of GESTOS) {
    const cuantos = ia.ejemplos.filter((e) => e.gesto === g).length;
    $(`cuenta-${g}`).textContent = `${cuantos} ejemplos, ${ia.tomasDe(g).length} tomas`;
    $(`grabar-${g}`).disabled = !encendida;
  }
  const lista = GESTOS.every((g) => ia.tomasDe(g).length >= 2);
  $("examinar").disabled = !lista;
  $("jugar").disabled = !lista || !encendida || jugando;
  $("borrar").disabled = !ia.ejemplos.length || jugando;
}
for (const g of GESTOS) {
  const boton = $(`grabar-${g}`);
  const empezar = () => {
    if (grabando || boton.disabled) return;
    grabando = { gesto: g, toma: ++toma };
    boton.classList.add("grabando");
  };
  const parar = () => {
    if (grabando?.gesto !== g) return;
    grabando = null;
    boton.classList.remove("grabando");
    actualizarBotones();
  };
  boton.addEventListener("pointerdown", (e) => {
    boton.setPointerCapture(e.pointerId);
    empezar();
  });
  for (const fin of ["pointerup", "pointercancel", "blur"]) boton.addEventListener(fin, parar);
  boton.addEventListener("contextmenu", (e) => e.preventDefault());
  boton.addEventListener("keydown", (e) => {
    if (e.key === " " || e.key === "Enter") {
      e.preventDefault();
      empezar();
    }
  });
  boton.addEventListener("keyup", parar);
}
$("borrar").addEventListener("click", () => {
  ia = new Vecinos();
  $("resultado-examen").innerHTML = "";
  actualizarBotones();
});

// ---- Paso 2: examen ----
$("examinar").addEventListener("click", () => {
  const r = ia.examen();
  const filas = GESTOS.map((g) =>
    `<tr><th scope="row">${g}</th>${GESTOS.map((h) =>
      `<td class="${g === h ? "bien" : r.tabla[g][h] ? "mal" : ""}">${r.tabla[g][h]}</td>`).join("")}</tr>`).join("");
  $("resultado-examen").innerHTML = `
    <p><strong>${Math.round(r.aciertos * 100)} % de aciertos</strong> con ${r.total} ejemplos de tomas que no había visto.</p>
    <div class="tabla"><table><thead><tr><th>Era… / dijo…</th>${GESTOS.map((g) => `<th>${g}</th>`).join("")}</tr></thead>
    <tbody>${filas}</tbody></table></div>`;
});

// ---- Paso 3: jugar ----
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
$("jugar").addEventListener("click", async () => {
  jugando = true;
  actualizarBotones();
  // Elige ANTES de mirar tu mano: así no hace trampa.
  const delRobot = GESTOS[Math.floor(Math.random() * 3)];
  robot.color("BLANCO");
  robot.servo(90);
  for (const n of [3, 2, 1]) {
    $("mensaje").textContent = n;
    robot.nota(600, 80);
    await espera(800);
  }
  $("mensaje").textContent = "¡Ya!";
  lecturas = [];
  await espera(1200);
  const tuya = votar(lecturas);
  lecturas = null;
  jugando = false;
  if (!encendida) {
    $("mensaje").textContent = "La cámara se apagó";
  } else if (!tuya) {
    robot.color("AMARILLO");
    $("mensaje").textContent = "No vi bien tu mano. ¿Otra vez?";
  } else {
    const gana = quienGana(tuya, delRobot);
    marcador[gana]++;
    robot.servo(ANGULOS[delRobot]);
    robot.color({ persona: "VERDE", robot: "ROJO", empate: "AZUL" }[gana]);
    const texto = { persona: "¡Ganaste!", robot: "Ganó el robot", empate: "Empate" }[gana];
    $("mensaje").textContent = `Tú ${DIBUJOS[tuya]}  Robot ${DIBUJOS[delRobot]}  ${texto}`;
    $("marcador").textContent = `Tú ${marcador.persona}, robot ${marcador.robot}, empates ${marcador.empate}`;
  }
  actualizarBotones();
});

prepararCamara({
  boton: $("camara"), video: $("video"), lienzo: $("lienzo"), estado: $("estado-camara"),
  crearDetector: crearDetectorManos,
  alVer(r, dibujo, lienzo) {
    if (!encendida) {
      encendida = true;
      actualizarBotones();
    }
    const puntos = r.landmarks[0]?.map((p) => [p.x * lienzo.width, p.y * lienzo.height]);
    if (!puntos) {
      numeros = null;
      $("lectura").textContent = "No veo ninguna mano";
      return;
    }
    dibujo.fillStyle = "#ffd23f";
    for (const [x, y] of puntos) {
      dibujo.beginPath();
      dibujo.arc(x, y, 5, 0, 7);
      dibujo.fill();
    }
    numeros = normalizar(puntos, r.handedness[0][0].categoryName === "Left");
    if (grabando) {
      ia.agregar(numeros, grabando.gesto, grabando.toma);
      $(`cuenta-${grabando.gesto}`).textContent =
        `${ia.ejemplos.filter((e) => e.gesto === grabando.gesto).length} ejemplos, grabando…`;
      return;
    }
    const { gesto, seguridad } = ia.predecir(numeros);
    const segura = gesto && seguridad >= 0.8 ? gesto : null;
    $("lectura").textContent = gesto ? `Veo: ${segura ?? "no estoy segura"}` : "Veo una mano, pero todavía no aprendí gestos";
    if (lecturas && segura) lecturas.push(segura);
  },
  alApagar() {
    encendida = false;
    grabando = null;
    numeros = null;
    $("lectura").textContent = "";
    robot.color("APAGADO");
    robot.servo(90);
    actualizarBotones();
  },
});
actualizarBotones();
