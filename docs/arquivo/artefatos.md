# Mapa de artefatos da pesquisa

## Estado técnico vigente — 04/11/2026

O [relatório de engenharia](verificacao-engenharia-v03.md) atualiza o inventário histórico abaixo. **ART-12 e ART-14 implementados e verificados em exemplos minúsculos**, sob escolhas metodológicas provisórias. **ART-10 parcial**: ambiente novo validado, recuperação externa pendente. **ART-13/ART-15 parciais**: exemplo/testes/eventos/persistência verificados, mas relógio, watchdog/RSS, falhas externas e aceite do piloto pendentes. ART-06–ART-09 continuam parciais, sem revisão da orientação. ART-17–ART-23 não executados; nenhum resultado científico produzido.

Apoio: [síntese](sintese-orientacao-v03.md), [instruções](reprodutibilidade.md), [esquema](esquema-registros.md), [testes](../../results/engineering/20261104-tests-final/execution.json) e [manifesto do exemplo final](../../results/engineering/20261104-smoke-02/completion.json). Os estados técnicos exigiram execução e inspeção, não apenas existência de código. A tabela de 28/10 permanece histórica.

Versão 1.0 | Inventário em 28/10/2026 | Disponibilidade: 4h/semana

Este é o registro das entregas: estado atual, evidência, destino e aceitação. A execução detalhada está em [tarefas.md](tarefas.md); calendário, orçamento e prioridades estão no [plano](plano-execucao.md). Responsável pelas entregas: Felipe, com apoio de ferramentas; revisão metodológica pela orientação nos marcos indicados.

**Estados:** concluído = aceito no escopo declarado; parcial = existe base, mas faltam requisitos; não iniciado = sem entrega correspondente; aguardando fonte = depende de material externo; opcional/adiado = fora do núcleo de 76h. Um rascunho não é um protocolo revisado. Os caminhos apresentados como “destino” são planejados, não arquivos já produzidos.

## Atualização documental — 04/11/2026

**Revisão v0.3:** [protocolo atual](desenho-experimental.md), seção 1.1 (avaliação e alterações), seção 7 (H1r/H2r e análise), seção 11 (checklists) e seção 12 (decisões). ART-06–ART-09 continuam **parciais**, agora com alcance exploratório explícito e diagnóstico da referência/observabilidade; nenhuma caixa de execução ou aprovação foi concluída. A [v0.2](historico/desenho-experimental-v0.2.md) registra a proposta anterior descrita a seguir.

O [protocolo v0.2](historico/desenho-experimental-v0.2.md) contém propostas detalhadas para ART-06–ART-08 e o plano de análise de ART-09 em sua seção 7. ART-09 passa a **parcial**, com conteúdo integrado ao protocolo; não é necessário duplicá-lo em outro arquivo antes da revisão. ART-06–ART-08 continuam parciais: a revisão e a validação previstas nos critérios de aceite não ocorreram. A tabela abaixo preserva a fotografia de 28/10; nenhum artefato de implementação, piloto ou campanha foi concluído nesta atualização. Sessões e orçamento humano remanescente candidatos estão nas seções 9–10 do protocolo.

## Inventário de entregas

| ID | Artefato | Estado em 28/10 | Evidência existente ou destino planejado | Critério de conclusão |
| --- | --- | --- | --- | --- |
| ART-01 | Repositório organizado e guia de entrada | Concluído | [README](../../README.md), pastas e instruções | Navegação para pesquisa, bibliografia, código, dados e resultados; histórico preservado |
| ART-02 | Bibliografia e inventário de fontes | Parcial | [BibTeX](../bibliografia/referencias.bib), [catálogo](../bibliografia/catalogo.md), [inventário](../bibliografia/inventario-pdfs.json) | Arquivos associados, versões/edições e metadados centrais reconciliados, ausências explícitas; fonte recebida preservada |
| ART-03 | Recuperação do acervo histórico | Aguardando fonte | Destino: docs/bibliografia/fontes/; F1, F2, F3 e mapa A01–A36 | Arquivos identificados e hashes registrados; contagens e correspondências verificadas. Fora do caminho crítico enquanto ausentes |
| ART-04 | Quatro fichamentos centrais e notas de fundamentos | Não iniciado | Existe apenas [modelo](../bibliografia/fichamentos/modelo.md); destino: fichamentos individuais na mesma pasta | Vasko, Bowly, Bartz-Beielstein e Chvátal com páginas/evidências, limitações e contribuição ao método; notas das seções adicionais usadas |
| ART-05 | Matriz de literatura e justificativa da lacuna | Não iniciado | Destino: docs/bibliografia/matriz-literatura.md | Distinguir controle, medição e menção; ligar lacuna às fontes verificadas; declarar alcance focalizado da revisão |
| ART-06 | Escopo e hipóteses operacionais H1r/H2r | Parcial | Pergunta/H1/H2 no [acompanhamento](acompanhamento-pesquisa.md); recorte proposto no plano | Especificar o que será testado, unidade experimental, fatores fixos e limites; registrar revisão da orientação em decisões |
| ART-07 | Especificação do gerador e das medidas | Parcial | [Protocolo v0.1](desenho-experimental.md), seção do gerador | Construção e garantias, fatores selecionados, tolerâncias, rejeições, definições de descritores e efeito colateral documentados |
| ART-08 | Protocolo experimental v1 | Parcial | [Rascunho v0.1](desenho-experimental.md) | Backend/versão, fatores/níveis candidatos, replicação, presolve, recursos, seeds, estados e critérios do piloto revisados |
| ART-09 | Plano de análise | Não iniciado | Destino: docs/pesquisa/plano-analise.md | Respostas, contrastes/interação de H1r, alvos de qualidade de H2r, censura, dados ausentes, incerteza e regras exploratórias definidos antes da campanha |
| ART-10 | Ambiente e instruções reproduzíveis | Não iniciado | README atual descreve somente o protótipo; destino: docs/pesquisa/reprodutibilidade.md e arquivo de dependências na raiz | Instalação e execução em ambiente limpo, versões registradas, máquina/threads descritas, armazenamento e restauração definidos |
| ART-11 | Protótipo mínimo do gerador | Concluído no escopo v0.1 | [Gerador](../../src/setcover/generator.py), [demonstração](../../experiments/configs/demo.json), [testes](../../tests/test_generator.py) | Factibilidade, seed, densidade discretizada, custos positivos, descritores e integridade; nove testes passaram em 21/10. Não resolve SCP |
| ART-12 | Gerador dos fatores do estudo reduzido | Parcial | Base ART-11; destino: evolução de src/setcover/ | Produzir combinações de fatores selecionadas ou recusar com motivo; conservar propriedades realizadas, versão e seed; demonstrar limites de controle |
| ART-13 | Verificação do pipeline completo | Parcial | [Testes do protótipo](../../tests/test_generator.py); destino: testes adicionais em tests/ | Gerador, modelos, soluções, descritores, casos minúsculos com ótimo conhecido, estados, integridade e retomada verificados |
| ART-14 | Modelo exato e verificador de solução | Não iniciado | Destino: src/setcover/solver.py e src/setcover/solution.py | Resolver SCP no backend escolhido; comparar com enumeração em casos pequenos; conferir cobertura e custo fora do solver |
| ART-15 | Executor e esquema de registros | Não iniciado | Destino: src/setcover/runner.py e docs/pesquisa/esquema-registros.md | ID de instância/execução/tentativa, ambiente, recursos, eventos, status e logs; ausência explícita de métricas; retomada sem sobrescrita |
| ART-16 | Importação e validação externa OR-Library | Opcional/adiado | Destino: importador em src/setcover/, manifesto em experiments/ e originais em data/raw/ | Procedência/hash, parser testado, solução validada e campanha externa separada. Só iniciar se houver capacidade adicional |
| ART-17 | Configuração e dados do piloto | Não iniciado | Destino: experiments/configs/pilot.json, manifesto em experiments/ e results/pilot/ | Casos fáceis/extremos e células candidatas; seeds e ordem registradas; tentativas completas e verificáveis |
| ART-18 | Relatório do piloto e orçamento | Não iniciado | Destino: docs/pesquisa/relatorio-piloto.md | Controle realizado dos fatores, correlações, presolve, eventos, censura, falhas, tempo/memória/disco; decisão de manter ou reduzir desenho |
| ART-19 | Pacote congelado da campanha principal | Não iniciado | Destino: experiments/configs/main.json e manifesto da campanha em experiments/ | Referenciar protocolo, revisão do código, ambiente, instâncias, seeds e plano de análise; revisão de M4 registrada antes de executar |
| ART-20 | Dados e logs auditados do estudo | Não iniciado | Destino: results/main/, data/processed/ e manifesto versionado em experiments/ | Todos os casos planejados contabilizados, inclusive rejeições/falhas/censura; hashes e localização de arquivo completos |
| ART-21 | Análise, tabelas e figuras reproduzíveis | Não iniciado | Destino: scripts de análise e reports/figuras/; tabelas em data/processed/ | Regerar a partir dos logs, apresentar contrastes e incerteza conforme plano, separar exploração e restringir conclusões ao recorte |
| ART-22 | Relatório de pesquisa | Não iniciado | Destino: docs/texto/relatorio.md; formato final a confirmar | Introdução, revisão focalizada, método, resultados, discussão, limitações e conclusão ligados às evidências; revisão da orientação |
| ART-23 | Pacote final e roteiro de reprodução | Não iniciado | Destino: docs/pesquisa/reprodutibilidade.md e manifesto de entrega em experiments/ | Amostra reproduzida em ambiente limpo, dados arquivados acessíveis, código/configurações/revisões documentados e texto final entregue |
| ART-24 | Planejamento, decisões e acompanhamento | Concluído nesta versão; manutenção contínua | [Plano](plano-execucao.md), este mapa, [tarefas](tarefas.md), [decisões](decisoes.md) e [acompanhamento](acompanhamento-pesquisa.md) | Lista rastreável de feito/pendente, dependências, 4h/semana respeitadas e revisão após cada marco |

## Dependências e vínculo com T01–T09

| Frente | Entregas | Dependência para concluir | Marco |
| --- | --- | --- | --- |
| T00 — Organização | ART-01, ART-24 | Inventário real e disponibilidade informada | Base pronta; manter semanalmente |
| T01 — Bibliografia | ART-02–ART-05 | Fontes disponíveis; ART-03 não bloqueia os fichamentos presentes | M1; matriz pode ser refinada em M2 |
| T02 — Especificação | ART-06, ART-07 | Leitura central de T01 e decisões de recorte | M2 |
| T03 — Protocolo/análise/ambiente | ART-08–ART-10 | T02; ART-10 incorpora versão do backend escolhido | M2 para método, M3 para ambiente |
| T04 — Geração | ART-11–ART-13 | ART-07 e ART-08 para o gerador final; ART-13 recebe também testes de T05 | M3 |
| T05 — Resolução e registro | ART-14–ART-16; completa ART-13 | ART-08 e ART-10; integração com ART-12 | M3; ART-16 fora do núcleo |
| T06 — Piloto | ART-17, ART-18 | ART-09, ART-12–ART-15 verificados | M4 |
| T07 — Campanha | ART-19, ART-20 | ART-18 e protocolo/análise revisados e congelados | M5 |
| T08 — Análise | ART-21 | ART-09 e ART-20 | M6 |
| T09 — Texto e entrega | ART-22, ART-23 | Texto começa com T01–T03; resultados dependem de T08 | M7 e M8 |

## O que não conta como entrega científica concluída

Pasta criada não é conjunto de dados; BibTeX recebido não é referência validada; PDF identificado não é fichamento; demonstração de geração não é piloto; testes do protótipo não validam um solver ainda inexistente. Para H1r/H2r, resultados inconclusivos ou negativos são válidos se o método e as limitações forem documentados.

Ao concluir uma entrega, guardar evidência e atualizar a tarefa e esta tabela. Não criar documentos vazios só para preencher os destinos planejados.
