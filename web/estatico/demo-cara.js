import { Seguidor } from "./logica.js";
import { Robot, prepararConexion } from "./robot.js";
import { crearDetectorCara, prepararCamara } from "./vision.js";

const $ = (id) => document.getElementById(id);
const robot = new Robot($("robot"));
prepararConexion(robot, $("conectar"), $("estado-arduino"));

const seguidor = new Seguidor();
let ultimaCara = 0;
let ultimoEnvio = 0;

$("suavidad").addEventListener("input", (e) => {
  seguidor.suavidad = Number(e.target.value);
  $("valor-suavidad").textContent = e.target.value;
});
$("invertir").addEventListener("change", (e) => (seguidor.invertir = e.target.checked));

prepararCamara({
  boton: $("camara"), video: $("video"), lienzo: $("lienzo"), estado: $("estado-camara"),
  crearDetector: crearDetectorCara,
  alVer({ detections }, dibujo, lienzo) {
    const ahora = performance.now();
    if (!detections.length) {
      if (ahora - ultimaCara > 1000) {
        robot.color("ROJO");
        $("lectura").textContent = "No veo ninguna cara";
      }
      return;
    }
    // Si hay varias, sigue la más grande (la más cercana).
    const caja = detections.map((d) => d.boundingBox).reduce((a, b) => (b.width * b.height > a.width * a.height ? b : a));
    dibujo.strokeStyle = "#ffd23f";
    dibujo.lineWidth = 4;
    dibujo.strokeRect(caja.originX, caja.originY, caja.width, caja.height);
    // El video se muestra como espejo, por eso se resta de 1.
    const x = 1 - (caja.originX + caja.width / 2) / lienzo.width;
    const angulo = seguidor.actualizar(x);
    ultimaCara = ahora;
    if (ahora - ultimoEnvio > 100) {
      robot.servo(angulo);
      robot.color(x >= 0.4 && x <= 0.6 ? "VERDE" : "AZUL");
      $("lectura").textContent = `Posición ${x.toFixed(2)} → ${angulo}°`;
      ultimoEnvio = ahora;
    }
  },
  alApagar() {
    robot.servo(90);
    robot.color("APAGADO");
    $("lectura").textContent = "";
  },
});
