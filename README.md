# IC — Estrutura e Dificuldade no Set Cover Problem (SCP)

Pesquisa de Iniciação Científica (Inteli, mar/2026 – mar/2027) conduzida pelo **Método de Orientação por Artefatos (MOA)**.

- **Aluno:** Felipe Elgenneni
- **Orientação:** Ana Cristina Santos
- **Objetivo até 20/12:** consolidar Desenho Experimental, fichamentos centrais, gerador/pipeline fatorial, análise piloto/bateria e validação externa (Artefatos 1–5).

## Pergunta de Pesquisa e Hipóteses

> Como diferentes características estruturais de instâncias do *Set Cover Problem* — tamanho, densidade, sobreposição, simetria e estrutura de custos — influenciam o desempenho computacional de métodos exatos baseados em programação inteira, e quais exercem maior influência sobre a dificuldade de resolução?

- **H1:** A dificuldade é determinada mais pela combinação/interação de propriedades estruturais do que por qualquer propriedade isolada.
- **H2:** Sob controle das demais propriedades, simetria e colunas quase-duplicadas degradam mais a capacidade de provar otimalidade do que a de encontrar boas soluções.

## Mapa do Repositório (MOA)

| Caminho | Papel |
| :--- | :--- |
| [ExperimentalDesign.md](ExperimentalDesign.md) | Protocolo experimental v1 (10 itens do checklist MOA + estimand e análise) |
| [DecisionLog.md](DecisionLog.md) | Registro unificado de decisões (`D-001..D-022`, `A-001..A-010` e decisões de engenharia `D01..D18`) |
| [ResearchNotebook.md](ResearchNotebook.md) | Diário de sessões, checklist dos Artefatos 1–5 e próximos passos |
| [docs/bibliografia/](docs/bibliografia/README.md) | `referencias.bib`, `catalogo.md`, `inventario-pdfs.json`, `fontes/pdfs/` e `fichamentos/` |
| [docs/tecnico/](docs/tecnico/reprodutibilidade.md) | Guias técnicos de ambiente (`reprodutibilidade.md`) e esquema de logs (`esquema-registros.md`) |
| [docs/arquivo/](docs/arquivo/) | Documentos históricos e versões anteriores (out–nov/2026), preservados para rastreabilidade |
| `src/setcover/` | Geradores (`generator.py`, `factorial.py`), verificador/gulosa (`solution.py`), solver SCIP (`solver.py`) e executor (`runner.py`) |
| `tests/` | Suíte de verificação unitária (32 testes) |
| `experiments/configs/` | Configurações versionadas (`demo.json`, `engineering-v03.json`) |
| `scripts/` | Utilitários de checagem de relógio, registro de testes e futuras análises/importadores |
| `data/` e `results/` | Instâncias (`raw/`, `generated/`, `processed/`) e saídas (`engineering/`, `pilot/`, `main/`) |
| [artigo/](artigo/README.md) | Espaço reservado para redação científica (SBPO 2027 / CPAIOR 2027) |

## Execução Rápida (Ambiente Local `.venv`)

Python 3.13.2 com `pyscipopt==6.2.1` (SCIP 10.0.2 / SoPlex 8.0.2). Na raiz do repositório:

```powershell
$env:PYTHONPATH = 'src'
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m setcover --config experiments/configs/demo.json --output data/generated/demo.json
```

Detalhes completos de instalação, variáveis de thread e esquema de saída estão em [reprodutibilidade.md](docs/tecnico/reprodutibilidade.md) e [esquema-registros.md](docs/tecnico/esquema-registros.md).
