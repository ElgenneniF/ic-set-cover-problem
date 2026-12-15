# Fichamento — Bartz-Beielstein et al. (2020): Benchmarking in Optimization: Best Practice and Open Issues

Estado: **validado (consulta estruturada das seções centrais)** | Responsável: Felipe / Apoio IA | Data: 15/12/2026

- **Referência completa, DOI/URL e versão:** Bartz-Beielstein, T., Doerr, C., van den Berg, D., Bossek, J., Chandrasekaran, S., Eftimov, T., Fischbach, A., Kerschke, P., La Cava, W., López-Ibáñez, M., Malan, K. M., Moore, J. H., Naujoks, B., Orzechowski, P., Volz, V., Wagner, M., & Weise, T. (2020). *Benchmarking in Optimization: Best Practice and Open Issues*. arXiv:2007.03488v2 (18 dez 2020, 50 pp.). DOI: `10.48550/arXiv.2007.03488`.
- **Arquivo original e SHA-256:** [2007.03488v2.pdf](../fontes/pdfs/2007.03488v2.pdf) · `f3b4bd21a424a971ee9bb724cc0414d6a41e6e01aa582e0b8af6685482180117`.
- **Pergunta e contribuição:** Compilar diretrizes consensuais para estudos empíricos em otimização em torno de **oito tópicos essenciais**: metas, problemas, algoritmos, medidas de desempenho, análise, delineamento experimental, apresentação e reprodutibilidade (Resumo, p. 1; Seção 10, p. 35).
- **Modelo, método e backend:** Survey metodológico multidisciplinar (originado no Dagstuhl Seminar 19431, p. 5).
- **Instâncias e procedência:** Revisa suítes discretas, contínuas e restritas, destacando desejabilidade de conjuntos *diversos, representativos, escaláveis/ajustáveis e com ótimos conhecidos* (Seção 3.1, p. 12) e análise de espaço de instâncias (Seção 3.2, pp. 12–13).
- **Propriedades controladas / medidas:** Distingue fatores do problema vs fatores do algoritmo (Seção 7.3, pp. 30–31) e recomenda desenhos fatoriais em vez de *One-Factor-at-a-Time* (OFAT) para capturar interações (Seção 7.2, p. 30).
- **Métricas, protocolo e tratamento de falhas:** Distingue cortes *fixed-budget* vs *fixed-target* e comportamento *anytime* (Seção 5, Fig. 2, pp. 19–20); discute tempo de CPU/relógio vs métricas independentes de máquina (Seção 5.1, pp. 19–20), PAR/PQR para timeouts (Seção 5.3, p. 22) e *performance profiles* de Dolan & Moré (2002) (Seção 6.2.3, p. 24).
- **Resultados relevantes (Diretrizes aplicáveis):**
  - Evitar sobreajuste a benchmarks estáticos e limitar afirmações de generalização ao escopo testado (NFLT, Seção 1, pp. 4–6).
  - Análise em 3 níveis: **EDA** (gráficos + sumários) → **Confirmatória** (testes não-paramétricos/pareados e correção pós-hoc, Fig. 3, pp. 25–27) → **Relevância prática** (Seção 6.4, p. 28).
  - Relatar resultados negativos/falhas (Seção 8.1, p. 32), separar observações de discussão (R.1–R.7, p. 33) e garantir *Repeatability* / *Reproducibility* / *Replicability* via pré-registro, seeds e código/dados abertos (Seção 9, pp. 34–35).
- **O que o artigo NÃO faz (Lacuna para a IC):** Não trata especificamente de programação inteira exata para SCP nem define estimands para censura de prova de otimalidade vs alvo primal em MIP/CP-SAT.
- **Relação com H1/H2 e decisão concreta para a IC:** Estrutura os 10 itens do `ExperimentalDesign.md`, justifica o uso de desenho fatorial (contra OFAT), *performance profiles* na comparação SCIP vs OR-Tools, e o protocolo de registro imutável em `runner.py`.
- **Divergências em relação ao acervo anterior:** A versão v2 local inclui os coautores **Daan van den Berg** e **William La Cava**, ausentes no BibTeX recebido inicialmente.
- **Pendências:** Atualizar entrada no `referencias.bib`.
