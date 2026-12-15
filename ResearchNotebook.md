# Research Notebook — Acompanhamento até o Marco 20/12

Painel operacional único no repositório, substituindo as tabelas dispersas de outubro/novembro (preservadas em `docs/arquivo/`). Progresso calculado exclusivamente por itens concluídos com evidência verificável.

## 1. Indicadores de Andamento (Baseado em Checklists)

Atualizado em **15/12/2026** (após análise dos materiais, verificação da suíte de testes e reorganização Parte 1):

- **Parte 1 · Reorganização e Alinhamento MOA:** ●●●●● 100% (5 de 5 itens — estrutura limpa, docs raiz criados, refs atualizadas, testes validados; aguardando revisão para commit)
- **Parte 2 · Bibliografia & Fichamentos:** ●○○○○ 20% (1 de 5 itens — 12 PDFs inventariados e 4 artigos centrais analisados; faltam os arquivos individuais em `docs/bibliografia/fichamentos/` e `matriz-literatura.md`)
- **Parte 3 · Pipeline, Piloto & Validação Externa (até 20/12):** ●●○○○ 40% (2 de 5 itens — gerador v0.3 + modelo SCIP/verificador + 32 testes aprovados; faltam ajuste do relógio externo, piloto `MIPLIBing` / parser OR-Library, bateria fatorial e análise)

## 2. Trilha de Artefatos (Alvo até 20/12 = Artefatos 1–5)

| # | Artefato | Prazo ref. | Status atual | Evidência / Pendência |
| :-: | :--- | :--- | :---: | :--- |
| **1** | `ExperimentalDesign.md` v1 | 25/08 | 🟡 Consolidado | Versão 1.0 na raiz; falta fechar `A-001..A-003` e validar com orientação |
| **2** | Gerador de instâncias + piloto de calibração | 30/09 | 🟡 Base pronta | `factorial.py` v0.3.0 testado; falta liberar trava `m<=12, n<=20`, ajustar relógio (`D17`) e rodar piloto |
| **3** | Bateria fatorial + pipeline de logs | 31/10 | 🟡 Base pronta | `runner.py` + `solver.py` verificados; falta suporte `OR-Tools` (`D-021`), watchdog/RSS e execução da bateria |
| **4** | Análise estatística + classificação de dificuldade | 30/11 | ⚪ Não iniciado | Scripts de análise (`Y_E`, $I_P$, $C = \Delta_P - \Delta_G$, bootstrap) dependem dos logs da bateria |
| **5** | Validação externa (OR-Library + aplicação / MIPLIB) | **20/12** | ⚪ Não iniciado | Falta piloto `MIPLIBing` (`set_covering`), parser OR-Library e escolha de aplicação (`A-001`) |

## 3. Roteiro por Partes (Plano Imediato)

### Parte 1 — Reorganização do Repositório *(Concluída localmente em 15/12, sem commit)*
- [x] Limpar arquivos temporários de `tmp/`.
- [x] Mover documentos históricos e redundantes de `docs/pesquisa/` para `docs/arquivo/` e `docs/tecnico/`.
- [x] Criar `README.md`, `ExperimentalDesign.md`, `DecisionLog.md`, `ResearchNotebook.md` e `artigo/README.md`.
- [x] Atualizar referências de caminho em `src/setcover/runner.py` e `scripts/gerar_acompanhamento.py`.
- [x] Revalidar os 32 testes unitários.

### Parte 2 — Fichamentos e Consolidação Bibliográfica *(Próxima)*
- [ ] Produzir fichamentos individuais (1 página MOA) em `docs/bibliografia/fichamentos/` para **Vasko et al. (2025)**, **Bowly et al. (2020)**, **Akgün et al. (2020)**, **Chvátal (1979)** e **Bartz-Beielstein et al. (2020)**.
- [ ] Consolidar `docs/bibliografia/matriz-literatura.md` e corrigir metadados pendentes em `referencias.bib` (Bowly 2020, Bartz-Beielstein v2, Vazirani 2001/2003).
- [ ] Fechar decisões **A-008** e **A-010** no `DecisionLog.md` (migrar para `D-022`/`D-023`).

### Parte 3 — Piloto, Validação Externa e Bateria (Marco 20/12)
- [ ] Fechar **A-001** (aplicação/MIPLIB), **A-002** (unitário vs WSCP) e **A-003** (papel do `OR-Tools` junto ao `SCIP`).
- [ ] Corrigir escala primária de tempo em `solver.py` (`perf_counter` externo), remover trava `m<=12, n<=20` para modo piloto/campanha e adicionar medição básica de RSS/watchdog.
- [ ] Criar `scripts/pilot_miplibing.py` (testar `set_covering` na MIPLIB 2017) e importador **OR-Library** (`scripts/` ou `src/setcover/`).
- [ ] Executar piloto de calibração (`results/pilot/`), congelar parâmetros, rodar bateria principal (`results/main/`) e gerar tabelas/figuras de análise (`I_P`, `C`, curvas de ocorrência e validação externa).

## 4. Registro de Sessões

| Data | O que foi verificado / produzido | Próximo passo |
| :--- | :--- | :--- |
| **04/11/2026** | Implementação de engenharia (`factorial.py`, `solution.py`, `solver.py`, `runner.py`, 32 testes) em `.venv` com SCIP 10.0.2; detectado salto de 1 s no relógio interno | Revisar relógio e protocolo |
| **15/12/2026** | Análise completa do acervo + buscas externas (`MIPLIBing`, OR-Library, refs ausentes) no artefato de conhecimento; Parte 1 de reorganização do repositório executada (sem commit) | Revisar reorganização + confirmar papel exato do OR-Tools (`A-003`) e iniciar Parte 2 (fichamentos) |
