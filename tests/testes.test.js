const test = require("node:test");
const assert = require("node:assert");
const L = require("../logica.js");

test("crédito: faixas somam 1.000 clientes", () => {
  assert.strictEqual(L.FAIXAS.reduce((s, f) => s + f.clientes, 0), 1000);
});
test("crédito: aprovar só A = 214 aprovados, 6,1% de inadimplência", () => {
  const r = L.politicaCredito(0);
  assert.strictEqual(r.aprovados, 214);
  assert.ok(Math.abs(r.inadimplencia - 6.07) < 0.05);
});
test("crédito: aprovar A–D = todos, inadimplência 30% da base", () => {
  const r = L.politicaCredito(3);
  assert.strictEqual(r.aprovados, 1000);
  assert.ok(Math.abs(r.inadimplencia - 30) < 0.2);
});
test("crédito: inadimplência cresce ao afrouxar o corte", () => {
  const v = [0, 1, 2, 3].map(i => L.politicaCredito(i).inadimplencia);
  assert.ok(v[0] < v[1] && v[1] < v[2] && v[2] < v[3]);
});
test("fraude: 50 revisões capturam 90,8% do valor, 26 fraudes", () => {
  const r = L.triagemFraude(50);
  assert.strictEqual(r.fraudes, 26);
  assert.ok(Math.abs(r.pctValor - 90.82) < 0.01);
});
test("fraude: priorizada vence a cronológica em toda capacidade", () => {
  for (const c of [50, 100, 200, 500]) {
    const r = L.triagemFraude(c);
    assert.ok(r.pctValor > r.pctValorFifo);
  }
});
test("fraude: capacidade não medida é recusada, sem inventar", () => {
  assert.throws(() => L.triagemFraude(75));
});
test("hospital simulado: probabilidade entre 0 e 1", () => {
  const p = L.probAltaHoje({ especialidade: "Ortopedia", dias: 4, idade: 68,
    comorbidades: 2, gravidade: 2, examePendente: false, parecerPendente: true,
    emergencia: false, fimDeSemana: false });
  assert.ok(p > 0 && p < 1);
});
test("hospital simulado: pendência reduz a chance de alta", () => {
  const base = { especialidade: "Clínica Médica", dias: 3, idade: 60,
    comorbidades: 1, gravidade: 2, emergencia: false, fimDeSemana: false };
  const livre = L.probAltaHoje({ ...base, examePendente: false, parecerPendente: false });
  const travado = L.probAltaHoje({ ...base, examePendente: true, parecerPendente: true });
  assert.ok(travado < livre);
});
test("hospital simulado: mais dias internado aumenta a chance de alta", () => {
  const base = { especialidade: "Clínica Médica", idade: 60, comorbidades: 1,
    gravidade: 2, examePendente: false, parecerPendente: false,
    emergencia: false, fimDeSemana: false };
  assert.ok(L.probAltaHoje({ ...base, dias: 10 }) > L.probAltaHoje({ ...base, dias: 1 }));
});
