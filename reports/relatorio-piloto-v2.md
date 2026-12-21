# Relatório Técnico — Primeiro Experimento Piloto (`v2`) e Desenho Experimental Futuro

**Data:** 19/12/2026 · **Fonte de dados:** [campaign_summary.csv](../results/pilot/v2/campaign_summary.csv) · [analysis_report.md](../results/pilot/v2/analysis/analysis_report.md) · [campaign_resources.json](../results/pilot/v2/campaign_resources.json)

---

## 1. Ambiente, Recursos Alocados e Escopo Executado

O piloto `v2` foi executado em ambiente controlado e instrumentado desde o início da campanha:

- **Hardware:** `Intel64 Family 6 Model 154 Stepping 4, GenuineIntel` (12 CPUs lógicas), `16,85 GB` (`16.849.293.312` bytes) de RAM física total, com `10,31 GB` (`10.310.840.320` bytes) disponíveis no início (`38%` de uso).
- **Software e Solvers:** Python `3.13.2` (Windows 11 x64), `PySCIPOpt 6.2.1` (**SCIP 10.0.2 / SoPlex 8.0.2**, com `Nauty 2.8.8` e `sassy 2.1` ativos) e `ortools 9.15.6755` (**CP-SAT**).
- **Alocação:** `workers = 8`, `time_limit_s = 300.0 s` ($\tau = 300\text{ s}$), `memory_limit_mb = 2048.0 MB` (SCIP), relógio monotônico externo `QueryPerformanceCounter` (resolução `1e-7 s`).
- **Delineamento executado:** 32 instâncias independentes cruzando 2 tamanhos (`100x400`, `150x600`) × 2 densidades (`0.10`, `0.20`) × 2 níveis de duplicação exata (`rho = 0`, `rho = 0.5`) × 2 regimes de custo (`unit` $c_j=1$, `weighted_class` $c_j \in [1, 100]$) × 2 réplicas, executadas pareadamente em **SCIP** e **CP-SAT** (**64 execuções** no total).

---

## 2. Achados Detalhados do Experimento

### 2.1 Separação Extrema entre Regimes de Custo (`unit` vs. `weighted_class`)

O achado central do piloto é uma **separação de ordens de grandeza** na dificuldade de prova de otimalidade entre o regime unitário e o ponderado nas mesmas matrizes estruturais:

| Regime | Tamanho | Execuções | Taxa Alvo Guloso ($T_G$) | Taxa de Prova ($T_P$) | Faixa de $Y_G$ (s) | Faixa de $Y_P$ (s) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `weighted_class` | `100x400` | 16 | **100%** (16/16) | **100%** (16/16) | `0,0569 – 0,6961` | `0,1991 – 0,8803` |
| `weighted_class` | `150x600` | 16 | **100%** (16/16) | **100%** (16/16) | `0,0822 – 0,9050` | `0,2531 – 3,4213` |
| `unit` | `100x400` | 16 | **100%** (16/16) | **18,75%** (3/16) | `0,0251 – 2,0857` | `248,16 – 300,00` |
| `unit` | `150x600` | 16 | **100%** (16/16) | **0%** (0/16) | `0,0286 – 8,5579` | `300,00` (censura total) |

- **Por que `weighted_class` foi rápido (`< 5,5 s`):** custos aleatórios em $[1, 100]$ quebram a simetria de valor objetivo entre diferentes subconjuntos de colunas, eliminam a degenerescência massiva de soluções ótimas alternativas e tornam a relaxação LP (e a propagação CP-SAT) muito mais apertada.
- **Por que `unit` saturou em `300 s`:** com $c_j = 1$, o *gap* dual permanece muito aberto até o limite de tempo (em `150x600`, `d=0.10`: $U_{\text{final}} = 15$ vs $L_{\text{final}} \approx 10{,}29\text{–}11{,}44$; em `d=0.20`: $U_{\text{final}} = 9$ vs $L_{\text{final}} \approx 5{,}56\text{–}6{,}00$), gerando explosão combinatória na árvore de busca para **provar** que não existe cobertura com $U - 1$ colunas.

### 2.2 Evidência Direta sobre H1 e H2

1. **H2 (Qualidade Primal vs. Prova de Otimalidade):**
   - Todas as **64 execuções** atingiram ou superaram a referência gulosa de Chvátal ($T_G$) em segundos (máximo individual observado de `17,05 s` em `150x600, d=0.20, rho=0.5, unit, scip`).
   - Enquanto isso, no regime `unit`, a prova de otimalidade ($T_P$) levou `> 196 s` ou estourou os `300 s`, gerando um tempo residual $W = Y_P - Y_G$ próximo de `298–300 s` na maioria das células unitárias (contra `0,04–3,08 s` no `weighted_class`).
2. **Efeito da Duplicação Exata ($\rho = 0 \to 0{,}5$) e do Presolve:**
   - Em `100x400 unit`, o **SCIP** não provou nenhuma instância com $\rho = 0$ (`0/4`), mas provou **3 de 4** com $\rho = 0{,}5$ (`196,31 s` em `d=0.10`; `267,11 s` e `278,17 s` em `d=0.20`), produzindo contraste $\Delta_P = -39{,}60\text{ s}$ (IC 95% $[-68{,}29;\, -10{,}91]$) e $C_{\text{H2r}} = -38{,}58\text{ s}$ (IC 95% $[-67{,}27;\, -9{,}88]$).
   - **Explicação técnica:** com $\rho = 0{,}5$ e $n$ fixo, o número de suportes distintos cai à metade ($q = n/2$). Como o SCIP ativa `Nauty` + `sassy` no *presolve* e remove colunas duplicadas de mesmo custo, o problema reduzido efetivo passa a ter metade das variáveis únicas, facilitando a prova em comparação a $\rho = 0$ ($q = n$ suportes distintos).
3. **Interação $d \times \rho$ (H1r) no Ponderado (`150x600 weighted_class`):**
   - Mesmo com tempos baixos (`< 5,5 s`), observou-se interação negativa significativa: $I_P = -3{,}18\text{ s}$ no SCIP (IC 95% $[-5{,}42;\, -0{,}94]$) e $I_P = -1{,}04\text{ s}$ no CP-SAT (IC 95% $[-2{,}07;\, -0{,}01]$), indicando que o efeito de $\rho = 0{,}5$ muda de sinal/magnitude entre `d=0.10` e `d=0.20`.

### 2.3 Comparação Pareada: SCIP (MIP) vs. OR-Tools CP-SAT

- **Média e Mediana globais (`32` pares em `Y_P`):** SCIP obteve média `145,49 s` (mediana `100,89 s`) contra `150,23 s` (mediana `151,09 s`) do CP-SAT.
- **Vitórias pareadas:** CP-SAT foi mais rápido em **12** instâncias (concentradas no regime `weighted_class`, especialmente `150x600`), SCIP foi mais rápido em **7** (incluindo todas as **3 provas** obtidas no regime `unit`), e houve **13** empates por censura simultânea em `300 s` (todos no regime `unit`).
- **Perfil de Desempenho (Dolan & Moré, 2002):**
  - Para $\tau = 1{,}0$: CP-SAT lidera (**37,5%** vs **21,9%** do SCIP).
  - Para $\tau = 2{,}0$: CP-SAT (**43,8%**) ainda supera SCIP (**31,3%**).
  - A partir de $\tau = 4{,}0$: SCIP assume a liderança (**56,3%** vs **43,8%**) e fecha $\tau = 16{,}0$ com **59,4%** contra **50,0%** do CP-SAT, refletindo sua maior robustez para fechar provas no regime unitário via cortes lineares + redução de simetria.

---

## 3. Mudanças Necessárias Antes da Bateria Principal

Com base nas evidências do piloto `v2`, **não** devemos manter a mesma escala de tamanho $(m, n)$ para `unit` e `weighted_class` na bateria principal, pois isso gera **censura total** no unitário (`150x600`) e **trivialidade** no ponderado (`< 1–3 s`). As mudanças recomendadas são:

1. **Desacoplar as faixas de tamanho $(m, n)$ por regime de custo:**
   - **Regime Unitário (`unit`):** reduzir o porte para a zona de transição observável (onde nem $\rho=0$ sature 100% nem seja $< 1\text{ s}$). Candidatos: **`(60, 240)`** e **`(80, 320)`** (mantendo `(100, 400)` apenas se $\tau = 600\text{ s}$).
   - **Regime Ponderado (`weighted_class` / `weighted_independent`):** aumentar o porte para sair da zona trivial de `< 3 s`. Candidatos: **`(300, 1200)`** e **`(400, 1600)`** (em linha com a literatura de Beasley/Vasko, onde $500 \times 5000$ ainda resolve em ~24 s).
2. **Incluir o braço `weighted_independent` (ou diagnóstico `presolve=OFF`):**
   - Em `weighted_class`, cópias exatas têm o mesmo custo e podem ser eliminadas pelo *presolve*. Incluir `weighted_independent` (ou medir explicitamente `transformed_variables_final` vs `original_variables` nos logs) permite quantificar quanto da redução veio de dominância trivial de custo.
3. **Registrar métricas estruturais pós-presolve no CSV resumo:**
   - Exportar `original_variables`, `transformed_variables_final` (SCIP), `nodes`/`lp_iterations` (SCIP) e `cpsat_branches`/`cpsat_conflicts` (CP-SAT) diretamente no `campaign_summary.csv` para correlacionar redução de *presolve* com $T_P$.
4. **Adicionar gráficos automáticos em `analyze_results.py`:**
   - Gerar figuras PNG/SVG em `analysis/figures/` (curvas acumuladas de $T_G$ vs $T_P$, *Performance Profiles* de Dolan & Moré, e *boxplots* por célula).

---

## 4. Desenho do Experimento Futuro (Bateria Principal Calibrada)

### 4.1 Passo Intermediário: Mini-Piloto de Recalibração (`120 s` / `300 s`)
Antes de congelar `main.json`, rodar uma recalibração curta (2 réplicas por célula, `workers = 8`, `time_limit_s = 300.0`):
- **Sub-experimento A (`unit`):** testar `(60, 240)` e `(80, 320)` × `d in {0.10, 0.20}` × `rho in {0, 0.5}`.
- **Sub-experimento B (`weighted_class`):** testar `(300, 1200)` e `(400, 1600)` × `d in {0.10, 0.20}` × `rho in {0, 0.5}`.
- **Critério de congelamento:** escolher o tamanho de cada sub-experimento que apresente taxa de prova entre **30% e 85%** e mediana de $T_P$ acima de **5 s** (evitando piso trivial e teto de censura).

### 4.2 Estrutura da Bateria Principal (`main`)

| Dimensão | Experimento 1 — SCP Unitário (`unit`) | Experimento 2 — WSCP Ponderado (`weighted`) |
| :--- | :--- | :--- |
| **Tamanho $(m, n)$** | Fixado pelo mini-piloto (candidato: `(80, 320)` ou `(100, 400)`) | Fixado pelo mini-piloto (candidato: `(400, 1600)`) |
| **Fatores controlados** | Densidade $d \in \{0{,}10; 0{,}20\}$ × Duplicação $\rho \in \{0; 0{,}5\}$ | Densidade $d \in \{0{,}10; 0{,}20\}$ × Duplicação $\rho \in \{0; 0{,}5\}$ × (`weighted_class` vs `weighted_independent`) |
| **Réplicas por célula** | `15` a `20` instâncias independentes | `15` a `20` instâncias independentes |
| **Solvers pareados** | SCIP (`PySCIPOpt`, `8` workers) vs OR-Tools (`CP-SAT`, `8` workers) | SCIP (`PySCIPOpt`, `8` workers) vs OR-Tools (`CP-SAT`, `8` workers) |
| **Horizonte ($\tau$)** | `600 s` | `300 s` ou `600 s` (conforme mini-piloto) |
| **Endpoints e Análise** | $Y_G, Y_P, W$, $I_P$ (H1r), $C = \Delta_P - \Delta_G$ (H2r), *bootstrap* + Wilcoxon pareado + Dolan & Moré | Mesmos endpoints + efeito de quebra de simetria por custo + comparação pareada SCIP vs CP-SAT |

### 4.3 Validação Externa Paralela (`OR-Library` + `MIPLIB 2017`)
Manter separada da bateria fatorial sintética:
1. **OR-Library (`4–6`, `A–D`, `NRE–NRF`):** 55 instâncias reais/clássicas de WSCP (`200x1000` a `500x5000`, custos $[1, 100]$) executadas via `scripts/run_orlibrary.py` em SCIP e CP-SAT (`workers = 8`, `300 s`).
2. **MIPLIB 2017 (`MIPLIBing`):** inventário de instâncias com tag `set_covering` via `scripts/pilot_miplibing.py` para avaliar quantas são SCPs puros e rodar uma amostra representativa nos dois solvers.
