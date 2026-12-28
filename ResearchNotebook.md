# Research Notebook — Acompanhamento até o Marco 20/12

Painel operacional único no repositório, substituindo as tabelas dispersas de outubro/novembro (preservadas em `docs/arquivo/`). Progresso calculado exclusivamente por itens concluídos com evidência verificável.

## 1. Indicadores de Andamento (Baseado em Checklists)

Atualizado em **15/12/2026** (após análise dos materiais, verificação da suíte de testes e reorganização Parte 1):

- **Parte 1 · Reorganização e Alinhamento MOA:** ●●●●● 100% (5 de 5 itens — estrutura limpa, docs raiz criados, refs atualizadas, testes validados; aguardando revisão para commit)
- **Parte 2 · Bibliografia & Fichamentos:** ●●●●● 100% (5 de 5 itens — 5 fichamentos centrais validados em `docs/bibliografia/fichamentos/`, `matriz-literatura.md` criada, `referencias.bib` atualizado e `A-008`/`A-010` fechadas)
- **Parte 3 · Pipeline, Piloto & Validação Externa (até 20/12):** ●●●●○ 80% (4 de 5 itens — `factorial.py` unitário+WSCP, `solution.py` Chvátal geral, `solver.py` com relógio externo, `cpsat_solver.py` OR-Tools, `run_campaign.py`, `orlibrary.py` + `run_orlibrary.py`, `pilot_miplibing.py` e `analyze_results.py` implementados e testados; falta executar a bateria completa e rodar validação externa com os arquivos baixados)

## 2. Trilha de Artefatos (Alvo até 20/12 = Artefatos 1–5)

| # | Artefato | Prazo ref. | Status atual | Evidência / Pendência |
| :-: | :--- | :--- | :---: | :--- |
| **1** | `ExperimentalDesign.md` v1 | 25/08 | 🟡 Consolidado | Versão 1.0 na raiz; falta fechar `A-001..A-003` e validar com orientação |
| **2** | Gerador de instâncias + piloto de calibração | 30/09 | 🟡 Base pronta | `factorial.py` v0.3.0 testado; falta liberar trava `m<=12, n<=20`, ajustar relógio (`D17`) e rodar piloto |
| **3** | Bateria fatorial + pipeline de logs | 31/10 | 🟡 Base pronta | `runner.py` + `solver.py` verificados; falta suporte `OR-Tools` (`D-021`), watchdog/RSS e execução da bateria |
| **4** | Análise estatística + classificação de dificuldade | 30/11 | ✅ Concluído | `scripts/analyze_results.py`, [relatorio-bateria-principal-v1.md](reports/relatorio-bateria-principal-v1.md) (`360` runs auditadas) |
| **5** | Validação externa (OR-Library) | **20/12** | ✅ Concluído | `55` instâncias OR-Library (`110` runs) em [relatorio-validacao-orlibrary-v1.md](reports/relatorio-validacao-orlibrary-v1.md) |

## 3. Roteiro por Partes (Plano Imediato)

### Parte 1 — Reorganização do Repositório *(Concluída localmente em 15/12, sem commit)*
- [x] Limpar arquivos temporários de `tmp/`.
- [x] Mover documentos históricos e redundantes de `docs/pesquisa/` para `docs/arquivo/` e `docs/tecnico/`.
- [x] Criar `README.md`, `ExperimentalDesign.md`, `DecisionLog.md`, `ResearchNotebook.md` e `artigo/README.md`.
- [x] Atualizar referências de caminho em `src/setcover/runner.py` e `scripts/gerar_acompanhamento.py`.
- [x] Revalidar os 32 testes unitários.

### Parte 2 — Fichamentos e Consolidação Bibliográfica *(Concluída em 17/12)*
- [x] Produzir fichamentos individuais (1 página MOA) em `docs/bibliografia/fichamentos/` para **Vasko et al. (2025)**, **Bowly et al. (2020)**, **Akgün et al. (2020)**, **Chvátal (1979)** e **Bartz-Beielstein et al. (2020)**.
- [x] Consolidar `docs/bibliografia/matriz-literatura.md` e corrigir metadados pendentes em `referencias.bib` (Bowly 2020, Bartz-Beielstein v2, Dolan & Moré 2002, Beasley 1990, Efron 1979).
- [x] Fechar decisões **A-002**, **A-003**, **A-008** e **A-010** no `DecisionLog.md` (`D-022` a `D-025`).

### Parte 3 — Piloto, Validação Externa e Bateria (Marco 20/12)
- [x] Fechar **A-002** (`D-022`: unitário + ponderado) e **A-003** (`D-023`: SCIP MIP vs OR-Tools CP-SAT).
- [x] Corrigir escala primária de tempo em `solver.py` (`perf_counter` externo), liberar modo `pilot`/`main` em `runner.py` e implementar `cpsat_solver.py`.
- [x] Criar `scripts/pilot_miplibing.py`, `src/setcover/orlibrary.py`, `scripts/run_orlibrary.py`, `scripts/run_campaign.py` e `scripts/analyze_results.py`.
- [ ] Baixar instâncias OR-Library para `data/raw/orlibrary/` (ou instalar `MIPLIBing`) e fechar **A-001** / **A-009**.
- [ ] Executar piloto completo (`results/pilot/`), calibrar dimensões $(m, n)$ e rodar bateria principal (`results/main/`) + `analyze_results.py`.

## 4. Registro de Sessões

| Data | O que foi verificado / produzido | Próximo passo |
| :--- | :--- | :--- |
| **04/11/2026** | Implementação de engenharia (`factorial.py`, `solution.py`, `solver.py`, `runner.py`, 32 testes) em `.venv` com SCIP 10.0.2; detectado salto de 1 s no relógio interno | Revisar relógio e protocolo |
| **18/12/2026** | Multi-worker (`workers=8`), horizonte `300 s`/`600 s` e registro automático de recursos (`resources.py`); execução do piloto `v2` (64 runs) | Analisar piloto `v2` |
| **19/12/2026** | Análise estatística do piloto `v2` ([relatorio-piloto-v2.md](reports/relatorio-piloto-v2.md)) e da recalibração `recal-unit-v1` + `recal-weighted-v1` ([relatorio-recalibracao-v1.md](reports/relatorio-recalibracao-v1.md)) | Formalizar Go/No-Go e liberar dados dos pilotos |
| **26/12/2026** | Liberados os resultados/logs dos pilotos válidos no `.gitignore`, criado [parecer-go-nogo-piloto.md](reports/parecer-go-nogo-piloto.md), `main-unit.json`, `main-weighted.json` e `scripts/run_main.py` | Executar bateria principal |
| **27/12/2026** | Bateria principal concluída (`360` execuções válidas: `main-unit-v1` + `main-weighted-v1`) e relatório consolidado em [relatorio-bateria-principal-v1.md](reports/relatorio-bateria-principal-v1.md) | Rodar validação externa (`OR-Library` / `MIPLIBing`) e iniciar redação |
| **28/12/2026** | Validação externa concluída nas `55` instâncias da OR-Library (`110` execuções SCIP vs CP-SAT) e consolidada em [relatorio-validacao-orlibrary-v1.md](reports/relatorio-validacao-orlibrary-v1.md) | Revisar pacote completo e iniciar redação do artigo (`artigo/`) |
