// Al tocar una pieza se abre su ficha en un panel, sin perder el paso del armado. Si algo falla, el enlace lleva a la ficha.
const FICHA = /componentes\/(?!index)[a-z0-9]+\.html$/;
const panel = document.createElement("dialog");
panel.className = "panel";
panel.setAttribute("aria-label", "Ficha del componente");
document.body.append(panel);

document.addEventListener("click", async (e) => {
  const enlace = e.target.closest?.("a[href]");
  const url = enlace?.getAttribute("href");
  if (!url || !FICHA.test(url) || panel.contains(enlace) || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
  e.preventDefault();
  try {
    const respuesta = await fetch(url);
    if (!respuesta.ok) throw new Error(respuesta.status);
    const resumen = new DOMParser().parseFromString(await respuesta.text(), "text/html").querySelector("[data-resumen]");
    const cerrar = document.createElement("button"), completa = document.createElement("a"), pie = document.createElement("p");
    cerrar.type = "button";
    cerrar.textContent = "Cerrar";
    cerrar.addEventListener("click", () => panel.close());
    completa.className = "boton principal";
    completa.href = url;
    completa.textContent = "Ver la ficha completa";
    pie.className = "acciones panel-pie";
    pie.append(completa, cerrar);
    panel.replaceChildren(document.importNode(resumen, true), pie);
    if (!panel.open) panel.showModal();
    panel.scrollTop = 0;
    cerrar.focus({ preventScroll: true });
  } catch {
    location.href = url;
  }
});
panel.addEventListener("click", (e) => { if (e.target === panel) panel.close(); });
