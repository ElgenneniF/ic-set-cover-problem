# Relatório Técnico — Bateria Principal (`main-unit-v1` e `main-weighted-v1`)

**Data:** 27/12/2026 · **Fontes auditadas:**
- [main-unit-v1/analysis_report.md](../results/main/main-unit-v1/analysis/analysis_report.md) (`120` execuções, `80x320`, $\tau = 600\text{ s}$)
- [main-weighted-v1/analysis_report.md](../results/main/main-weighted-v1/analysis/analysis_report.md) (`240` execuções, `400x1600`, $\tau = 300\text{ s}$)

---

## 1. Auditoria de Execução e Recursos

- **Integridade:** **360 de 360 execuções válidas** (zero `error`, zero `unexpected_infeasible`, zero `instrumentation_failure`).
  - `main-unit-v1` (`120` execuções): **SCIP** fechou `52` ótimos e `8` `timeout_with_solution`; **CP-SAT** fechou `16` ótimos e `44` `timeout_with_solution`.
  - `main-weighted-v1` (`240` execuções): **SCIP** e **CP-SAT** fecharam `120/120` ótimos cada.
- **Hardware e alocação:** `Intel64 Family 6 Model 154 Stepping 4` (12 CPUs lógicas), `16,85 GB` de RAM física (`8,45 GB` disponíveis no início de `main-unit-v1`; `7,87 GB` disponíveis no início de `main-weighted-v1`), `workers = 8`, relógio monotônico `QueryPerformanceCounter` (`1e-7 s`).

---

## 2. Resultados — Experimento 1: SCP Unitário (`80x320`, $\tau = 600\text{ s}$)

### 2.1 Separação Primal vs. Prova (H2r) e Efeito da Densidade × Duplicação (H1r)

| Backend | Densidade ($d$) | $\rho$ | Taxa Alvo $G$ | Taxa Prova | $Y_G$ Média (s) | $Y_P$ Média (s) | $Y_P$ Mediana (s) | $W = Y_P - Y_G$ (s) |
| :--- | :---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: |
| **SCIP** | `0.10` | `0.0` | `100%` | `46.7%` | `1.086` | `471.825` | `600.000` | `470.739` |
| **SCIP** | `0.10` | `0.5` | `100%` | `100%` | `0.278` | `71.060` | `70.299` | `70.783` |
| **SCIP** | `0.20` | `0.0` | `100%` | `100%` | `0.139` | `127.118` | `115.370` | `126.979` |
| **SCIP** | `0.20` | `0.5` | `100%` | `100%` | `1.908` | `119.896` | `104.552` | `117.988` |
| **CP-SAT** | `0.10` | `0.0` | `100%` | `0.0%` | `1.666` | `600.000` | `600.000` | `598.334` |
| **CP-SAT** | `0.10` | `0.5` | `100%` | `60.0%` | `0.270` | `425.249` | `487.506` | `424.979` |
| **CP-SAT** | `0.20` | `0.0` | `100%` | `6.7%` | `1.650` | `588.719` | `600.000` | `587.069` |
| **CP-SAT** | `0.20` | `0.5` | `100%` | `40.0%` | `0.628` | `366.179` | `600.000` | `365.551` |

1. **Alvo guloso ($T_G$) vs. Prova ($T_P$):** Em todas as `120` execuções unitárias, a referência gulosa de Chvátal foi atingida/superada em média em `0,14 s – 1,91 s`, enquanto o tempo residual até prova ($W$) variou de `70,8 s` a `598,3 s`.
2. **Interação H1r confirmada no SCIP ($I_P = +393{,}54\text{ s}$, IC 95% $[296{,}98;\, 482{,}53]$, IC 97,5% $[281{,}43;\, 496{,}50]$):**
   - Na densidade baixa (`d=0.10`), passar de $\rho=0$ para $\rho=0{,}5$ derrubou o tempo restrito de prova do SCIP em **400,8 s** (`471,8 s -> 71,1 s`, elevando a taxa de prova de `46,7%` para `100%`).
   - Na densidade alta (`d=0.20`), a diferença foi de apenas **7,2 s** (`127,1 s -> 119,9 s`).
   - Ou seja, o efeito da intervenção *(duplicação + redução de suportes únicos $q = n/2$)* **depende fortemente da densidade**, confirmando **H1r** no SCIP. No CP-SAT, $I_P = -47{,}79\text{ s}$ (IC 95% inclui zero: $[-220{,}58;\, 118{,}64]$) devido à alta censura em $\rho=0$.
3. **Decomposição H2r ($C = \Delta_P - \Delta_G$):**
   - Ambos os solvers mostraram redução expressiva no tempo de prova quando $\rho = 0{,}5$ ($\Delta_P = -203{,}99\text{ s}$ no SCIP, IC 95% $[-249{,}43;\, -155{,}12]$; $\Delta_P = -198{,}65\text{ s}$ no CP-SAT, IC 95% $[-284{,}28;\, -112{,}59]$), enquanto $\Delta_G$ permaneceu próximo de zero (`+0,48 s` no SCIP e `-1,21 s` no CP-SAT). Assim, $C_{\text{H2r}} \approx -204{,}47\text{ s}$ (SCIP) e $-197{,}44\text{ s}$ (CP-SAT), com sinal negativo — demonstrando que, sob *presolve* e redução de diversidade com $n$ fixo, a redução de suportes únicos acelera a prova sem alterar substancialmente o tempo de obtenção da solução gulosa.

### 2.2 Comparação Pareada SCIP vs. CP-SAT no Unitário (`60` pares)

- **SCIP dominou amplamente o SCP unitário:** média `197,47 s` (mediana `129,46 s`) contra `495,04 s` (mediana `600,00 s`) do CP-SAT.
- **Vitórias pareadas:** SCIP venceu **45/60** (`75,0%`), CP-SAT venceu **7/60** (`11,7%`), e houve **8** empates por timeout em `600 s`.
- **Performance Profile (Dolan & Moré):** SCIP lidera desde $\tau=1{,}0$ (**75,0%** vs **11,7%**) e fecha $\tau=16{,}0$ com **86,7%** contra **25,0%** do CP-SAT.

---

## 3. Resultados — Experimento 2: WSCP Ponderado (`400x1600`, $\tau = 300\text{ s}$)

### 3.1 Efeito de Estrutura de Custos, Densidade e Duplicação (`240` execuções)

| Regime | Backend | Densidade ($d$) | $\rho$ | $Y_G$ Média (s) | $Y_P$ Média (s) | $Y_P$ Mediana (s) | $W$ Média (s) |
| :--- | :--- | :---: | :---: | ---: | ---: | ---: | ---: |
| `weighted_class` | **CP-SAT** | `0.10` | `0.0` | `0.754` | `7.055` | `5.545` | `6.301` |
| `weighted_class` | **CP-SAT** | `0.10` | `0.5` | `1.057` | `6.213` | `4.220` | `5.155` |
| `weighted_class` | **CP-SAT** | `0.20` | `0.0` | `1.241` | `3.349` | `2.933` | `2.108` |
| `weighted_class` | **CP-SAT** | `0.20` | `0.5` | `0.958` | `2.354` | `1.836` | `1.397` |
| `weighted_class` | **SCIP** | `0.10` | `0.0` | `0.618` | `4.797` | `4.650` | `4.178` |
| `weighted_class` | **SCIP** | `0.10` | `0.5` | `1.444` | `7.237` | `4.540` | `5.793` |
| `weighted_class` | **SCIP** | `0.20` | `0.0` | `0.660` | `2.966` | `3.012` | `2.307` |
| `weighted_class` | **SCIP** | `0.20` | `0.5` | `0.673` | `3.128` | `3.081` | `2.456` |
| `weighted_independent` | **CP-SAT** | `0.10` | `0.0` | `1.121` | `8.367` | `4.975` | `7.246` |
| `weighted_independent` | **CP-SAT** | `0.10` | `0.5` | `0.729` | `5.015` | `5.187` | `4.286` |
| `weighted_independent` | **CP-SAT** | `0.20` | `0.0` | `1.343` | `3.426` | `2.899` | `2.083` |
| `weighted_independent` | **CP-SAT** | `0.20` | `0.5` | `0.968` | `2.288` | `1.896` | `1.320` |
| `weighted_independent` | **SCIP** | `0.10` | `0.0` | `0.693` | `5.233` | `4.279` | `4.540` |
| `weighted_independent` | **SCIP** | `0.10` | `0.5` | `0.875` | `6.176` | `6.166` | `5.301` |
| `weighted_independent` | **SCIP** | `0.20` | `0.0` | `0.622` | `2.777` | `2.862` | `2.156` |
| `weighted_independent` | **SCIP** | `0.20` | `0.5` | `0.729` | `3.615` | `3.558` | `2.886` |

1. **Efeito da densidade no WSCP:** Ao contrário do unitário no CP-SAT, dobrar a densidade (`0.10 -> 0.20`) **reduziu pela metade** o tempo de prova em ambos os solvers (ex.: de `~5–8 s` para `~2,3–3,6 s`), porque colunas mais densas cobrem mais elementos por unidade de custo e reduzem o tamanho da cobertura ótima.
2. **Contrastes H1r e H2r no WSCP:**
   - **Interação $I_P$ (H1r):** todos os ICs 95% de $I_P$ cruzaram zero no WSCP (`weighted_class` e `weighted_independent`, tanto no SCIP quanto no CP-SAT).
   - **Diferença entre solvers no efeito de $\rho$ ($\Delta_P$):** no **CP-SAT**, $\rho=0{,}5$ acelerou a prova em `weighted_independent` ($\Delta_P = -2{,}24\text{ s}$, IC 95% $[-4{,}66;\, -0{,}20]$) pela eliminação direta da cópia mais cara; já no **SCIP**, $\rho=0{,}5$ em `weighted_class` aumentou ligeiramente a média ($\Delta_P = +1{,}30\text{ s}$, IC 95% $[0{,}03;\, 2{,}73]$) por conta de alguns outliers na densidade `0.10`.

### 3.2 Comparação Pareada SCIP vs. CP-SAT no WSCP (`120` pares)

- **CP-SAT foi mais rápido na maioria das instâncias (`68/120`, `56,7%`), com mediana inferior (`3,30 s` vs `3,84 s` do SCIP)**, enquanto o SCIP teve média ligeiramente menor (`4,49 s` vs `4,76 s`) por ter menor cauda superior nos casos esparsos (`0.10`).
- **Performance Profile (Dolan & Moré):** CP-SAT lidera em $\tau = 1{,}0$ (**56,7%** vs **43,3%**) e $\tau = 1{,}5$ (**89,2%** vs **74,2%**), e ambos atingem **100%** em $\tau = 4{,}0$.

---

## 4. Síntese Geral das Descobertas (Para o Artigo / Relatório Final)

1. **A estrutura de custos é o divisor de águas dominante:** Instâncias WSCP (`400x1600`, $5\times$ maiores em dimensões) são resolvidas **10× a 100× mais rápido** (`2–8 s`) do que instâncias unitárias (`80x320`, `71–600 s`), porque custos heterogêneos quebram a simetria de objetivo e fortalecem o limite dual.
2. **H1r confirmada no regime unitário (SCIP):** A interação entre densidade e duplicação/diversidade foi altamente significativa ($I_P = +393{,}54\text{ s}$), mostrando que a dificuldade não é aditiva.
3. **H2r confirmada na separação entre primal e prova, com papel decisivo do *presolve*:** Encontrar soluções de qualidade gulosa ($T_G$) levou `< 2 s` em todos os cenários, enquanto provar otimalidade ($T_P$) dominou o custo computacional no regime unitário (`71–600 s`). Porém, sob *presolve* padrão e $n$ fixo, duplicar colunas ($q = n/2$) **acelerou** a prova porque `Nauty`/`sassy` (SCIP) e `DetectDuplicateColumns` (CP-SAT) reduzem o problema efetivo à metade.
4. **Complementaridade entre paradigmas (SCIP vs. OR-Tools CP-SAT):** O **SCIP (MIP)** domina o SCP unitário (`75%` de vitórias, `86,7%` em $\tau=16$), onde cortes lineares e relaxação LP sustentam a prova; já o **OR-Tools CP-SAT** vence a maioria dos casos no WSCP ponderado (`56,7%` de vitórias, mediana `3,30 s`), onde propagação e custos inteiros bem-condicionados aceleram o fechamento.
