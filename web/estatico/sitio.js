// Copiar código, recordar casillas y animar al robot de la portada.
const leer = (k) => { try { return localStorage.getItem(k); } catch { return null; } };
const guardar = (k, v) => { try { v ? localStorage.setItem(k, "1") : localStorage.removeItem(k); } catch { /* modo privado */ } };

for (const bloque of document.querySelectorAll("pre")) {
  if (bloque.id) continue;
  const b = document.createElement("button");
  b.type = "button";
  b.className = "copiar";
  b.textContent = "Copiar";
  const marco = document.createElement("div");
  marco.className = "codigo";
  bloque.replaceWith(marco);
  marco.append(bloque, b);
  b.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(bloque.textContent.trimEnd());
      b.textContent = "Copiado";
    } catch {
      b.textContent = "Selecciona y copia";
    }
    setTimeout(() => (b.textContent = "Copiar"), 1800);
  });
}

for (const c of document.querySelectorAll("input[data-casilla]")) {
  c.checked = leer(c.dataset.casilla) === "1";
  c.addEventListener("change", () => guardar(c.dataset.casilla, c.checked));
}

for (const a of document.querySelectorAll("[data-casillas]")) {
  const claves = a.dataset.casillas.split(" ").filter(Boolean);
  const hechas = claves.filter((k) => leer(k) === "1").length;
  a.textContent = hechas === 0 ? "Sin empezar" : hechas === claves.length ? "Terminado" : `${hechas} de ${claves.length} pruebas`;
  a.classList.toggle("empezado", hechas > 0);
  a.classList.toggle("listo", hechas > 0 && hechas === claves.length);
}

// La ruta: marca el primer paso sin terminar y lleva ahí el botón principal.
const pasosRuta = [...document.querySelectorAll("[data-item]")];
const actual = pasosRuta.find((p) => !p.querySelector(".avance").classList.contains("listo"));
if (actual) {
  const enlace = actual.querySelector("a"), boton = document.getElementById("continuar");
  actual.classList.add("aqui");
  actual.insertAdjacentHTML("afterbegin", '<p class="etiqueta">Sigan aquí</p>');
  boton.href = enlace.href;
  const empezado = pasosRuta.some((p) => p.querySelector(".avance").classList.contains("empezado"));
  boton.textContent = `${empezado ? "Continuar" : "Empezar"}: ${enlace.textContent}`;
}

const portada = document.getElementById("robot-portada");
if (portada) {
  const { Robot } = await import("./robot.js");
  const robot = new Robot(portada);
  robot.color("VERDE");
  const quieto = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!quieto) addEventListener("pointermove", (e) => {
    const x = e.clientX / innerWidth;
    robot.servo(90 + (x - 0.5) * 130);
    robot.color(x > 0.4 && x < 0.6 ? "VERDE" : "AZUL");
  });
}
