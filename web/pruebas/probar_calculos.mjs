// Cuentas de los simuladores.   node web/pruebas/probar_calculos.mjs
import assert from "node:assert/strict";
import { alarma, comparador, escalon, inicial, paseo, REQUISITOS, resolver, seguir } from "../estatico/circuitos-calculo.js";

const R = [1000, 4700, 39000];
const cerca = (a, b, tol = 0.0006) => assert.ok(Math.abs(a - b) <= tol, `${a} != ${b}`);

cerca(resolver(5, R, "paralelo").total * 1000, 6.192);
cerca(resolver(10, R, "paralelo").total * 1000, 12.384, 0.005);
for (const [v, i, caidas] of [[5, 0.112, [0.112, 0.526, 4.362]], [10, 0.224, [0.224, 1.051, 8.725]]]) {
  const s = resolver(v, R, "serie");
  cerca(s.total * 1000, i);
  s.partes.forEach((p, k) => cerca(p.v, caidas[k]));
}

const pasar = (eventos) => eventos.reduce((a, [e, s]) => alarma(a, e, s), inicial());
assert.equal(pasar([["corto"]]).estado, "SALIENDO");
assert.equal(pasar([["corto"], ["tiempo", 10]]).estado, "ARMADA");
assert.equal(pasar([["corto"], ["tiempo", 10], ["ventana"]]).estado, "AVISO");
assert.equal(pasar([["corto"], ["tiempo", 10], ["ventana"], ["ventana"], ["tiempo", 5]]).estado, "SONANDO");
assert.equal(pasar([["corto"], ["ventana"], ["tiempo", 10]]).estado, "AVISO");
assert.equal(pasar([["ventana"], ["corto"]]).estado, "DESARMADA");
assert.equal(pasar([["corto"], ["largo"]]).estado, "DESARMADA");

// Escalera: cada requisito solo, el más alto manda y el orden no importa.
assert.equal(escalon([]).nivel, 0);
const NIVELES = { avisar: 1, medir: 2, limite: 3, combinar: 4, esperar: 5, cambiar: 6, numeros: 6, repartir: 7, lejos: 8 };
assert.deepEqual(Object.keys(REQUISITOS), Object.keys(NIVELES));
for (const [k, n] of Object.entries(NIVELES)) {
  assert.equal(escalon([k]).nivel, n, k);
  assert.ok(escalon([k]).porque);
}
// La regadera, un requisito más cada vez.
const regadera = ["medir", "limite", "combinar", "esperar", "cambiar", "lejos"];
assert.deepEqual(regadera.map((_, i) => escalon(regadera.slice(0, i + 1)).nivel), [2, 3, 4, 5, 6, 8]);
assert.equal(escalon(["lejos", "avisar"]).nivel, 8);
assert.match(escalon(["limite", "combinar", "esperar"]).nota, /tres chips/);

// Comparador: dentro de la histéresis conserva su estado.
assert.equal(comparador(35, 35, 2, false), true);
assert.equal(comparador(34, 35, 2, true), true);
assert.equal(comparador(34, 35, 2, false), false);
assert.equal(comparador(32.9, 35, 2, true), false);
assert.equal(comparador(34.9, 35, 0, true), false);
for (const limite of [25, 30, 35, 45]) {
  assert.ok(seguir(paseo(limite), limite, 0).cambios > 4, "sin histéresis debe parpadear");
  assert.equal(seguir(paseo(limite), limite, 2).cambios, 2, "con histéresis no debe parpadear");
}
console.log("Cuentas y estados correctos");
