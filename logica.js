// Lógica pura das demos. Números reais dos projetos publicados de Glaube
// (~/workspace/portfolio, docs/resultados.json de cada projeto).
(function (global) {
  "use strict";
  // Projeto 2 — German Credit (UCI), 1.000 clientes, prob. fora da amostra.
  var FAIXAS = [
    { faixa: "A baixo", pd: "< 15%", clientes: 214, taxaMau: 0.0607 },
    { faixa: "B médio", pd: "15–30%", clientes: 181, taxaMau: 0.1381 },
    { faixa: "C alto", pd: "30–50%", clientes: 198, taxaMau: 0.2525 },
    { faixa: "D muito alto", pd: "≥ 50%", clientes: 407, taxaMau: 0.5209 }
  ];
  // Aprovar até a faixa i (inclusive): aprovados e inadimplência real ponderada.
  function politicaCredito(ateFaixa) {
    var aprovados = 0, maus = 0;
    for (var i = 0; i <= ateFaixa; i++) {
      aprovados += FAIXAS[i].clientes;
      maus += FAIXAS[i].clientes * FAIXAS[i].taxaMau;
    }
    return { aprovados: aprovados, pctAprovados: aprovados / 10,
             inadimplencia: 100 * maus / aprovados, mausAprovados: Math.round(maus) };
  }
  // Projeto 7 — triagem de fraude, fila de 2.662 alertas, 94 fraudes,
  // valor de fraude na fila: 12.081,53 (unidade monetária da base ULB).
  var FRAUDE = {
    50:  { fraudes: 26, pctValor: 90.82, valor: 10972.15, precisao: 52.0 },
    100: { fraudes: 34, pctValor: 95.94, valor: 11591.31, precisao: 34.0 },
    200: { fraudes: 41, pctValor: 98.79, valor: 11935.06, precisao: 20.5 },
    500: { fraudes: 67, pctValor: 99.52, valor: 12023.54, precisao: 13.4 }
  };
  var FIFO = { 50: 11.05, 100: 12.13, 200: 23.35, 500: 41.67 }; // % do valor, fila cronológica
  function triagemFraude(capacidade) {
    var r = FRAUDE[capacidade];
    if (!r) throw new Error("capacidade fora dos pontos medidos");
    return { capacidade: capacidade, fraudes: r.fraudes, pctValor: r.pctValor,
             valor: r.valor, precisao: r.precisao, pctValorFifo: FIFO[capacidade] };
  }
  // Projeto 9 — previsão de alta, hospital SIMULADO (rotulado): coeficientes
  // reais do modelo ajustado na simulação. AUC 0,718 simulado; 0,609 na
  // validação em base real (UCI Diabetes 130-US Hospitals).
  var COEF_DIAS = { 0: 0, 1: 0.586, 2: 0.988, 3: 1.183, 4: 1.358 };
  function coefDias(d) {
    if (d >= 10) return 2.197; if (d >= 7) return 1.899;
    if (d >= 5) return 1.596; return COEF_DIAS[d] || 0;
  }
  var COEF_ESPEC = { "Clínica Médica": 0, "Cardiologia": 0.214,
    "Cirurgia Geral": 0.252, "Ortopedia": 0.712, "Pediatria": 0.188, "UTI Adulto": -0.09 };
  function probAltaHoje(p) {
    var z = -0.139 + coefDias(p.dias) - 0.121 * (p.idade / 10)
      - 0.208 * p.comorbidades - 0.379 * p.gravidade
      - 0.568 * (p.examePendente ? 1 : 0) - 0.646 * (p.parecerPendente ? 1 : 0)
      - 0.187 * (p.emergencia ? 1 : 0) - 0.424 * (p.fimDeSemana ? 1 : 0)
      + (COEF_ESPEC[p.especialidade] || 0);
    return 1 / (1 + Math.exp(-z));
  }
  var api = { FAIXAS: FAIXAS, politicaCredito: politicaCredito,
              triagemFraude: triagemFraude, probAltaHoje: probAltaHoje };
  if (typeof module !== "undefined") module.exports = api;
  global.Logica = api;
})(typeof window !== "undefined" ? window : globalThis);
