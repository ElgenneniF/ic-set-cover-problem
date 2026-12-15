# Matriz de Literatura e Justificativa da Lacuna

Consolidado em **15/12/2026** a partir dos PDFs inspecionados localmente (`docs/bibliografia/fichamentos/`) e das referências metodológicas complementares. Distingue explicitamente o que cada trabalho **Controla (C)** na geração, **Mede (M)** como descritor ou **Não trata (—)**.

## 1. Matriz Comparativa

| Trabalho | Problema | Método / Solvers | Tamanho | Densidade | Sobreposição | Simetria / Duplicação | Estrutura de Custos | Separação Primal vs Prova |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Vasko et al. (2025)** | WSCP | Exato (Gurobi 10, CPLEX 22) | **C** | **C** (2%, 5%) | — | — | Fixo $[1,100]$ | — (só tempo até ótimo) |
| **Beasley (1990) / OR-Library** | WSCP | Heurísticas / Exatos | **C** | **C** (2%–20%) | — | — | Fixo $[1,100]$ | — |
| **Bowly et al. (2020)** | LP contínuo | Simplex / Barreira (CLP) | **C** | **C** | — (graus $p_v,p_c$) | — | **C** (folga comp.) | N/A (LP contínuo) |
| **Akgün et al. (2020)** | TP, PPP, WLP, CVRP | CP (`Chuffed`) vs MIP (`CPLEX`) | **C** (`irace`) | — | — | — | Depende da classe | — (tempo total) |
| **Chvátal (1979)** | WSCP | Heurística gulosa (teórico) | — | — | — | — | Teórico $c_j>0$ | — (razão $H(d)$) |
| **Perez et al. (2018)** | LOP, QAP, PFSP | Busca local | **C** | — | — | — | U.a.r. | — |
| **Bartz-Beielstein et al. (2020)** | Benchmarking geral | Metodologia / Estatística | Diretriz | Diretriz | Diretriz | Diretriz | Diretriz | **M** (*fixed-target* vs *budget*) |
| **Contardo & Hertz (2021)** | SCP geométrico | Exato (Laguerre–Voronoi) | **C** | — | Implícito (raios) | — | Unitário | — |
| **Shafi et al. (2025)** | SCP | GNN + MIP | **C** | **M** | — | — | Unitário/WSCP | **M** (aceleração primal) |
| **Esta IC (2026–2027)** | **SCP e WSCP** | **SCIP (MIP) vs OR-Tools (CP-SAT)** | **C** (piloto) | **C** | **M** (Jaccard) | **C** (duplicação $\rho$) | **C** (unitário vs $[1,100]$) | **C** ($T_G$ vs $T_P$) |

## 2. Parágrafo de Lacuna e Contribuição (Rastreável)

Embora a literatura de *Set Cover* disponha de benchmarks clássicos como a OR-Library (Beasley, 1990) e extensões recentes para calibração de porte e densidade em solvers MIP modernos (Vasko et al., 2025), esses conjuntos baseiam-se em geração aleatória uniforme que, como demonstrado em otimização combinatória por Perez et al. (2018) e para programação linear por Bowly et al. (2020), não controla propriedades estruturais como sobreposição, duplicação/simetria de colunas ou variação sistemática de custos (unitário vs. ponderado). Paralelamente, estudos comparativos entre paradigmas como Akgün et al. (2020) e diretrizes de benchmarking (Bartz-Beielstein et al., 2020) mostram a importância de instâncias graduadas e de separar métricas de obtenção de soluções de qualidade das de prova de otimalidade. Esta pesquisa contribui com um gerador paramétrico controlado e reprodutível para SCP e WSCP, um estudo fatorial cruzando densidade, duplicação e estrutura de custos em **SCIP** e **OR-Tools (CP-SAT)** com registro separado de tempo até referência gulosa ($T_G$, Chvátal, 1979) e tempo até prova ($T_P$), além de validação externa na **OR-Library** e em instâncias `set_covering` da **MIPLIB 2017**.
