// Un robot dibujado que también puede mover al de verdad por USB (Web Serial).
import { COLORES, limitar, orden } from "./logica.js";

const SVG = `
<svg viewBox="0 0 240 230" role="img" aria-label="Cabeza de robot">
  <line x1="120" y1="14" x2="120" y2="40" class="r-linea"/><circle cx="120" cy="12" r="7" class="r-antena"/>
  <rect x="98" y="172" width="44" height="26" class="r-cuello"/>
  <path d="M60 214 a60 60 0 0 1 120 0 z" class="r-base"/>
  <line x1="120" y1="214" x2="120" y2="166" class="r-aguja"/>
  <rect x="30" y="38" width="180" height="136" rx="20" class="r-cabeza"/>
  <g class="r-cara">
    <circle cx="84" cy="96" r="23" class="r-cuenca"/><circle cx="156" cy="96" r="23" class="r-cuenca"/>
    <circle cx="84" cy="96" r="15" class="r-ojo"/><circle cx="156" cy="96" r="15" class="r-ojo"/>
    <path d="M94 142 h52" class="r-boca"/>
  </g>
</svg>`;

export class Robot {
  constructor(contenedor) {
    contenedor.innerHTML = SVG;
    this.dibujo = contenedor.querySelector("svg");
    this.cara = contenedor.querySelector(".r-cara");
    this.aguja = contenedor.querySelector(".r-aguja");
    this.ultima = {};
    this.arduino = null;
    this.audio = null;
    this.alEnviar = () => {};
    this.color("APAGADO");
    this.servo(90);
  }
  #enviar(texto) {
    this.alEnviar(texto);
    this.arduino?.enviar(texto);
  }
  #siCambia(tipo, texto) {
    if (this.ultima[tipo] === texto) return;
    this.ultima[tipo] = texto;
    this.#enviar(texto);
  }
  servo(angulo) {
    const a = limitar(angulo, 10, 170);
    this.cara.style.transform = `translateX(${(a - 90) * 0.42}px)`;
    this.aguja.setAttribute("transform", `rotate(${a - 90} 120 214)`);
    this.#siCambia("servo", orden.servo(a));
  }
  color(nombre) {
    this.#siCambia("color", orden.color(nombre));
    this.dibujo.style.setProperty("--ojo", COLORES[nombre]);
  }
  nota(frecuencia, ms) {
    this.#enviar(orden.nota(frecuencia, ms));
    if (this.arduino) return; // ya suena el buzzer de verdad
    this.audio ??= new AudioContext();
    const o = this.audio.createOscillator();
    const v = this.audio.createGain();
    o.type = "square";
    o.frequency.value = frecuencia;
    v.gain.value = 0.04;
    o.connect(v).connect(this.audio.destination);
    o.start();
    o.stop(this.audio.currentTime + ms / 1000);
  }
  async melodia(notas) {
    for (const [f, ms] of notas) {
      this.nota(f, ms);
      await new Promise((r) => setTimeout(r, ms + 30));
    }
  }
}

class Arduino {
  static async conectar(alCerrar) {
    const puerto = await navigator.serial.requestPort();
    await puerto.open({ baudRate: 115200 });
    const a = new Arduino();
    a.puerto = puerto;
    a.alCerrar = alCerrar;
    a.escritor = puerto.writable.getWriter();
    a.lector = puerto.readable.getReader();
    a.cola = Promise.resolve();
    // El UNO se reinicia al abrir el puerto y saluda con LISTO.
    const listo = new Promise((bien, mal) => {
      a.saludo = bien;
      setTimeout(() => mal(new Error("El Arduino no respondió LISTO. ¿Tiene cargado robot_base.ino?")), 6000);
    });
    a.leer();
    try {
      await listo;
    } catch (error) {
      await a.cerrar();
      throw error;
    }
    return a;
  }
  async leer() {
    const texto = new TextDecoder();
    let pendiente = "";
    try {
      while (true) {
        const { value, done } = await this.lector.read();
        if (done) break;
        pendiente += texto.decode(value, { stream: true });
        const lineas = pendiente.split("\n");
        pendiente = lineas.pop().slice(-200);
        if (lineas.some((l) => l.trim() === "LISTO")) this.saludo();
      }
    } catch {
      /* se desconectó el cable */
    }
    this.cerrar();
  }
  enviar(texto) {
    if (this.cerrado) return;
    this.cola = this.cola
      .then(() => this.escritor.write(new TextEncoder().encode(texto + "\n")))
      .catch(() => this.cerrar());
  }
  async cerrar() {
    if (this.cerrado) return;
    this.cerrado = true;
    await this.lector.cancel().catch(() => {});
    this.lector.releaseLock();
    this.escritor.releaseLock();
    await this.puerto.close().catch(() => {});
    this.alCerrar?.();
  }
}

/** Prepara el botón "Conectar Arduino" y su mensaje. */
export function prepararConexion(robot, boton, estado) {
  if (!("serial" in navigator)) {
    boton.hidden = true;
    estado.textContent = "Usas el robot dibujado. Para mover el de verdad, abre esta página en Chrome o Edge desde una computadora.";
    return;
  }
  const libre = () => {
    robot.arduino = null;
    boton.textContent = "Conectar Arduino";
    estado.textContent = "Usas el robot dibujado. Conecta el Arduino para mover el de verdad.";
  };
  libre();
  boton.addEventListener("click", async () => {
    if (robot.arduino) return robot.arduino.cerrar();
    boton.disabled = true;
    estado.textContent = "Conectando…";
    try {
      robot.arduino = await Arduino.conectar(libre);
      robot.ultima = {};
      boton.textContent = "Desconectar Arduino";
      estado.textContent = "Arduino conectado: el robot de verdad obedece a esta página.";
    } catch (error) {
      libre();
      if (error.name === "NetworkError" || error.name === "InvalidStateError")
        estado.textContent = "El puerto está ocupado. Cierra el Monitor Serie e inténtalo otra vez.";
      else if (error.name !== "NotFoundError") estado.textContent = error.message;
    } finally {
      boton.disabled = false;
    }
  });
}
