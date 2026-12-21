# Relatório Técnico — Recalibração (`recal-unit-v1` e `recal-weighted-v1`) e Desenho Congelado da Bateria Principal

**Data:** 19/12/2026 · **Fontes:**
- [recal-unit-v1/analysis_report.md](../results/pilot/recal-unit-v1/analysis/analysis_report.md) (`32` execuções, `80x320` e `60x240`, $\tau = 300\text{ s}$)
- [recal-weighted-v1/analysis_report.md](../results/pilot/recal-weighted-v1/analysis/analysis_report.md) (`64` execuções, `300x1200` e `400x1600`, $\tau = 300\text{ s}$)

---

## 1. Recursos Computacionais Registrados

- **Hardware:** `Intel64 Family 6 Model 154 Stepping 4, GenuineIntel` (12 CPUs lógicas), `16,85 GB` (`16.849.293.312` bytes) de RAM física total.
- **RAM disponível no início:** `8,64 GB` (uso `48%`) no início de `recal-unit-v1` (`15:20:33 UTC`) e `9,90 GB` (uso `41%`) no início de `recal-weighted-v1` (`16:18:58 UTC`).
- **Configuração:** `workers = 8`, `time_limit_s = 300.0 s`, `memory_limit_mb = 2048.0 MB` (SCIP), `PySCIPOpt 6.2.1` (SCIP 10.0.2 / SoPlex 8.0.2) e `ortools 9.15.6755` (CP-SAT).

---

## 2. Achados do Sub-Experimento Unitário (`recal-unit-v1`)

Foram executadas `32` rodadas (`60x240` e `80x320` × `d ∈ {0.10, 0.20}` × `rho ∈ {0, 0.5}` × `2` réplicas × `2` solvers):

1. **Calibração de porte perfeitamente atingida:**
   - Em **`60x240`**: **100% de prova (`16/16`)** em ambos os solvers (`SCIP`: `2,85–25,98 s`; `CP-SAT`: `0,85–281,12 s`).
   - Em **`80x320`**: zona de transição ideal — **SCIP** provou `7/8` (`87,5%`, ficando entre `27,42 s` e `282,19 s`, com 1 timeout em `d=0.10, rho=0`), enquanto **CP-SAT** provou `3/8` (`37,5%`, todas em `rho=0.5` com média ~`160,7 s`, e `0/4` em `rho=0`).
2. **Separação Primal vs. Prova (H2) e Efeito da Intervenção Conjunta:**
   - O alvo guloso ($T_G$) foi atingido em **100% das 32 execuções** em menos de `1,1 s` (`0,009 s` a `1,083 s`), enquanto a prova de otimalidade ($T_P$) variou de `0,85 s` a `300 s`.
   - **Achado central sobre $\rho = 0 \to 0{,}5$:** Em vez de *atrasar* a prova, a duplicação com $n$ fixo ($q = n/2$ suportes distintos) **reduziu drasticamente o tempo de prova** (`Delta_P < 0` em todos os cenários):
     - `60x240 CP-SAT`: $\Delta_P = -182{,}04\text{ s}$ (IC 95% $[-200{,}56;\, -163{,}52]$) e $C_{\text{H2r}} = -181{,}97\text{ s}$.
     - `80x320 SCIP`: $\Delta_P = -139{,}88\text{ s}$ (IC 95% $[-154{,}90;\, -124{,}86]$) e **forte interação H1r** $I_P = +229{,}80\text{ s}$ (IC 95% $[198{,}82;\, 259{,}84]$), porque em `d=0.10` a redução é de `254,8 s` (`282,19 -> 27,42 s`), enquanto em `d=0.20` é de `25,0 s` (`56,49 -> 31,51 s`).
   - **Interpretação:** Com *presolve* e detecção de simetria (`Nauty`/`sassy` no SCIP; `DetectDuplicateColumns` + simetria no CP-SAT) ativos, a redução do número de suportes únicos de $n$ para $n/2$ domina o efeito combinatório, tornando o problema reduzido mais fácil de provar — exatamente o alerta metodológico previsto no `ExperimentalDesign.md`.
3. **SCIP vs. CP-SAT no Unitário (`16` pares):**
   - **SCIP dominou claramente:** média `55,63 s` (mediana `25,98 s`) vs. CP-SAT média `161,43 s` (mediana `160,24 s`).
   - **Dolan & Moré:** SCIP venceu **11/16** (`68,75%` em $\tau=1{,}0$, atingindo `93,75%` em $\tau=8{,}0$) contra **4/16** do CP-SAT (`25,0%` em $\tau=1{,}0$) e 1 empate.

---

## 3. Achados do Sub-Experimento Ponderado (`recal-weighted-v1`)

Foram executadas `64` rodadas (`300x1200` e `400x1600` × `d ∈ {0.10, 0.20}` × `rho ∈ {0, 0.5}` × `{weighted_class, weighted_independent}` × `2` réplicas × `2` solvers):

1. **Taxa de prova e escala de tempo:**
   - **100% de prova (`64/64`)** em até `16,3 s` mesmo em `400x1600`, confirmando que custos heterogêneos $[1, 100]$ tornam instâncias $5\times$ maiores em dimensões (`400x1600` vs `80x320`) ainda **10×–20× mais rápidas de provar** do que o SCP unitário.
2. **Inversão entre Solvers (Dolan & Moré):**
   - Diferente do regime unitário, **CP-SAT foi mais rápido que o SCIP na maioria das instâncias ponderadas (`20/32` vitórias, `62,5%` em $\tau=1{,}0$, mediana `2,00 s` vs. `3,27 s` do SCIP)**.
   - O SCIP manteve média ligeiramente menor (`3,22 s` vs `3,43 s`) devido a uma célula onde o CP-SAT desacelerou (`400x1600 weighted_independent, d=0.10, rho=0`: `13,56 s` vs `5,73 s` no SCIP).
3. **Efeito de Custos (`weighted_class` vs. `weighted_independent`) e Interação H1r:**
   - Em `400x1600 weighted_independent`: o CP-SAT apresentou interação significativa $I_P = +7{,}61\text{ s}$ (IC 95% $[1{,}02;\, 14{,}23]$) e $C_{\text{H2r}} = -5{,}93\text{ s}$ (IC 95% $[-8{,}94;\, -3{,}01]$). Com custos independentes nas cópias ($\rho=0{,}5$), a cópia mais cara é dominada por menor custo e eliminada, derrubando o tempo de `13,56 s` para `2,93 s`.
   - Em `300x1200 weighted_class`: o SCIP apresentou interação positiva $I_P = +3{,}72\text{ s}$ (IC 95% $[1{,}89;\, 5{,}54]$).

---

## 4. Mudanças Recomendadas e Desenho Congelado da Bateria Principal

### 4.1 Ajustes Técnicos Pontuais
1. **Separar a bateria principal em dois arquivos calibrados** (`main-unit.json` e `main-weighted.json`) + um runner único `scripts/run_main.py` (mesmo modelo de `run_recal.py`), já que o unitário exige porte menor (`80x320`) e o ponderado exige porte maior (`400x1600` ou `500x2000`).
2. **Incluir diagnóstico controlado de `presolve=OFF` (amostra no piloto ou braço secundário)** caso queira responder à pergunta da orientação sobre quanto da vantagem de $\rho=0{,}5$ no unitário vem apenas da eliminação de colunas duplicadas pelo `Nauty`/`sassy` vs. busca B&B pura.
3. **Manter `workers = 8` e `tau = 600.0 s` no unitário** (para dar margem ao CP-SAT e ao SCIP em `80x320, rho=0` fecharem mais provas que em `300 s`) e **`tau = 300.0 s` no ponderado** (mais que suficiente, pois resolve em `< 20 s`).

### 4.2 Desenho Final Proposto para a Bateria Principal (`main`)

| Parâmetro | Bateria Principal — Unitário (`main-unit`) | Bateria Principal — Ponderado (`main-weighted`) |
| :--- | :--- | :--- |
| **Dimensão $(m, n)$** | **`80 x 320`** (calibrado em `recal-unit-v1`) | **`400 x 1600`** (ou `500 x 2000` se quiser tempos maiores) |
| **Fatores** | `d ∈ {0.10, 0.20}` × `rho ∈ {0, 0.5}` | `d ∈ {0.10, 0.20}` × `rho ∈ {0, 0.5}` × `{weighted_class, weighted_independent}` |
| **Réplicas por célula** | `15` (total `60` instâncias = `120` execuções) | `15` (total `120` instâncias = `240` execuções) |
| **Solvers pareados** | SCIP (`PySCIPOpt`, 8 workers) vs OR-Tools (`CP-SAT`, 8 workers) | SCIP (`PySCIPOpt`, 8 workers) vs OR-Tools (`CP-SAT`, 8 workers) |
| **Horizonte ($\tau$)** | `600 s` | `300 s` |
| **Validação Externa** | — | OR-Library (`4–6`, `A–D`, `NRE–NRF`, 55 instâncias) + amostra `MIPLIB 2017` |
