# Decision Log — IC Set Cover Problem

Registro único de decisões metodológicas e técnicas. Consolida o **Canvas de Decisões MOA** (`D-001..D-019`, `A-001..A-010`), as decisões do ciclo de engenharia (`D01..D18`, arquivadas em `docs/arquivo/decisoes.md`) e o alinhamento atual.

**Status:** `✅` refletido nos artefatos · `🟡` pendente de implementação/revisão · `🔄` substituído por decisão posterior

---

## Decisões Tomadas (Canvas MOA + Alinhamento Atual)

| ID | Data | Decisão e Motivo | Impacto / Artefatos | Status |
| :--- | :--- | :--- | :--- | :---: |
| **D-001** | 11/08 | Transição da orientação da IC para Ana Cristina Santos | `README.md`, Plano de trabalho | ✅ |
| **D-002** | 11/08 | Separar CONIC 2026 (Frontera / Terras Raras) da IC de SCP | `ResearchNotebook.md`, `artigo/` | ✅ |
| **D-003** | 11/08 | Eixo de comparação centrado em simetria/duplicação e densidade | `ExperimentalDesign.md` | ✅ |
| **D-004** | 11/08 | Stack inicial: MiniZinc + Google OR-Tools | 🔄 Substituída por **D-021** | 🔄 |
| **D-005** | 11/08 | Instâncias estratificadas simples × médio × complexo | 🔄 Substituída por **D-016** | 🔄 |
| **D-006** | 11/08 | Contextos candidatos: aeroportos, antivírus, M06 | Ver **A-001** | 🟡 |
| **D-007** | 12/08 | Pergunta reformulada para foco explicativo (*"quais exercem maior influência"*) | `README.md`, `ExperimentalDesign.md` | ✅ |
| **D-008** | 12/08 | Formalização de H1 e H2 falsificáveis (operacionalizadas como H1r/H2r em `v0.3`) | `ExperimentalDesign.md` | ✅ |
| **D-009** | 12/08 | Escalonamento passa a família de validação externa de realismo | `ExperimentalDesign.md`, `data/` | ✅ |
| **D-010** | 12/08 | Experimental Design antes da bateria principal | `ExperimentalDesign.md` | ✅ |
| **D-011** | 12/08 | Seis critérios de sucesso como referência de acompanhamento | `ResearchNotebook.md` | ✅ |
| **D-012** | 12/08 | Um artefato verificável por reunião, versionado no repositório | `ResearchNotebook.md` | ✅ |
| **D-013** | 12/08 | Estratégia de publicação: SBPO 2027 (principal) e CPAIOR (referência) | `artigo/README.md` | ✅ |
| **D-014** | 12/08 | Não perseguir full paper do CPAIOR 2027 (prazo dez/2026) | `artigo/README.md` | ✅ |
| **D-015** | 12/08 | Mirar trilha de extended abstract do CPAIOR (~mar/2027) | `artigo/README.md` | ✅ |
| **D-016** | 12/08 | Dificuldade classificada empiricamente a partir de piloto (não por $m, n$) | `ExperimentalDesign.md` | ✅ |
| **D-017** | 12/08 | Renomear "Resultados Preliminares" para "Hipóteses de trabalho" | `README.md`, `ExperimentalDesign.md` | ✅ |
| **D-018** | 12/08 | Recomendar formalização de plano de trabalho revisado com a coordenação | Pendência administrativa | 🟡 |
| **D-019** | 12/08 | Criação do repositório com Ana e Leandro Mundim como colaboradores | Repositório GitHub | ✅ |
| **D-020** | 15/12 | **Reorganização do repo pelo MOA e escopo até o marco de 20/12 (Artefatos 1–5):** limpar `tmp/`, arquivar docs redundantes em `docs/arquivo/`, centralizar na raiz sem commits automáticos | `README.md`, `ExperimentalDesign.md`, `ResearchNotebook.md`, `docs/arquivo/` | ✅ |
| **D-021** | 15/12 | **Stack definitiva: SCIP/PySCIPOpt + OR-Tools CP-SAT (sem MiniZinc):** mantém base verificada do SCIP e compara diretamente com `OR-Tools CP-SAT` em métricas comuns *(substitui D-004)* | `ExperimentalDesign.md`, `requirements.txt`, `src/setcover/` | ✅ |
| **D-022** | 17/12 | **Dois regimes de custo (Unitário e Ponderado/WSCP):** Experimento 1 com $c_j=1$ (isola duplicação/densidade); Experimento 2 com custos $[1,100]$ (`weighted_class` e `weighted_independent`) para comparar efeito da estrutura de custos e alinhar à OR-Library *(fecha A-002)* | `ExperimentalDesign.md`, `factorial.py`, `solution.py` | ✅ |
| **D-023** | 17/12 | **Comparação acadêmica entre paradigmas (SCIP MIP vs OR-Tools CP-SAT):** comparação pareada por instância usando relógio monotônico externo (`perf_counter`), `T_G_wall`, `T_P_wall`, `U_final`, `L_final`, `gap` e *performance profiles* de Dolan & Moré (2002) *(fecha A-003)* | `ExperimentalDesign.md`, `cpsat_solver.py`, `solver.py` | ✅ |
| **D-024** | 17/12 | **Definição oficial MIPLIB 2017 (`easy`/`hard`/`open`):** `easy` (< 1 h *default*), `hard` (factível, sem prova em 1 h), `open` (ótimo desconhecido, `*`) *(fecha A-008)* | `ExperimentalDesign.md` | ✅ |
| **D-025** | 17/12 | **Propriedades controláveis de Bowly et al. (2020) e limites no SCP:** codificação primal-dual sofre degenerescência (32,5% em LP) e não garante otimalidade em SCP binário sem folga complementar nas linhas *(fecha A-010)* | `docs/bibliografia/fichamentos/bowly-2020.md` | ✅ |
| **D-026** | 18/12 | **Paralelismo controlado (`workers=8`), horizonte `300 s`/`600 s` e registro de recursos no início:** após observar timeouts em `120 s` com 1 thread (`200x800`), adota-se `8` workers (em CPU de 12 threads / 15,7 GB RAM), piloto com `(100,400)` e `(150,600)` a `300 s`, principal a `600 s`, e captura automática de hardware/RAM/threads em `campaign_resources.json` e `environment.json` | `ExperimentalDesign.md`, `resources.py`, `pilot.json`, `main.json` | ✅ |
| **D-027** | 26/12 | **Disponibilização dos dados brutos dos pilotos e formalização do parecer Go/No-Go:** `.gitignore` ajustado para versionar `results/pilot/v2`, `recal-unit-v1` e `recal-weighted-v1` (mantendo `v1/` abortado ignorado); criado `reports/parecer-go-nogo-piloto.md` e configs candidatas `main-unit.json` / `main-weighted.json` aguardando aprovação da orientação (`A-011`) | `.gitignore`, `reports/parecer-go-nogo-piloto.md`, `experiments/configs/` | 🟡 |

---

## Resumo das Decisões Técnicas de Engenharia (`D01`–`D18`, out–nov/2026)

*Detalhamento histórico completo preservado em [docs/arquivo/decisoes.md](docs/arquivo/decisoes.md).*

- **D01–D06 (21/10):** Separação inicial de pastas; gerador v0.1 (`demo.json`) garantindo apenas factibilidade plantada (visto que $c = A^T y + r$ sem folga complementar nas linhas não garante otimalidade).
- **D07–D11 (28/10):** Planejamento ajustado a 4 h/semana; estudo nuclear reduzido a 2 fatores (densidade e duplicação exata); inventário de 12 PDFs e 13 entradas BibTeX.
- **D12–D13 (04/11):** Especificação exploratória `v0.3`: $c_j=1$, peso constante $k$, intervenção conjunta duplicação/diversidade, alvo guloso ($T_G$), tempo restrito $Y_E = \min(T_E, \tau)$, contrastes $I_P$ e $C = \Delta_P - \Delta_G$.
- **D14–D18 (04/11):** Preservar `generator.py` (esquema 1) e adicionar `factorial.py` (`v0.3.0`, esquema 2); Python 3.13.2 + PySCIPOpt 6.2.1 (SCIP 10.0.2/SoPlex 8.0.2); trava de engenharia (`m<=12, n<=20`, 5 s); **alerta técnico D17**: relógio interno do SCIP saltando de 1 em 1 s → recomendação de adotar o relógio monotônico externo (`perf_counter`) como escala primária.

---

## Decisões em Aberto (`A-001`–`A-010`)

| ID | Questão | Status / Evidência levantada até 15/12 | Próxima ação |
| :--- | :--- | :--- | :--- |
| **A-001** | Contexto de aplicação (aeroportos / antivírus / M06) | Se não houver matriz real fechada até 20/12, usar subconjunto puro `set_covering` da MIPLIB 2017 (`MIPLIBing`) + OR-Library | Confirmar disponibilidade de dados reais ou fechar via `MIPLIBing` |
| **A-002** | SCP clássico ($c=1$) ou ponderado (WSCP)? | → **D-022** (ambos os regimes serão executados) | — |
| **A-003** | Papel exato do OR-Tools junto ao SCIP/PySCIPOpt | → **D-023** (comparação pareada SCIP MIP vs OR-Tools CP-SAT) | — |
| **A-004** | Nº de réplicas por célula do fatorial | Candidato em `ExperimentalDesign.md`: 3 no piloto, 20 (ou 10) na principal | Calibrar após piloto |
| **A-005** | Limite de tempo por execução | Candidato: `120 s` (piloto), `600 s` (principal) | Calibrar após piloto e corrigir escala de relógio (`D17`) |
| **A-006** | Autoria do artigo do CONIC | Projeto Frontera / Terras Raras separado (`D-002`) | Pendência externa |
| **A-007** | Veículo definitivo de publicação | SBPO 2027 (alvo principal), CPAIOR 2027 ext. abstract (secundário) | Decidir após resultados |
| **A-008** | Definição oficial `easy / hard / open` da MIPLIB 2017 | → **D-024** | — |
| **A-009** | Adequação da MIPLIB 2017 como benchmark externo de SCP | `thserra/MIPLIBing` filtra `tags=["set_covering"]` (~200 instâncias pós-presolve, muitas mistas) | Rodar script piloto `MIPLIBing` para contar instâncias *puras* de SCP |
| **A-010** | Propriedades controláveis em Bowly et al. (2020) | → **D-025** | — |
| **A-011** | Aprovação formal Go/No-Go da orientação para executar a bateria principal (`main-unit` e `main-weighted`) | Parecer consolidado em [parecer-go-nogo-piloto.md](reports/parecer-go-nogo-piloto.md) | Revisar com Ana Cristina Santos antes de rodar `scripts/run_main.py` |
