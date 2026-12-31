// Cuentas de los simuladores.   node web/pruebas/probar_calculos.mjs
import assert from "node:assert/strict";
import { alarma, inicial, resolver } from "../estatico/circuitos-calculo.js";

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
console.log("Cuentas y estados correctos");
