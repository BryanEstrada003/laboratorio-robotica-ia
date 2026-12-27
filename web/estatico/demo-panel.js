import { COLORES } from "./logica.js";
import { Robot, prepararConexion } from "./robot.js";

const $ = (id) => document.getElementById(id);
const historial = [];
const robot = new Robot($("robot"));
robot.alEnviar = (texto) => {
  historial.push(texto);
  $("ordenes").textContent = historial.slice(-8).join("\n");
};
prepararConexion(robot, $("conectar"), $("estado-arduino"));

for (const [nombre, tono] of Object.entries(COLORES)) {
  const b = document.createElement("button");
  b.type = "button";
  b.className = "muestra";
  b.style.setProperty("--tono", tono);
  b.textContent = nombre[0] + nombre.slice(1).toLowerCase();
  b.addEventListener("click", () => robot.color(nombre));
  $("colores").append(b);
}

$("giro").addEventListener("input", (e) => {
  robot.servo(Number(e.target.value));
  $("valor-giro").textContent = `${e.target.value}°`;
});

const SONIDOS = {
  feliz: [[523, 120], [659, 120], [784, 200]],
  triste: [[392, 250], [330, 250], [262, 400]],
  alerta: [[1200, 150], [800, 150], [1200, 150]],
};
for (const b of document.querySelectorAll("[data-sonido]"))
  b.addEventListener("click", () => robot.melodia(SONIDOS[b.dataset.sonido]));

$("saludar").addEventListener("click", async (e) => {
  e.target.disabled = true;
  for (const a of [60, 120, 60, 120, 90]) {
    robot.servo(a);
    await new Promise((r) => setTimeout(r, 500));
  }
  $("giro").value = 90;
  $("valor-giro").textContent = "90°";
  e.target.disabled = false;
});
