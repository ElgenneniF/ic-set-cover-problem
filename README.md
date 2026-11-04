# Pesquisa: estrutura e dificuldade do Set Cover Problem

Pesquisa de iniciação científica sobre a influência de propriedades estruturais na resolução exata do SCP. Pergunta e H1/H2: [acompanhamento](docs/pesquisa/acompanhamento-pesquisa.md).

## Por onde começar

1. Ler o [plano da pesquisa](docs/pesquisa/plano-execucao.md), ajustado a **4h semanais**, e consultar o [mapa de artefatos](docs/pesquisa/artefatos.md) e a [lista do que foi feito e do que falta](docs/pesquisa/tarefas.md).
2. Consultar o [protocolo preliminar](docs/pesquisa/desenho-experimental.md) e as [decisões](docs/pesquisa/decisoes.md).
3. Colocar novos PDFs em [docs/bibliografia/fontes/pdfs/](docs/bibliografia/fontes/pdfs/). Há 13 citações no [BibTeX](docs/bibliografia/referencias.bib) e 12 PDFs inventariados; identidade, versões e pendências estão no [catálogo](docs/bibliografia/catalogo.md).
4. Começar pelos fichamentos prioritários de Vasko e Bowly. A demonstração abaixo verifica a base técnica já implementada.

## Organização

| Pasta | Conteúdo |
| --- | --- |
| `docs/pesquisa/` | Plano, acompanhamento e método |
| `docs/bibliografia/` | Fontes originais e fichamentos |
| `src/setcover/` | Gerador e descritores |
| `tests/` | Verificação do gerador e dos registros |
| `experiments/configs/` | Configurações versionadas |
| `data/` | Instâncias externas, geradas e tabelas processadas |
| `results/` | Piloto e estudo principal |
| `reports/pdf/` | Relatórios e versões históricas |
| `scripts/` | Apoio e exportação |

## Executar a demonstração

Python 3.11 ou superior; o protótipo usa apenas a biblioteca padrão. Na raiz do repositório:

```powershell
$env:PYTHONPATH = 'src'
python -m setcover --config experiments/configs/demo.json --output data/generated/demo.json
python -m unittest discover -s tests -v
```

O comando produz uma instância factível com seed, configuração, descritores realizados e hash. Recusa sobrescrever a saída: use outro nome numa nova execução. Os dados gerados são ignorados pelo Git; veja [armazenamento](data/README.md).

A demonstração não resolve o SCP, não garante ótimo plantado e não controla sobreposição ou simetria. A distribuição introduz viés, descrito no protocolo. Não há piloto nem resultados científicos concluídos.

## Documentos para leitura

A [fotografia histórica v1.0](reports/pdf/acompanhamento-pesquisa-v1.0.pdf), de 06/10/2026, foi preservada. O Markdown contém o status atual. A exportação opcional usa `python scripts/gerar_acompanhamento.py`, requer ReportLab e fontes Calibri do Windows e produz `reports/pdf/acompanhamento-pesquisa.pdf`. O PDF atual só existe após a exportação.
