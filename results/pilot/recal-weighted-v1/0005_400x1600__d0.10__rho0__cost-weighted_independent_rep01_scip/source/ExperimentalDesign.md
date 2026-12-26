# Experimental Design v1 — Set Cover Problem

Versão: 1.0 (consolidada em 15/12/2026 a partir da proposta v0.3 e do checklist MOA) · Status: **Em revisão para piloto e execução até 20/12**

## 1. Pergunta de Pesquisa e Hipóteses

**Pergunta:** Como características estruturais de instâncias do *Set Cover Problem* (tamanho, densidade, sobreposição, simetria/duplicação e estrutura de custos) influenciam o desempenho computacional de métodos exatos baseados em programação inteira, e quais exercem maior influência sobre a dificuldade de resolução?

- **H1 (Geral) / H1r (Operacional do núcleo):** A dificuldade depende da interação entre propriedades estruturais mais do que de fatores isolados. No núcleo fatorial, testa-se a interação bilateral entre **densidade ($d$)** e **duplicação exata ($\rho$)** sobre o tempo restrito de prova ($Y_P$).
- **H2 (Geral) / H2r (Operacional do núcleo):** Sob controle das demais propriedades, simetria e colunas (quase-)duplicadas degradam mais a prova de otimalidade do que a obtenção de boas soluções. No núcleo, compara-se bilateralmente a diferença de efeito entre famílias no tempo até prova ($\Delta_P$) e no tempo até atingir/superar a referência gulosa ($\Delta_G$), isto é, $C = \Delta_P - \Delta_G$, com decomposição obrigatória de ambas as parcelas.

> **Nota de identificação:** Com $n$ fixo, aumentar a duplicação exata ($\rho = (n - q)/n$) reduz o número de suportes únicos $q$. Portanto, o núcleo compara a intervenção conjunta *(duplicação + redução de diversidade)* e exige atenção ao *presolving* do solver (que no SCIP 10.0.2 executa `Nauty` + `sassy` por padrão).

## 2. Variáveis Independentes (Fatores e Descritores)

| Variável | Papel no núcleo v1 | Definição e controle |
| :--- | :--- | :--- |
| **Densidade ($d$)** | Fator controlado | Cardinalidade constante por coluna $k$, logo $d = k/m$ e $nnz = n \cdot k$ exatos (ex.: $d \in \{0{,}10; 0{,}20\}$). |
| **Duplicação exata ($\rho$)** | Fator controlado | $q$ suportes distintos expandidos em $n$ colunas ($\rho = 0 \Rightarrow q=n$ com mult. 1; $\rho = 0{,}5 \Rightarrow q=n/2$ com mult. 2). |
| **Tamanho ($m, n$)** | Fixado após piloto | Dimensões candidatas de calibração: $(100, 400)$, $(200, 800)$, ajustáveis uma vez em $(50,200)$, $(150,600)$ ou $(400,1600)$. |
| **Estrutura de custos ($c_j$)** | Fator controlado (`D-022`) | **Regime Unitário (`unit`):** $c_j=1$; **Regime Ponderado (`weighted_class` / `weighted_independent`):** custos inteiros em $[1,100]$, mantendo custos iguais por classe de duplicata para preservar equivalência ou independentes para testar quebra de simetria por custo. |
| **Sobreposição e graus** | Descritores medidos | Jaccard médio entre pares de colunas (matriz expandida e suportes únicos), graus de linha (mín/média/dp/máx) e excesso de linhas idênticas. |
| **Quase-duplicação** | Extensão futura (`T04.08`) | Perturbação controlada de $1$–$2$ bits em cópias para evitar remoção trivial no *presolve* sem quebrar cobertura. |

## 3. Variáveis Dependentes (Endpoints e Métricas)

- **Tempo até prova ($T_P$) e tempo até referência gulosa ($T_G$):** medidos em escala monotônica externa (`perf_counter`, `T_G_wall`, `T_P_wall`), com tempo interno do SCIP preservado apenas como diagnóstico (pois o relógio interno do SCIP apresentou saltos de `1 s` na sonda).
- **Desfecho no horizonte comum ($\tau$):** tempo restrito $Y_E = \min(T_E, \tau)$ e indicador $\delta_E \in \{0, 1\}$ para $E \in \{P, G\}$.
- **Qualidade e busca:** `U_final` (incumbente validado), `L_final` (bound dual), `gap_abs`, `gap_rel`, `T_first_wall`, `nodes`, `lp_iterations`, `presolve_s` e redução de variáveis/restrições pós-presolve.
- **Status normalizado:** `optimal`, `timeout_with_solution`, `timeout_without_solution`, `memory_limit`, `interrupted`, `error`, `unexpected_infeasible`, `instrumentation_failure`. Métrica não observada recebe `null` + `missing_reason` (nunca `0`).

## 4. Estimand, Variante e Tarefa do Solver

- **Formulação:** $\min \sum_{j=1}^n c_j x_j$ sujeito a $\sum_{j=1}^n a_{ij} x_j \ge 1 \; (\forall i=1,\dots,m)$ e $x_j \in \{0,1\}$.
- **Referência de "boa solução" sem exigir ótimo conhecido:** heurística gulosa determinística baseada em Chvátal (1979), maximizando novas linhas cobertas por custo com desempate lexicográfico de suporte e índice (`unit-greedy-lex-1`), gerando o alvo $G$. Nunca fornecer $G$ ou a solução gulosa como *warm start* ou *cutoff* ao solver.
- **Invariante de integridade:** em qualquer execução que prove otimalidade, $T_G \le T_P$ e toda solução incumbente/final é verificada fora do solver em aritmética inteira.

## 5. Solvers, Ambiente e Parâmetros

- **Stack definida (Decisões D-021 e D-023):** comparação pareada entre **SCIP / PySCIPOpt** (MIP) e **Google OR-Tools (`CP-SAT`)**, sem MiniZinc.
- **Métricas comparáveis entre paradigmas:** `T_first_wall`, `T_G_wall`, `T_P_wall`, `solve_wall_s`, `U_final`, `L_final`, `gap_abs`, `gap_rel` e `status`. Métricas específicas de paradigma (`nodes` e `lp_iterations` no SCIP; `branches` e `conflicts` no CP-SAT) são registradas nos seus campos próprios sem imputação cruzada.
- **Ambiente verificado localmente:** Windows 11 x64, Python `3.13.2`, `PySCIPOpt 6.2.1` (**SCIP `10.0.2`** / **SoPlex `8.0.2`**, com `Nauty 2.8.8` e `sassy 2.1`) e `ortools` (CP-SAT).
- **Configuração controlada:** `8` *workers* paralelos (`parallel/maxnthreads=8`, `lp/threads=8` no SCIP; `num_workers=8` no CP-SAT; configurável via `--workers` em hardware de 12 CPUs lógicas / ~16 GB RAM), `limits/gap=0`, `limits/absgap=0`, `numerics/feastol=1e-6`, `numerics/dualfeastol=1e-7`, `limits/memory=2048` MB, seeds do solver fixadas em `0`, *presolve*/cortes/simetria no padrão congelado.
- **Registro de recursos no início do experimento:** cada campanha grava `campaign_resources.json` (e cada execução grava `environment.json` + `peak_rss_bytes`) com CPU, RAM física total e disponível no início, *workers* alocados e *time limit*.
- **Limites de tempo:** `300 s` no piloto de calibração (`(100, 400)` e `(150, 600)`, já que `(200, 800)` saturou `120 s` com 1 *worker*); `600 s` na bateria principal.

## 6. Geração de Instâncias e Regras de Controle

Implementada em `src/setcover/factorial.py` (`v0.3.0`, `schema_version=2`):
1. Conferir viabilidade matemática ($1 \le k \le m$, $1 \le q \le \binom{m}{k}$, $qk \ge m$, e $n$ par se $\rho=0{,}5$).
2. Sortear uniformemente $q$ suportes distintos de cardinalidade $k$ por rejeição (teto `100*q` sorteios/tentativa).
3. Rejeitar a tentativa inteira caso a união não cubra todas as $m$ linhas (**sem reparo seletivo**; teto `100` tentativas por ID).
4. Expandir em $n$ colunas conforme $\rho$, embaralhar ordem preservando mapa de classes, recalcular descritores e validar SHA-256 canônico.
5. **Seeds determinísticas:** `derive_seed(master, phase, size, cell, replicate)` via SHA-256 UTF-8 (primeiros 64 bits *big-endian*).

## 7. Benchmarks e Validação Externa

1. **OR-Library (Beasley, 1990) + extensão Vasko et al. (2025):** conjuntos `4`–`6`, `A`–`D`, `NRE`–`NRF` (55 instâncias, $200\times 1000$ a $500\times 5000$, custos $1\text{–}100$, ótimos conhecidos) como núcleo viável de validação externa em WSCP; `NRG`/`NRH` e `NFG` como referência de fronteira.
2. **MIPLIB 2017 via `MIPLIBing`:** piloto exploratório filtrando tag `set_covering` e separando instâncias puras de SCP de MIPs mistos gerais para avaliar adequação e diversidade realista (`A-009`).

## 8. Delineamento Fatorial e Réplicas

- **Piloto de calibração:** 2 tamanhos candidatos (`(100,400)` e `(150,600)`) × 2 densidades × 2 níveis de $\rho$ × 2 regimes de custo (`unit`, `weighted_class`) × 2 réplicas = 32 instâncias executadas em ambos os solvers (**SCIP** e **CP-SAT**, `workers=8`), com limite de `300 s`.
- **Bateria principal:** 4 células ($2 \times 2$) × 2 regimes de custo (`unit` e `weighted_class`, opcionalmente `weighted_independent`) × 20 réplicas (ou 10 se orçamento exigir), executadas pareadamente em **SCIP** e **CP-SAT** (`600 s`). Ordem aleatorizada em blocos balanceados por célula.

## 9. Plano de Análise Estatística

1. **Auditoria de completude e censura:** contabilizar por célula todas as tentativas geradas, rejeições, falhas técnicas, curvas acumuladas de ocorrência de $T_G$ e $T_P$, e proporção de eventos no *presolve*.
2. **Contrastes pré-especificados (em segundos restritos ao horizonte $\tau$):**
   - Interação H1r: $I_P = [\bar{Y}_P(d_H, 0{,}5) - \bar{Y}_P(d_H, 0)] - [\bar{Y}_P(d_L, 0{,}5) - \bar{Y}_P(d_L, 0)]$.
   - Decomposição H2r: $C = \Delta_P - \Delta_G$, sempre reportando $\Delta_P$ e $\Delta_G$ separadamente.
3. **Comparação entre solvers (D-023):** *performance profiles* de Dolan & Moré (2002) em razão de tempo $T_P$ e $T_G$, testes pareados de Wilcoxon *signed-rank* (mesmas instâncias entre SCIP e CP-SAT) e taxas de resolução até $\tau$.
4. **Incerteza auxiliar:** *bootstrap* estratificado por célula (10.000 reamostragens da instância inteira, IC 95% e 97,5% Bonferroni para $I_P$ e $C$), com análise de sensibilidade *leave-one-out* e salvaguarda descritiva caso haja $< 15$ observações válidas ou $< 5$ eventos/censuras em células mistas.

## 10. Plano de Reprodutibilidade

- **Versionamento:** código (`src/setcover/`), testes (`tests/`), configurações (`experiments/configs/`), dependências congeladas (`requirements-lock.txt`), protocolo e `DecisionLog.md` no GitHub.
- **Imutabilidade de execuções:** cada execução grava diretório exclusivo com `attempt.json`, `instance.json`, `reference.json`, `source/` (snapshot do código), `environment.json`, `effective.set`, `model.cip`, `solver.log`, `events.jsonl`, `result.json` e `completion.json` com SHA-256 de todos os arquivos.
- **Dados pesados fora do Git:** `data/raw/`, `data/generated/`, `data/processed/`, `results/pilot/` e `results/main/` são ignorados pelo Git e acompanhados por manifestos versionados e backup externo antes da bateria principal.
