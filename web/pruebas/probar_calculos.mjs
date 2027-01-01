// Cuentas de los simuladores.   node web/pruebas/probar_calculos.mjs
import assert from "node:assert/strict";
import { semaforo, parpadeo555, carga, compuerta, alarma, bandas, buzzer, comparador, corrienteLed, divisor, escalon, inicial, lectura, ldr, ntc, paseo, pinBoton, pulso, REQUISITOS, resolver, seguir, transistor } from "../estatico/circuitos-calculo.js";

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
// Fichas de componentes
assert.deepEqual([330, 100, 4700, 10000, 1e6].map(bandas), [[3, 3, 1], [1, 0, 1], [4, 7, 2], [1, 0, 3], [1, 0, 5]]);
assert.deepEqual([-1, 0, 2.5, 5, 9].map(lectura), [0, 0, 512, 1023, 1023]);
cerca(divisor(10000, 10000), 2.5);
cerca(corrienteLed(330) * 1000, 9.09, 0.01);
assert.equal(corrienteLed(0), Infinity);
cerca(ldr(10), 14000, 1);
assert.ok(ldr(0.001) === 1e6 && ldr(100) > 2500 && ldr(100) < 3000 && ldr(1000) < ldr(100));
cerca(ntc(25), 10000, 0.01);
cerca(divisor(ntc(25), 4700), 1.6, 0.01); // la tabla del taller 3
cerca(divisor(ntc(35), 4700), 2.1, 0.01);
cerca(divisor(ntc(45), 4700), 2.6, 0.02);
assert.deepEqual([0, 0.04, 0.2].map((i) => transistor(i).modo), ["corte", "activo", "saturado"]);
cerca(transistor(0.04).colector, 4);
cerca(transistor(0.2).colector, 8.5);
assert.deepEqual([0, 90, 180, 500].map(pulso), [1, 1.5, 2, 2]);
assert.deepEqual([pinBoton(true, false), pinBoton(true, true), pinBoton(false, true), pinBoton(false, false)], ["HIGH", "LOW", "LOW", "?"]);
assert.deepEqual([["activo", "fija"], ["activo", "tone"], ["pasivo", "fija"], ["pasivo", "tone"]].map(([t, q]) => buzzer(t, q)), ["suena", "raro", "clic", "nota"]);

cerca(carga(10, 100000, 100e-6), 3.16, 0.01);
assert.equal(carga(0, 100000, 100e-6), 0);
assert.deepEqual([[false, false], [false, true], [true, false], [true, true]].map(([a, b]) => [compuerta("y", a, b), compuerta("o", a, b), compuerta("no", a, b)]),
  [[false, false, true], [false, true, true], [false, true, false], [true, true, false]]);
cerca(parpadeo555(10000, 47000, 10e-6), 1.38, 0.01);
const luces = [0, 1, 2, 3, 4].map((n) => semaforo(n).luz).join();
if (luces !== "verde,verde,amarillo,rojo,verde") throw new Error(`semáforo: ${luces}`);
console.log("Cuentas y estados correctos");
