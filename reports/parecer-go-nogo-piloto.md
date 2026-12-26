# Parecer Go/No-Go — Pilotos de Calibração e Liberação da Bateria Principal

**Data:** 26/12/2026 · **Solicitante:** Felipe Elgenneni · **Avaliação:** Ana Cristina Santos (Orientação)  
**Status:** 🟡 **Aguardando parecer formal da orientação antes de executar a bateria principal (`main`)**

---

## 1. Registro de Transparência e Rastreabilidade

- O piloto inicial (`v2`, 64 execuções) foi executado em `18/12/2026` e a recalibração (`recal-unit-v1`, 32 execuções; `recal-weighted-v1`, 64 execuções) foi executada em `19/12/2026`, **sem o envio prévio previsto para 14/12**.
- Para regularizar a rastreabilidade exigida pelo Método de Orientação por Artefatos (MOA), todos os **dados brutos, logs (`solver.log`, `events.jsonl`, `result.json`, `environment.json`), CSVs e relatórios** de `v2`, `recal-unit-v1` e `recal-weighted-v1` foram liberados do `.gitignore` (mantendo apenas o piloto abortado `v1/` ignorado) e consolidados nos relatórios:
  - [relatorio-piloto-v2.md](relatorio-piloto-v2.md) (`results/pilot/v2/`)
  - [relatorio-recalibracao-v1.md](relatorio-recalibracao-v1.md) (`results/pilot/recal-unit-v1/` e `results/pilot/recal-weighted-v1/`)

---

## 2. Checklist Objetivo de Prontidão (Critérios MOA)

| Critério | Evidência verificada | Situação |
| :--- | :--- | :---: |
| **1. Suíte de verificação e integridade** | 40/40 testes unitários aprovados (`unittest`, incluindo verificador externo, gerador unitário/ponderado, SCIP e OR-Tools CP-SAT) | ✅ Atendido |
| **2. Escala temporal e recursos registrados** | Relógio monotônico externo (`QueryPerformanceCounter`, `1e-7 s`) como primário; `campaign_resources.json` e `peak_rss_bytes` gravados (`12` CPUs, `15,69 GB` RAM, `workers=8`) | ✅ Atendido |
| **3. Calibração — Regime Unitário (`unit`)** | `80x320` ficou na zona de transição: SCIP provou `7/8` (`27,4–282,2 s`), CP-SAT provou `3/8` (`~160,7 s`); `T_G < 1,1 s` em 100% | ✅ Atendido |
| **4. Calibração — Regime Ponderado (`weighted`)** | `400x1600` provou `100%` em até `16,3 s`, já exibindo inversão SCIP vs CP-SAT (`62,5%` CP-SAT) e interações H1r significativas | ✅ Atendido |
| **5. Dados brutos e logs acessíveis** | `.gitignore` atualizado liberando `results/pilot/v2`, `recal-unit-v1` e `recal-weighted-v1` | ✅ Atendido |
| **6. Validação da Orientação (Go/No-Go)** | Revisão pela Profa. Ana Cristina Santos para autorizar o congelamento e execução da bateria principal (`main`) | 🟡 Pendente |

---

## 3. Recomendação Técnica e Escopo Proposto para `GO`

**Recomendação:** **GO** para a bateria principal, condicionado ao aceite da orientação nos três pontos abaixo:

1. **Congelamento das configurações principais (`main-unit.json` e `main-weighted.json`):**
   - **`main-unit`:** `80x320`, `d ∈ {0.10, 0.20}`, `rho ∈ {0, 0.5}`, `15` réplicas/célula (`60` instâncias × `2` solvers = `120` execuções), `workers=8`, `tau = 600 s`.
   - **`main-weighted`:** `400x1600`, `d ∈ {0.10, 0.20}`, `rho ∈ {0, 0.5}`, `{weighted_class, weighted_independent}`, `15` réplicas/célula (`120` instâncias × `2` solvers = `240` execuções), `workers=8`, `tau = 300 s`.
2. **Limitação conhecida sobre simetria e *presolve*:** Como observado nos pilotos, `rho=0.5` com `n` fixo reduz suportes únicos ($q = n/2$) e ambos os solvers eliminam colunas duplicadas no *presolve*, acelerando a prova (`Delta_P < 0`). O texto final reportará o efeito conjunto (*duplicação + redução de diversidade sob presolve padrão*).
3. **Validação externa:** Rodar `run_orlibrary.py` (após baixar os `.txt` em `data/raw/orlibrary/`) e `pilot_miplibing.py` em paralelo à bateria principal.

---

## 4. Registro de Decisão da Orientação

- **Parecer:** `[ ] GO (autorizado)` · `[ ] GO com ajustes` · `[ ] NO-GO`
- **Data da revisão:** `____/____/2026`
- **Observações da orientação:** *(preencher após reunião/revisão)*
