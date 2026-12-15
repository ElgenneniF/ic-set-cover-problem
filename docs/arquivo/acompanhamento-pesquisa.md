# Acompanhamento da pesquisa sobre Set Cover Problem

## Adendo de engenharia — 04/11/2026

Implementados gerador v0.3 separado (esquema 2), referência gulosa, modelo SCIP, verificador independente e executor limitado a exemplos minúsculos. Ambiente novo: Python 3.13.2, PySCIPOpt 6.2.1, SCIP 10.0.2/SoPlex 8.0.2. **32 testes aprovados**, incluindo os nove históricos, objetivos por enumeração, eventos presolve/busca e estados de parada controlados. [Evidências e prontidão](verificacao-engenharia-v03.md).

A sonda revelou saltos de 1 s no relógio interno, inadequados para distinguir eventos rápidos. Ambos os relógios foram preservados; escala externa é ajuste proposto para revisão, não decisão científica aprovada. Watchdog/RSS, manifesto do piloto, backup/restauração e revisão da orientação permanecem pendentes. Não houve piloto, campanha ou calibração de fatores. Síntese preparada, sem envio à orientação. Horas reais de Felipe não informadas.

Próxima ação: ler a [síntese](sintese-orientacao-v03.md), reproduzir um exemplo e registrar as decisões de recorte/relógio. O [plano](plano-execucao.md) organiza o restante em sessões de até 2 h, 4 h/semana, até março de 2027. As fotografias anteriores abaixo são históricas.

Versão 1.2 | Atualização em 28/10/2026 | Próxima revisão após fichamentos centrais e fechamento do recorte

## Atualização documental — 04/11/2026

**Revisão posterior v0.3:** incorporada a avaliação crítica no [protocolo atual](desenho-experimental.md). O núcleo é exploratório, com H2r bilateral, decomposição entre tempos de prova/referência, diagnósticos da exigência da gulosa e observabilidade por célula. A tabela da seção 1.1 liga problemas, alterações e limitações. A [v0.2](historico/desenho-experimental-v0.2.md) permanece disponível. Somente documentos foram alterados; não houve campanha, pipeline implementado, aprovação ou validação experimental. O parágrafo seguinte registra a elaboração anterior da v0.2.

Foi elaborada a [proposta de protocolo v0.2](historico/desenho-experimental-v0.2.md), com construção de peso constante, duplicatas exatas de custo unitário, limites de identificação, SCIP/PySCIPOpt candidato, alvo guloso, H1r/H2r e análise por tempos restritos. Inclui piloto, campanha candidata de 80 execuções, orçamento, checklists e sessões de até 2 h. O rascunho v0.1 foi preservado no histórico. Foram consultados trechos das fontes indicadas no protocolo e documentação oficial, sem concluir fichamentos integrais. Não houve aprovação da orientação, instalação do solver, implementação do pipeline ou execução de campanha. Os estados abaixo permanecem registros datados.

## Situação registrada — 28/10/2026

Felipe informou disponibilidade de **4 horas semanais**. O [plano v2](plano-execucao.md) foi redimensionado para 22 semanas até o fim de março de 2027: 76h de trabalho planejado e 12h de reserva. A data institucional exata ainda precisa ser confirmada. O [mapa de 24 artefatos](artefatos.md) registra entregas e critérios de conclusão; a [lista de tarefas](tarefas.md) separa ações verificadas das pendentes, mantendo T01–T09 e acrescentando T00 para organização.

O recorte recomendado é um backend exato, uma família de custos, tamanho fixado após piloto e dois fatores candidatos: densidade e duplicação exata de colunas com mesmo custo. Essa proposta precisa de revisão metodológica. H1/H2 originais permanecem no histórico; o protocolo deverá definir H1r/H2r e declarar que quase duplicação e a totalidade das interações originais não serão cobertas pelo núcleo reduzido. OR-Library, múltiplos backends e outros fatores ficam como ampliações opcionais.

**Inventário atualizado:** 13 citações recebidas em BibTeX e 12 PDFs presentes. O [catálogo](../bibliografia/catalogo.md) e o [inventário com hashes](../bibliografia/inventario-pdfs.json) registram identificação inicial e pendências de versão. Um PDF ainda depende de identificação visual; o de Perez (2018) não foi localizado. F1/F2/F3 continuam ausentes. Não há fichamentos individuais concluídos.

| Frente | Estado em 28/10 | Próxima entrega |
| --- | --- | --- |
| Organização e planejamento | Concluídos nesta versão; manutenção contínua | Confirmar prazo/formato e revisar progresso semanal |
| T01 — Bibliografia | Parcial: citações e inventário disponíveis | Quatro fichamentos centrais, versões reconciliadas e matriz focalizada |
| T02/T03 — Especificação e método | Rascunhos; recorte reduzido proposto | Hipóteses operacionais, backend, fatores, métricas e análise revisados |
| T04 — Gerador | Protótipo mínimo existente | Controle dos fatores selecionados e validação correspondente |
| T05 — Solver e executor | Não iniciados | Solução verificada, eventos e logs padronizados |
| T06/T07 — Piloto e campanha | Não iniciados | Piloto auditado antes do congelamento e da campanha |
| T08/T09 — Análise, texto e entrega | Não iniciados | Análise reproduzível e relatório com escopo delimitado |

**Próxima ação:** fichar Vasko e Bowly, conferindo a versão usada; depois Bartz-Beielstein e Chvátal. É possível começar com os materiais disponíveis. A execução bem-sucedida dos nove testes do protótipo continua sendo a de 21/10; este turno fez planejamento e inventário, sem repetir testes ou executar experimentos. O PDF v1.0 permanece histórico e não representa esta atualização.

As seções seguintes preservam os registros de 21/10 e de 06/10. Seus estados e datas não substituem a situação atual acima.

## Histórico de execução — 21/10/2026

O [plano detalhado](plano-execucao.md) foi escrito antes das mudanças. A organização do repositório (E0) foi executada: pesquisa e bibliografia em `docs/`, código em `src/`, configurações em `experiments/`, dados e resultados separados e documentos para leitura em `reports/`. A cópia PDF v1.0 permanece uma fotografia histórica de 06/10; ainda não foi exportado PDF desta versão.

Foram criados um [protocolo v0.1](desenho-experimental.md), um [registro de decisões](decisoes.md) e um modelo de fichamento. O protocolo é rascunho; variante ponderada e demais escolhas técnicas iniciais não substituem a revisão com a orientação. O gerador mínimo cria instâncias factíveis com densidade discretizada, seed, custos positivos, cobertura plantada, descritores e hash. Não garante otimalidade nem controla todos os fatores. Em 21/10, os nove testes passaram em Python 3.13.2; verificaram cobertura e densidade em 100 combinações de tamanho/densidade/seed, medidas com exemplo calculado à mão, reprodução/serialização, entradas inválidas, corrupção e recusa de sobrescrita. Links locais foram conferidos, a sintaxe do exportador foi validada e o PDF histórico foi comparado byte a byte com o original.

A demonstração de 12 linhas, 20 colunas e densidade 0,2 gerou 48 incidências. A saída local `data/generated/demo.json` é regenerável e ignorada pelo Git; sua configuração está versionada em `experiments/configs/demo.json`. Isso verifica infraestrutura, não constitui resultado científico.

| Entrega T01–T09 | Estado em 21/10 | Evidência ou pendência naquela data |
| --- | --- | --- |
| T01 — Fichamentos | Pendente | Fontes F1/F2/F3 e artigos não estão no repositório; pasta contém apenas marcador |
| T02 — Especificação | Em andamento | Rascunho separa factibilidade de otimalidade e define medidas do protótipo |
| T03 — Desenho v1 | Rascunho v0.1 | Backend, fatores, níveis, censura, orçamento e revisão ainda pendentes |
| T04 — Gerador | Protótipo parcial | `src/setcover/`, configuração de demonstração e testes; falta controle fatorial |
| T05 — Executor e OR-Library | Pendente | Sem solver ou importador implementados |
| T06–T09 — Piloto à entrega | Planejados | Sem resultados experimentais; dependem dos critérios do plano |

**Próxima ação:** recuperar os originais e validar fichamentos de Vasko/Markarian, enquanto se revisa o protocolo. O protótipo de T04 antecipou apenas infraestrutura verificável; o gerador fatorial completo depende de T02/T03. A síntese abaixo preserva o levantamento de 06/10, inclusive suas contagens e referências, que não foram reconferidas nos originais nesta execução. Onde o texto histórico descreve cópias preservadas, considerar a ressalva atual: esses arquivos não foram encontrados.

## 1 Visão geral e situação atual

A pesquisa está na consolidação bibliográfica e na preparação do método experimental. Já existem um acervo organizado, perguntas e hipóteses registradas, prompts de trabalho, rascunhos de fichamentos, um esboço de gerador e exemplos de apresentação dos resultados. O próximo marco é transformar esses materiais em fichamentos verificáveis e em um Desenho Experimental v1 que permita implementar e testar o gerador.

**Pesquisador:** Felipe de Melo Elgenneni. **Orientação:** professora Ana Cristina Santos. **Área:** Pesquisa Operacional e otimização combinatória. **Prazo registrado:** março de 2027. **Tecnologias previstas:** Python 3.11+, MiniZinc e OR-Tools. Esses dados constam do contexto global do projeto [F2, pp. 4–5].

**Pergunta de pesquisa:** como tamanho, densidade, sobreposição entre conjuntos, simetria e estrutura de custos influenciam o desempenho de métodos exatos para o Set Cover Problem, e quais propriedades e interações mais contribuem para a dificuldade de resolução?

**H1:** a dificuldade depende principalmente de interações entre propriedades estruturais, mais do que de uma propriedade isolada. **H2:** mantendo as demais propriedades controladas, simetria e colunas quase duplicadas prejudicam mais a prova de otimalidade do que a obtenção de boas soluções. Ambas são hipóteses a testar, sem resultado experimental registrado [F2, p. 4].

O recorte registrado é o SCP estático, com foco em resolução exata e análise estrutural. Variantes online, geométricas, de justiça e multicover ajudam a contextualizar a literatura. Sua inclusão nos experimentos principais depende de uma decisão de escopo. A OR-Library está prevista como validação externa, separada das instâncias sintéticas do desenho fatorial [F3, Acervo, A12].

| Frente | Situação em 06/10/2026 | Próximo marco |
| --- | --- | --- |
| Contexto e bibliografia | Organizados em documentos e planilha | Conferir fontes e consolidar fichamentos |
| Fichamentos prioritários | Rascunhos presentes | Validar dados e acrescentar páginas de origem |
| Desenho experimental | Requisitos e prompts registrados | Produzir e revisar a versão 1 |
| Gerador | Especificação preliminar | Corrigir garantias e implementar protótipo |
| Execução e análise | Planejadas | Definir protocolo e realizar piloto |
| Reprodutibilidade e redação | Estrutura proposta | Registrar artefatos e decisões desde o piloto |

**Decisão imediata recomendada:** concluir a revisão das fontes centrais e fechar o protocolo antes de executar lotes grandes. A ausência de resultados ou código no registro atual não significa que essas atividades não tenham ocorrido; seu status deve mudar quando seus artefatos forem incorporados ao acompanhamento.

## 2 O que já foi produzido

Os estados utilizados são: **organizado**, quando há um material de referência; **rascunho**, quando existe conteúdo ainda sujeito a revisão; **planejado**, quando há uma tarefa ou requisito; e **concluído**, quando há um artefato e uma verificação compatível com a tarefa. Uma entrada bibliográfica não comprova, por si só, leitura integral.

| Entrega | Estado | Evidência e alcance |
| --- | --- | --- |
| Acervo bibliográfico | Organizado | 36 registros A01–A36, 19 campos e seis abas [F3] |
| Contexto do projeto | Registrado | Identificação, pergunta, H1, H2 e arquitetura prevista [F2, pp. 4–5] |
| Prompts de trabalho | Produzidos | Fichamentos, desenho experimental, gerador, resultados e reprodutibilidade [F2, pp. 1–4] |
| Sínteses de quatro trabalhos | Rascunho | Vasko, Markarian, Akgün e Contardo e Hertz em tabela [F1, pp. 1–2] |
| Esboço do gerador | Rascunho | Solução plantada, matriz, custos e parâmetros propostos [F1, pp. 2–3] |
| Modelo de resultados | Rascunho | Esquema por réplica, gráficos e tabelas ilustrativas [F1, pp. 3–5] |
| Plano de leitura | Organizado | Quatro semanas sugeridas e três leituras extras [F3, Plano de leitura] |
| Estrutura de revisão da literatura | Organizada | Sete blocos de argumentação [F3, Mapa Related Work] |
| Documento de acompanhamento | Concluído nesta versão | Panorama, estados, pendências, próximos marcos e histórico |

O PDF de fichamento contém respostas produzidas em uma conversa com IA. A tabela de quatro trabalhos é um ponto de partida para fichamentos individuais, mas deve ganhar localização de evidências nos artigos. Os números dos exemplos de tabelas nas páginas 4–5 ilustram uma apresentação possível; não são resultados obtidos pela IC.

O acervo informa que 11 registros foram lidos e fichados a partir de PDFs. Essa declaração permanece como histórico do levantamento, datado de 12/08/2026, e deve ser vinculada aos respectivos arquivos e fichamentos. Vasko, Akgün e Bowly aparecem no acervo como levantamento de resumos, embora o PDF posterior contenha sínteses ou propostas associadas a eles. É necessário reconciliar esses níveis de evidência [F3, Leia-me, A5 e A20–A22; Acervo, S8, S9 e S12].

**Entregas ainda sem registro de conclusão:** fichamento dedicado de Martínez; Desenho Experimental v1; plano de reprodutibilidade completo; implementação do gerador e do executor; importação da OR-Library; piloto; logs experimentais; análise estatística; artigo ou relatório final. A primeira inspeção do repositório encontrou somente o README antes da criação deste acompanhamento.

## 3 Panorama do acervo e das seis abas

As contagens abaixo foram recalculadas a partir de Acervo, linhas 2–37. Coincidem com os valores armazenados em Por categoria. O levantamento tem **14 referências de prioridade alta, 18 média e 4 baixa**. Prioridade indica relevância para o projeto, não estágio de leitura.

| Categoria | Alta | Média | Baixa | Total |
| --- | --- | --- | --- | --- |
| Fundamentos | 5 | 6 | 1 | 12 |
| Geração de instâncias e benchmarking | 6 | 6 | 0 | 12 |
| Métodos exatos | 1 | 2 | 2 | 5 |
| Aplicação | 0 | 2 | 0 | 2 |
| Novas variantes | 0 | 2 | 0 | 2 |
| Aproximação e heurística | 1 | 0 | 0 | 1 |
| IA e aprendizado | 1 | 0 | 0 | 1 |
| Survey e estado da arte | 0 | 0 | 1 | 1 |
| Total | 14 | 18 | 4 | 36 |

**Leia-me** explica a procedência e as ressalvas. **Acervo** relaciona pergunta, método, instâncias, solvers, métricas, limitações e oportunidade para a IC. **Por categoria** resume a distribuição por fórmulas. **Matriz estrutural** compara propriedades em 16 trabalhos e apresenta uma linha separada para a proposta da IC. **Plano de leitura** associa cada leitura a uma entrega. **Mapa Related Work** organiza a argumentação do futuro texto.

As fontes registradas dividem-se em 11 nomes de PDF, 12 entradas de levantamento Elicit ou Elicit/Protocolo, 9 referências da proposta original, 2 ferramentas, 1 biblioteca metodológica e 1 indicação a verificar. São categorias de procedência; não devem ser somadas como leituras concluídas.

Na Matriz estrutural, a contagem de “Sim” em B5:G20 exclui a linha da própria IC. Essa contagem descreve os 16 trabalhos selecionados para a matriz, e não os 36 registros nem toda a literatura.

| Propriedade | Sim | Parcial | Não |
| --- | --- | --- | --- |
| Tamanho | 8 | 8 | 0 |
| Densidade | 2 | 8 | 6 |
| Sobreposição | 0 | 5 | 11 |
| Simetria | 0 | 1 | 15 |
| Custos | 4 | 7 | 5 |
| Redundância | 1 | 5 | 10 |

Essa seleção sustenta uma **lacuna candidata** em estudos controlados de sobreposição e simetria. A matriz reúne estudos teóricos, aplicações e experimentos, e o rótulo “Sim” reúne controle e medição. É recomendável separar essas duas situações e conferir cada classificação no texto original antes de formular uma afirmação geral de novidade.

Para a revisão da literatura, manter os blocos propostos: fundamentos; métodos exatos e aproximação; avanços recentes; benchmarks e geração; metodologia experimental; aplicações; e lacuna. Vasko ajuda a contextualizar tamanho e densidade; Bowly e Akgün, geração; Martínez, distribuição realizada; Bartz-Beielstein e Martín-Santamaría, protocolo e reprodutibilidade. Esses papéis não dispensam a verificação das referências.

## 4 Pendências que afetam a validade do trabalho

### 4.1 Atribuições bibliográficas e fichamentos

**Vasko e a justificativa da lacuna.** Acervo, R8, atribui aos autores uma frase sobre experimentos fatoriais que isolariam densidade, tamanho, sobreposição, correlação de custos e simetria. Essa frase não foi localizada no artigo consultado. A conclusão apresenta a lacuna de tamanhos da OR-Library e comenta ajuste de parâmetros de solver. O experimento fatorial estrutural deve ser apresentado como proposta da IC, sem transformar a frase da planilha em citação dos autores [V1, seção 4, p. 24].

**Bowly e a versão da referência.** O registro de 2017 é um preprint com “linear and integer programming” no título. A publicação de 2020 tem o título “Generation techniques for linear programming instances with controllable properties”. Registrar ambas as versões com seus identificadores e verificar qual embasa a adaptação ao SCP; o metadado da publicação de LP não valida automaticamente uma construção de SCP inteiro [V2; V3].

**Outras conferências.** Meneghello e Krauss já estão explicitamente marcados como leitura incompleta ou indicação a verificar. Padronizar Papadimitriou e Steiglitz, distinguindo edição de 1982 e reimpressão de 1998. Conferir a data de Yelbay, registrada como 2014 junto de um DOI que contém 2015. A síntese de Markarian em F1 deve ser reconciliada com o artigo cadastrado em A36: os escopos descritos não coincidem integralmente [F3, A21, A29, A30, A34 e A36].

### 4.2 Garantia matemática do gerador

A construção proposta em F1 garante cobertura de uma solução plantada, mas não basta para provar que ela é ótima. A regra de custos c = Aᵀy + r, com r igual a zero nas colunas escolhidas, precisa também de complementaridade nas linhas: yᵢ((Ax)ᵢ − 1) = 0 para o par primal-dual considerado.

Um contraexemplo é A com duas linhas e duas colunas, todas iguais a 1; x = (1,1); y = (1,1); r = (0,0); e c = (2,2). A solução plantada cobre tudo e custa 4, mas selecionar apenas uma coluna custa 2. As regras descritas no esboço são satisfeitas e a solução plantada não é ótima. Essa verificação é uma análise matemática desta versão, não um resultado de experimento da IC.

**Encaminhamento:** adotar primeiro uma garantia de factibilidade, separando-a de uma eventual garantia de otimalidade. Se for usada uma construção com solução inteira e certificado dual de mesmo valor para a relaxação de cobertura, ela terá gap de integralidade zero. Isso deve ser tratado como uma família especial, para evitar restringir inadvertidamente o estudo da dificuldade geral.

### 4.3 Independência dos fatores e definição de simetria

Densidade, graus e sobreposição estão matematicamente ligados. Declarar parâmetros independentes não demonstra controle ortogonal das propriedades realizadas. O piloto deve medir essas propriedades, registrar combinações inviáveis e estabelecer tolerâncias. Não substituir uma combinação recusada por outra sem manter o registro.

Colunas idênticas com custos iguais podem representar uma simetria de permutação. Colunas quase duplicadas representam similaridade, mas não necessariamente simetria exata. Medir separadamente duplicação exata, quase duplicação, sobreposição e redundância. Também registrar o que o pré-processamento elimina, pois isso pode alterar a estrutura que chega à busca do solver.

### 4.4 Modelo de resultados e decisões experimentais

Os fatores geométricos shape, α, β e δ do exemplo de Contardo e Hertz não devem substituir automaticamente os fatores combinatórios da IC. O próprio acervo descreve α como limite inferior do ótimo, enquanto F1 o interpreta como densidade ou redundância. Reconciliar essa interpretação antes de aproveitar o modelo [F1, pp. 2–4; F3, A14].

O gráfico “número de instâncias resolvidas × tempo” é uma curva acumulada de resolução. Se o protocolo usar performance profiles de Dolan e Moré, o eixo horizontal será a razão de desempenho em relação ao melhor solver por instância, e o vertical a fração de instâncias até essa razão. Especificar a regra para falhas e timeouts [V4].

O limite de 3.600 segundos, as 10 réplicas do exemplo geométrico e as 30 repetições sugeridas em F2 vêm de contextos diferentes. Permanecem candidatos, a definir pelo piloto e pelo orçamento computacional. Distinguir réplicas de instâncias geradas e repetições da execução de um solver sobre a mesma instância.

Também é necessário escolher o backend exato: OR-Tools é uma suíte, e MiniZinc é uma camada de modelagem. Comparações entre paradigmas exigem definição de métricas compatíveis. Definir limite de tempo, memória, threads, tolerância de otimalidade, seeds, tempo de modelagem e tempo de resolução no protocolo. Para H2, registrar separadamente obtenção de solução e prova de otimalidade. Timeout é observação censurada do tempo até prova, e não uma prova concluída no limite.

## 5 Próximos passos e critérios de conclusão

A sequência abaixo é uma proposta de execução. O responsável sugerido é Felipe, com revisão metodológica pela orientação. Datas específicas e aprovações devem entrar no registro quando forem combinadas.

| ID | Prioridade | Ação e entrega | Critério para concluir | Depende de |
| --- | --- | --- | --- | --- |
| T01 | Imediata | Revisar fichamentos prioritários | Dados, páginas e referência conferidos; frase atribuída a Vasko corrigida no novo fichamento | Artigos centrais |
| T02 | Imediata | Revisar especificação do gerador | Factibilidade e otimalidade separadas; definições e restrições de fatores documentadas | T01 |
| T03 | Imediata | Produzir Desenho Experimental v1 | Variante, fatores, métricas, solvers, censura, réplicas e orçamento definidos e revisados | T01, T02 |
| T04 | Seguinte | Implementar gerador e descritores | Seeds reproduzem arquivos; cobertura válida; propriedades realizadas registradas | T02, T03 |
| T05 | Seguinte | Implementar executor e importar OR-Library | Logs e estados padronizados; solução verificada; procedência das instâncias registrada | T03 |
| T06 | Seguinte | Executar piloto | Tempos, falhas, distribuição de propriedades e viabilidade da malha avaliados | T04, T05 |
| T07 | Após piloto | Executar estudo principal | Configuração congelada; todas as execuções e interrupções registradas | T06 |
| T08 | Após execução | Analisar H1 e H2 | Efeitos, interações, incerteza e censura reportados; validação externa separada | T07 |
| T09 | Final | Consolidar texto e pacote reprodutível | Código, instâncias, metadados, logs e análise reproduzíveis; texto revisado | T08 |

**Primeiro ciclo de trabalho sugerido:** começar por Vasko e Markarian, aproveitando e corrigindo os rascunhos existentes. Em seguida, validar Bowly e fichar Martínez. Depois, conferir Akgün e Contardo e Hertz para fechar geração e apresentação. Por fim, usar Bartz-Beielstein e Martín-Santamaría para concluir o protocolo e o plano de reprodutibilidade. A sequência reaproveita o plano de quatro semanas da planilha, sem presumir que suas semanas já tenham sido executadas.

As leituras extras de Hochbaum, Graph-SCP e Shahbazi servem ao glossário e às faixas candidatas de parâmetros. Novas variantes, métodos de IA e eventos não ampliam automaticamente o escopo principal. A leitura deve produzir uma contribuição concreta para uma decisão ou entrega.

### Cronograma proposto até março de 2027

| Período | Foco | Marco esperado |
| --- | --- | --- |
| Outubro de 2026 | Revisão dos fichamentos e método | Desenho Experimental v1 e especificação corrigida |
| Novembro de 2026 | Gerador, executor e piloto | Pipeline reprodutível e malha viável |
| Dezembro de 2026 e janeiro de 2027 | Experimentos principais | Logs completos e controle das execuções |
| Fevereiro de 2027 | Análise e redação | Avaliação de H1 e H2 e versão inicial do texto |
| Março de 2027 | Revisão e consolidação | Relatório ou artigo e pacote de reprodutibilidade |

Esse cronograma é proposto nesta versão, não um calendário aprovado. Após o piloto, estimar custo total usando número de células, réplicas, configurações e tempo observado. Reduzir a malha de forma documentada se o volume não couber no prazo. Não há submissão a evento assumida neste calendário.

## 6 Registro experimental e decisões abertas

O Desenho Experimental v1 deve consolidar os dez itens previstos nos prompts: pergunta e hipóteses; variáveis independentes; respostas; variante e tarefa alvo; solvers e ambiente; geração; validação externa; delineamento e réplicas; tratamento de censura; e reprodutibilidade [F2, pp. 1–2]. Os oito tópicos de benchmarking podem organizar a redação desses requisitos [V5], sem criar dois protocolos divergentes.

**Por instância**, registrar ID, origem, célula experimental, seed do gerador, versão, m, n, densidade nominal e realizada, graus de linhas e colunas, medida de sobreposição, duplicação, quase duplicação, custos, cobertura plantada quando houver e hash do arquivo. Medidas propostas precisam de definição matemática antes da execução.

**Por execução**, registrar ID da instância e da execução, solver/backend e versão, configuração, seed do solver, máquina, threads, limites, tempo de construção, tempo de resolução, status, incumbente, limite dual, gap, tempo até uma solução e até os alvos de qualidade, tempo até prova quando observável e caminho do log. Nós, conflitos e iterações são campos específicos do backend; ausência deve ser marcada como indisponível, sem inventar zero.

**Estados de execução:** ótimo provado; limite de tempo com solução; limite de tempo sem solução; inviabilidade provada; limite de memória; erro; interrupção. Se o gerador pretende produzir apenas instâncias factíveis, inviabilidade deve acionar investigação da instância, do modelo e do processamento dos resultados.

**Decisões abertas para a orientação:** variante ponderada ou não ponderada; backend principal e papel do MiniZinc; fatores e níveis viáveis; definição de simetria; medida de sobreposição; pré-processamento; réplicas e repetições; limite de tempo e memória; análise estatística para respostas censuradas; e formato final de entrega. Registrar cada decisão com data, justificativa e impacto sobre T01–T09.

O pacote reprodutível deverá reunir ambiente e versões, gerador, modelos, configurações, instâncias ou instruções de obtenção, metadados, seeds, logs brutos, dados processados e scripts de análise. Manter a análise exploratória do piloto identificada separadamente da confirmação das hipóteses no estudo principal.

## 7 Como manter este acompanhamento atualizado

Este arquivo guarda a síntese datada e o histórico do acompanhamento. Os estados detalhados das entregas ficam em artefatos.md e a execução em tarefas.md; o plano de execução define o calendário vigente. O PDF v1.0 preserva a versão de 06/10, sem exportação das atualizações posteriores. A data da planilha, a data de recebimento/observação dos arquivos e a data desta revisão têm significados distintos.

1. Ao receber material novo, guardar a fonte e identificar o que ela comprova: leitura, implementação, execução, decisão ou resultado.
2. Atualizar a situação geral e a tabela de entregas. Mudar uma tarefa para concluída somente com artefato e critério de conclusão atendido. Se houver apenas relato de progresso, registrar como relato até vinculá-lo à evidência.
3. Revisar os próximos passos e suas dependências. Manter os IDs T01–T09 e acrescentar novos IDs quando o escopo mudar.
4. Registrar decisões e problemas com data, motivo, responsável e consequência. Preservar resultados anteriores e correções no histórico.
5. Atualizar a versão e a data, regenerar a cópia para leitura e revisar se os estados permanecem coerentes entre as seções.

**Cadência sugerida:** revisão semanal ou após cada entrega relevante. A rotina usa este mesmo documento e não cria uma nova visão geral a cada atualização.

### Histórico de atualizações

| Data | Versão | Alteração | Próximo marco |
| --- | --- | --- | --- |
| 06/10/2026 | 1.0 | Consolidação dos dois PDFs e das seis abas; estados das entregas, contagens, pendências metodológicas e roteiro de execução | Validar fichamentos e concluir Desenho Experimental v1 |
| 21/10/2026 | 1.1 | Plano detalhado, reorganização, protocolo v0.1, decisões e gerador mínimo com verificações; ausência das fontes registrada | Recuperar fontes, validar T01 e revisar protocolo |
| 28/10/2026 | 1.2 | Disponibilidade de 4h/semana, plano v2, mapa de 24 artefatos e tarefas; inventário de 12 PDFs e pendências de versão | Fichamentos centrais e revisão do recorte reduzido |

### Fontes do acompanhamento

**F1.** Fichamento Técnico do Set Cover.pdf. Exportação de conversa de 06/10/2026, cinco páginas. Tabela de trabalhos: pp. 1–2; gerador: pp. 2–3; exemplos de resultados: pp. 3–5. Original a recuperar para `docs/bibliografia/fontes/`; não encontrado em 21/10.

**F2.** Geração de Fichamentos e Prompts.pdf. Exportação de conversa de 06/10/2026, cinco páginas. Requisitos e prompts: pp. 1–4; contexto global: pp. 4–5. Original a recuperar para `docs/bibliografia/fontes/`; não encontrado em 21/10.

**F3.** Acervo_IC_Set_Cover_1.xlsx. Levantamento identificado como 12/08/2026. Abas Leia-me, Acervo, Por categoria, Matriz estrutural, Plano de leitura e Mapa Related Work. Contagens: Acervo, A2:S37; matriz: B5:G20. Original a recuperar para `docs/bibliografia/fontes/`; não encontrado em 21/10. IDs A01–A36 são identificadores bibliográficos, não coordenadas de células.

**V1.** Vasko et al. (2025). Filling the gap in weighted set covering problem test instances: implications for both researchers and practitioners. Conferência da conclusão e da atribuição em R8. [Artigo no periódico](https://journal2.uad.ac.id/index.php/ijio/article/view/10836).

**V2.** Bowly et al. Preprint cadastrado em 2017, atualizado em 2019. Generation techniques for linear and integer programming instances with controllable properties. [Registro dos autores no Optimization Online](https://optimization-online.org/2017/04/5976/).

**V3.** Bowly et al. (2020). Generation techniques for linear programming instances with controllable properties. Mathematical Programming Computation, 12, 389–415. DOI 10.1007/s12532-019-00170-6. [Registro institucional](https://research.monash.edu/en/publications/generation-techniques-for-linear-programming-instances-with-contr/).

**V4.** Dolan e Moré (2002). Benchmarking optimization software with performance profiles. Mathematical Programming, 91, 201–213. [Publicação](https://doi.org/10.1007/s101070100263).

**V5.** Bartz-Beielstein et al. (2020). Benchmarking in Optimization: Best Practice and Open Issues. [Preprint dos autores](https://arxiv.org/abs/2007.03488).
