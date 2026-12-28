# Relatório de Validação Externa — OR-Library (`orlibrary-v1`)

**Data:** 28/12/2026 · **Fontes:** [external_summary.csv](../results/external/orlibrary-v1/external_summary.csv) · [orlibrary_report.md](../results/external/orlibrary-v1/analysis/orlibrary_report.md) · [external_resources.json](../results/external/orlibrary-v1/external_resources.json)

---

## 1. Escopo e Recursos

- **Instâncias:** 55 instâncias clássicas de WSCP da OR-Library (Beasley, 1990), conjuntos `4` (10), `5` (10), `6` (5), `A` (5), `B` (5), `C` (5), `D` (5), `NRE` (5) e `NRF` (5), variando de $200\times 1000$ a $500\times 5000$ com custos $[1, 100]$ e densidades de $2\%$ a $20\%$.
- **Execução pareada:** `110` rodadas (`55` em **SCIP** + `55` em **OR-Tools CP-SAT**), `workers = 8`, `time_limit_s = 300.0 s` ($\tau = 300\text{ s}$), `16,85 GB` RAM (`9,04 GB` disponíveis no início, `12` CPUs lógicas). Zero erros de execução ou instrumentação.

---

## 2. Desempenho por Família e Comparação com Vasko et al. (2025)

| Conjunto | $m \times n$ | Densidade | SCIP Prova | CP-SAT Prova | SCIP $Y_P$ Média (s) | CP-SAT $Y_P$ Média (s) | $G / U_{\text{final}}$ Médio |
| :--- | :---: | :---: | :---: | :---: | ---: | ---: | :---: |
| `4` (10) | `200x1000` | `2%` | `100%` | `100%` | `0.201` | `0.158` | `1.116` |
| `5` (10) | `200x2000` | `2%` | `100%` | `100%` | `0.453` | `0.415` | `1.115` |
| `6` (5) | `200x1000` | `5%` | `100%` | `100%` | `2.823` | `0.630` | `1.153` |
| `A` (5) | `300x3000` | `2%` | `100%` | `100%` | `3.107` | `1.791` | `1.130` |
| `B` (5) | `300x3000` | `5%` | `100%` | `100%` | `7.470` | `6.751` | `1.120` |
| `C` (5) | `400x4000` | `2%` | `100%` | `100%` | `6.522` | `4.053` | `1.141` |
| `D` (5) | `400x4000` | `5%` | `100%` | `100%` | `11.143` | `15.916` | `1.159` |
| `NRE` (5) | `500x5000` | `10%` | **`80%` (4/5)** | **`0%` (0/5)** | `149.820` | `300.000` | `1.126` |
| `NRF` (5) | `500x5000` | `20%` | **`80%` (4/5)** | **`20%` (1/5)** | `179.048` | `265.986` | `1.116` |

1. **Consistência com Vasko et al. (2025):** Nos 45 conjuntos menores (`4–6`, `A–D`), tanto o SCIP quanto o CP-SAT resolveram **100% das instâncias** em menos de `30 s` (médias abaixo de `16 s`). O salto abrupto de dificuldade ocorre exatamente em `NRE` e `NRF` ($500\times 5000$, densidades $10\%$ e $20\%$), onde o horizonte de `300 s` já produz censura — reproduzindo o padrão reportado por Vasko et al. (2025) para solvers comerciais.
2. **Qualidade da referência gulosa ($G$):** Em todas as `110` execuções, o alvo $G$ de Chvátal foi atingido/superado em poucos segundos (`0,07–9,19 s` na média), ficando apenas **11,5% a 15,9% acima** do melhor custo encontrado ($G / U_{\text{final}}$). Mais uma vez, **encontrar boas soluções é rápido**, enquanto **fechar a prova dual** em `NRE`/`NRF` domina o tempo computacional.

---

## 3. Comparação Pareada SCIP vs. OR-Tools CP-SAT (`55` pares)

- **Taxa global de prova:** **SCIP provou 53/55 (`96,4%`)** (timeouts apenas em `scpnre2` e `scpnrf4`), contra **46/55 (`83,6%`)** do **CP-SAT** (9 timeouts distribuídos em `NRE` e `NRF`).
- **Inversão por porte (confirmação do achado sintético):**
  - **Nos conjuntos rápidos (`4–6`, `A–C`):** o **CP-SAT venceu a maioria (`28/55` vitórias totais, `50,9%` em $\tau=1{,}0$)** com mediana global menor (`1,89 s` vs `3,62 s` do SCIP).
  - **Nos conjuntos pesados (`D`, `NRE`, `NRF`):** o **SCIP assumiu a dianteira** com média global muito menor (`32,84 s` vs `54,21 s`), fechando `8/10` instâncias de `NRE–NRF` enquanto o CP-SAT fechou apenas `1/10` (`scpnrf3`), atingindo **96,4%** no perfil de Dolan & Moré em $\tau = 8{,}0$ contra **83,6%** do CP-SAT.

---

## 4. Conclusão de Validação Externa

A validação na OR-Library **confirma externamente os achados da bateria sintética**:
1. A heurística gulosa de Chvátal atinge soluções próximas ao ótimo ($1{,}12\times\text{–}1{,}16\times$) em poucos segundos mesmo em matrizes $500\times 5000$, enquanto a **prova de otimalidade** concentra a explosão de tempo.
2. **OR-Tools CP-SAT** é mais ágil em instâncias WSCP de porte pequeno/médio (`4–6`, `A–C` e `400x1600` sintético), mas o **SCIP (MIP)** escala melhor a prova dual quando a densidade e o porte sobem para `D`, `NRE` e `NRF` ($500\times 5000$, $10\%\text{–}20\%$).
