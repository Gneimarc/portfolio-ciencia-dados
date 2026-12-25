# Ciência de dados: bancos e hospital — Glaube Carneiro

Três demos interativas dos projetos publicados em
[github.com/Gneimarc/Portfolio-dados](https://github.com/Gneimarc/Portfolio-dados).
Site estático, cálculo local, sem cadastro, sem login, sem API ao vivo:
resultado em menos de 60 segundos pelo celular.

## Demos

- `index.html` — página inicial com os três cartões ("Testar com exemplo").
- `credito.html` — score de crédito e cutoff: aprovar até qual faixa?
- `fraude.html` — triagem de alertas de fraude por capacidade de revisão.
- `hospital.html` — previsão de alta hoje e pendências acionáveis.

## Como rodar

Abra `index.html` no navegador, ou sirva a pasta:

```bash
python3 -m http.server 8000
# http://localhost:8000
node --test tests/testes.test.js
```

## Fontes e números

- **Crédito:** Statlog German Credit (UCI), 1.000 clientes. Regressão
  logística, AUC-ROC 0,803 no teste, 0,785 em validação cruzada; cutoff
  ótimo 0,40 pela matriz de custo 5:1 da UCI; faixas A–D com inadimplência
  real de 6,1%, 13,8%, 25,3% e 52,1% (probabilidade fora da amostra).
- **Fraude:** ULB/Worldline, 284.807 transações, 492 fraudes. Fila de teste
  com 2.662 alertas e 94 fraudes; fila priorizada por perda esperada captura
  80% do valor fraudado revisando 27 alertas, contra 1.552 na cronológica.
  Capacidades exibidas são pontos medidos, sem interpolação.
- **Hospital:** indicadores reais UCI Diabetes 130-US Hospitals —
  101.766 internações, permanência média 4,4 dias, reinternação em 30 dias
  11,39%, mortalidade 1,62%, AUC de reinternação 0,633. A demo de alta usa
  o modelo ajustado num **hospital simulado, rotulado como simulação**
  (AUC 0,718 simulado; 0,609 na validação em base real).

## Limites

Prova de método em bases públicas, não sistema em produção: sem cliente,
sem impacto ou economia comprovados. German Credit é base histórica alemã;
a probabilidade de alta é saída de modelo sobre simulação, não previsão
clínica. Nenhum dado pessoal entra nas demos.
