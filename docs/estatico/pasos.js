// Armado paso a paso: resalta los cables del paso. Sin JavaScript se ve todo.
for (const armado of document.querySelectorAll("[data-armado]")) {
  const pasos = [...armado.querySelectorAll(".armado-pasos li")];
  const cables = [...armado.querySelectorAll(".cable")];
  const barra = document.createElement("div");
  barra.className = "armado-barra";
  barra.innerHTML = `<button type="button">Anterior</button><p role="status"></p>
<button type="button" class="principal">Siguiente</button><button type="button">Ver todo</button>`;
  armado.querySelector(".lienzo").after(barra);
  const [antes, despues, todo] = barra.querySelectorAll("button");
  const texto = barra.querySelector("p");
  let actual = 0; // 0 = todo

  const mostrar = (n) => {
    actual = n;
    for (const c of cables) {
      const p = +c.dataset.paso;
      c.classList.toggle("pendiente", n > 0 && p > n);
      c.classList.toggle("puesto", n > 0 && p < n);
      c.classList.toggle("actual", p === n);
    }
    pasos.forEach((li, i) => li.toggleAttribute("aria-current", i + 1 === n));
    texto.textContent = n ? `Paso ${n} de ${pasos.length}` : "Dibujo completo";
    antes.disabled = n <= 1;
    despues.disabled = n === pasos.length;
    despues.textContent = n ? "Siguiente" : "Armar paso a paso";
    todo.disabled = n === 0;
  };
  antes.addEventListener("click", () => mostrar(actual - 1));
  despues.addEventListener("click", () => mostrar(actual + 1));
  todo.addEventListener("click", () => mostrar(0));
  mostrar(0);
}
