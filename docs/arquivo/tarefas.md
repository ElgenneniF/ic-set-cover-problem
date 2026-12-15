# Lista de tarefas da pesquisa

## Adendo técnico vigente — 04/11/2026

Evidências: [relatório](verificacao-engenharia-v03.md), [suíte final](../../results/engineering/20261104-tests-final/execution.json) e exemplo completo. Esta tabela atualiza os itens homônimos da lista histórica abaixo, sem atribuir horas humanas à execução automatizada.

| IDs | Estado atual e critério atendido/pendente |
| --- | --- |
| T04.04–T04.06 | **Concluídos no escopo técnico v0.3 provisório**: gerador separado, invariantes/extremos/rejeições, IDs por conteúdo, seed e tentativas |
| T05.01–T05.03 | **Concluídos no escopo técnico**: modelo, verificador e seis comparações com enumeração |
| T05.04 | **Parcial**: esquema/eventos/métricas implementados; decisão da escala temporal pendente |
| T05.05 | **Verificado para estados internos/controlados**; tratamento externo pendente |
| T05.06 | **Parcial**: diretórios exclusivos e repetição vinculada testados; morte abrupta/watchdog/política de campanha pendentes |
| T05.07 | **Exemplo técnico concluído; aceite para piloto pendente** por relógio/recursos/revisão |
| T03.09 | **Parcial**: ambiente novo instalado; cópia/restauração externa pendentes |
| T03.08 / T04.07 / T06–T09 | **Pendentes**: orientação, custos nos tamanhos candidatos e etapas científicas |

- [x] **T05.09 — engenharia** Preparar síntese e exemplo auditável, publicar testes/limitações. Não equivale ao aceite científico de ART-13.
- [ ] **T05.10 — P1** Revisar escala temporal; testar watchdog/RSS/encerramento externo e preparar matriz/manifesto do piloto.

Próxima ação humana: sessão de até 2 h para ler a síntese e reproduzir o exemplo; discutir escala temporal/recorte com a orientação. Horas reais de Felipe: **não informadas**, sem preenchimento retroativo.

Versão 1.0 | 28/10/2026 | 4h semanais de Felipe | [Plano e calendário](plano-execucao.md) | [Entregas e aceitação](artefatos.md)

## Regras da lista

- [x] significa entrega verificada no escopo descrito; [ ] significa pendente, mesmo quando há rascunho.
- Tarefas concluídas citam evidência ou verificação histórica. As pendentes descrevem uma ação e o resultado necessário para marcar a caixa.
- Escolher até duas tarefas em andamento. Dividir tarefas que ultrapassem uma sessão de 2h em subtarefas antes de executá-las; os itens de lote abaixo podem ocupar mais de uma sessão.
- Prioridade P0: próxima quinzena; P1: método e pipeline; P2: piloto até entrega; O: opcional, fora do orçamento principal.
- Estados de artefatos ficam em artefatos.md; esta lista mantém o detalhe operacional. O acompanhamento recebe uma síntese datada ao concluir cada marco.

## Já concluído: organização e base técnica

### T00 — Organização e gestão · ART-01, ART-24

- [x] **T00.01** Separar pesquisa, bibliografia, código, testes, configurações, dados, resultados e relatórios. Evidência: estrutura e [README](../../README.md).
- [x] **T00.02** Preservar o PDF v1.0 e corrigir referências após a reorganização. Comparação byte a byte e links verificados em 21/10; [PDF histórico](../../reports/pdf/acompanhamento-pesquisa-v1.0.pdf).
- [x] **T00.03** Registrar decisões iniciais e rascunho metodológico. Evidência: [decisões](decisoes.md) e [protocolo](desenho-experimental.md); conclusão limitada à criação dos rascunhos.
- [x] **T00.04** Decompor planejamento em artefatos e tarefas com critérios de aceite. Evidência: documentos desta versão.
- [x] **T00.05** Incorporar disponibilidade de 4h/semana e reservar 12h de contingência. Evidência: [plano v2](plano-execucao.md).
- [ ] **T00.06 — P0** Confirmar data institucional exata de entrega, formato do relatório e semanas indisponíveis. Saída: decisão registrada; recalcular capacidade se necessário.
- [ ] **T00.07 — P1** Realizar primeira revisão semanal: registrar tarefas escolhidas, horas reais e pendências. Repetir a rotina nas semanas seguintes, sem tratar esta caixa como conclusão de toda a gestão.

## Próxima frente: bibliografia disponível

### T01 — Fontes, fichamentos e lacuna · ART-02–ART-05 · P0

**Dependência:** acesso aos materiais de cada leitura. **Orçamento M1:** 8h para o núcleo prioritário; versões e fichamentos devem ser trabalhados juntos. A matriz será refinada durante as 8h de M2. Se não couber, reestimar antes de ampliar o acervo.

- [x] **T01.01** Guardar as 13 citações fornecidas com suas chaves e campos. Evidência: [referencias.bib](../bibliografia/referencias.bib).
- [x] **T01.02** Preparar pasta de PDFs e modelo de fichamento. Evidência: [pasta](../bibliografia/fontes/pdfs/) e [modelo](../bibliografia/fichamentos/modelo.md).
- [x] **T01.03** Inventariar os 12 PDFs presentes, registrar hashes e identificação inicial. Evidência: [inventário](../bibliografia/inventario-pdfs.json) e [catálogo](../bibliografia/catalogo.md); não inclui leitura integral.
- [ ] **T01.04** Reconciliar a referência de Bowly com a publicação disponível antes do fichamento. Saída: registro da versão usada, título, ano, DOI e relação com a entrada de 2017.
- [ ] **T01.05** Conferir a autoria/versão de Bartz-Beielstein e os metadados de Vasko/Chvátal. Saída: bibliografia validada para o núcleo, preservando o BibTeX originalmente recebido.
- [ ] **T01.06** Fichar Vasko com páginas de evidência sobre geração, dimensões, custos, solver e limitações; conferir a atribuição questionada no acompanhamento. Saída: fichamento individual sem citações não localizadas.
- [ ] **T01.07** Fichar Bowly na versão efetivamente disponível, registrando o que se aplica à geração e o que precisa ser demonstrado para SCP. Saída: fichamento e implicações para ART-07.
- [ ] **T01.08** Fichar Bartz-Beielstein com requisitos aplicáveis ao piloto e à reprodutibilidade. Saída: fichamento com ligação explícita às decisões do protocolo.
- [ ] **T01.09** Fichar Chvátal e registrar o papel da heurística de referência, caso seja usada. Saída: afirmações e limites com páginas, sem converter uma heurística em método exato.
- [ ] **T01.10** Selecionar seções de fundamentos necessárias; conferir visualmente Wolsey e edições de Vazirani/Hochbaum/Karp antes de usá-las. Saída: notas de leitura e identificação de versão, sem exigir leitura integral de livros.
- [ ] **T01.11** Construir matriz de literatura com problema, geração, fatores controlados, medidas, método, métricas e limitações. Saída: tabela com fonte/página; lacunas de evidência explícitas.
- [ ] **T01.12** Escrever um parágrafo de lacuna e contribuição compatível com a revisão focalizada. Saída: justificativa rastreável, sem alegação geral de novidade não demonstrada.

**Pendências fora do caminho crítico:**

- [ ] **T01.13 — Aguardando fonte** Recuperar F1/F2/F3 e conferir correspondência A01–A36. Saída: ART-03; enquanto ausentes, usar evidências já disponíveis.
- [ ] **T01.14 — O** Receber o PDF de Perez (2018) e conferir identidade/versão. Não impedir M1 pela ausência.
- [ ] **T01.15 — O** Identificar referências completas de Markarian, Martínez e Martín-Santamaría mencionadas no histórico. Registrar inclusão justificada ou adiamento, sem inventar correspondência com o lote atual.
- [ ] **T01.16 — O** Fichar Akgün se houver necessidade de comparação CP/MIP ou geração discriminante; decidir se substitui outra leitura em vez de somar carga.
- [ ] **T01.17 — O** Fichar Contardo/Hertz para contextualizar variantes geométricas.
- [ ] **T01.18 — O** Reconciliar Shafi/Graph-SCP e fichar como contexto de métodos aprendidos.
- [ ] **T01.19 — O** Fichar Shahbazi como contexto de multicover, sem ampliar automaticamente a variante experimental.
- [ ] **T01.20 — O** Completar fichamentos restantes de fundamentos e de Perez, caso recuperado. Cada leitura extra deve justificar seu custo e contribuição.

## Fechar o método antes dos lotes

### T02 — Escopo, garantias e propriedades · ART-06, ART-07 · P1

**Dependência:** T01.06–T01.12 no alcance necessário às escolhas. **Compartilha 8h de M2 com T03.**

- [x] **T02.01** Separar factibilidade plantada de otimalidade no rascunho e no protótipo. Evidência: [protocolo](desenho-experimental.md) e [gerador](../../src/setcover/generator.py).
- [x] **T02.02** Documentar as medidas já implementadas: densidade, graus, Jaccard, duplicação e custos. Evidência: protocolo v0.1; não equivale a controle dos fatores.
- [ ] **T02.03** Fixar recorte: um backend, uma família de custos, tamanho candidato e fatores a estudar; justificar opcionais adiados. Saída: decisão de escopo e limites de generalização.
- [ ] **T02.04** Formular H1r/H2r com contraste mensurável e unidade experimental. Distinguir interação de uma combinação de dois efeitos aditivos e explicitar o trecho de H2 não coberto.
- [ ] **T02.05** Especificar construção com densidade e duplicação exata, caso escolhidas, preservando ou registrando mudanças em n, densidade, custos e graus. Saída: algoritmo proposto e restrições.
- [ ] **T02.06** Definir medidas nominais/realizadas, tolerâncias, tratamento de colunas vazias e regras de rejeição. Saída: especificação implementável, sem substituir células silenciosamente.
- [ ] **T02.07** Definir como observar a estrutura antes/depois de presolve e quais informações o backend disponibiliza. Saída: regra de instrumentação ou limitação explícita.

### T03 — Protocolo, análise e reprodução · ART-08–ART-10 · P1

**Dependência:** T02.03–T02.07. Ambiente executável integra M3; método integra M2.

- [x] **T03.01** Criar rascunho de protocolo com formulação e pendências. Evidência: [v0.1](desenho-experimental.md); revisão científica continua pendente.
- [ ] **T03.02** Selecionar backend exato por disponibilidade, licença/uso, recursos e acesso a eventos/bounds. Saída: nome e versão, papel de OR-Tools/MiniZinc explicitado, comparação entre backends adiada.
- [ ] **T03.03** Definir células candidatas, seeds, réplicas de instâncias e necessidade de repetições do solver. Saída: desenho com unidade de análise e pareamento, se houver; não tratar repetições como instâncias independentes.
- [ ] **T03.04** Definir métricas e eventos: solução inicial, alvo de qualidade, incumbente, bound, gap e prova. Especificar alvo utilizável quando o ótimo não é conhecido e regras quando o evento não ocorre.
- [ ] **T03.05** Definir threads, tempo, memória, presolve, tolerâncias, ordem de execução e separação entre modelagem/resolução. Saída: protocolo de recursos e campos de ambiente.
- [ ] **T03.06** Escrever plano de análise: contrastes H1r/H2r, censura, falhas, correlação de medidas, incerteza, multiplicidade e regras de conclusão exploratória. Saída: ART-09.
- [ ] **T03.07** Definir o orçamento candidato de máquina e o que o piloto deve medir. Saída: número de execuções e teto estimado, separados das 4h semanais de dedicação.
- [ ] **T03.08** Revisar método com a orientação e registrar ajustes. Saída: protocolo v1 para piloto; sem resposta, manter “aguardando revisão” e avançar somente em trabalho independente.
- [ ] **T03.09** Preparar ambiente e instruções de instalação/reprodução; registrar versão de Python, dependências, backend, máquina e armazenamento. Saída: ART-10 executado em ambiente limpo.

## Construir e verificar o pipeline mínimo

### T04 — Gerador e validação · ART-11–ART-13 · P1

**Dependência:** especificação T02 e protocolo T03. **Compartilha 16h de M3 com T05 e ambiente T03.09.** Melhorias além do recorte ficam adiadas.

- [x] **T04.01** Implementar geração binária com cobertura, custos positivos, seed e densidade discretizada. Evidência: [gerador v0.1](../../src/setcover/generator.py).
- [x] **T04.02** Salvar configuração, cobertura plantada, descritores e hash; recusar sobrescrita da saída. Evidência: gerador e [comando](../../src/setcover/__main__.py).
- [x] **T04.03** Verificar protótipo com testes de factibilidade, densidade, medidas, serialização, entradas inválidas, corrupção e sobrescrita. Nove testes passaram em 21/10; não repetidos neste planejamento.
- [ ] **T04.04** Implementar os fatores escolhidos em T02.05 e incrementar a versão do gerador. Saída: combinações candidatas produzidas ou rejeitadas com motivo.
- [ ] **T04.05** Verificar propriedades realizadas em exemplos pequenos calculáveis e extremos. Saída: evidência de controle, tolerâncias e dependências observadas; identificar limitações do gerador.
- [ ] **T04.06** Definir IDs de instância e incluir metadados da célula e tentativa de geração. Saída: instâncias rastreáveis a configuração, seed e versão.
- [ ] **T04.07** Avaliar custo de memória e descritores no tamanho candidato. Saída: decisão de manter cálculo exato ou documentar alternativa; só otimizar se necessário.
- [ ] **T04.08 — O** Implementar quase duplicação, controle de sobreposição ou outras famílias. Exige mudança de escopo, especificação e tempo adicional.

### T05 — Solver, execução e registros · ART-13–ART-16 · P1

**Dependência:** T03.02, T03.04–T03.05 e instâncias válidas de T04; a integração final usa T04.04–T04.06.

- [ ] **T05.01** Implementar modelo de SCP no backend escolhido. Saída: variáveis, objetivo e restrições coerentes com o protocolo.
- [ ] **T05.02** Implementar verificador independente de solução. Saída: checagem de domínio, cobertura e custo, incluindo rejeição de soluções adulteradas.
- [ ] **T05.03** Criar enumeração apenas para casos pequenos e comparar objetivos com o solver. Saída: casos de ótimo conhecido, inviabilidade e múltiplos ótimos verificados.
- [ ] **T05.04** Implementar esquema de instância/execução/tentativa e log de eventos. Saída: tempos separados, soluções, bound/gap e indisponibilidade de métricas documentados.
- [ ] **T05.05** Tratar timeout com/sem solução, prova, erro e interrupção; memória quando detectável. Saída: estados testados sem inventar medidas ou confundir falha com censura normal.
- [ ] **T05.06** Implementar persistência e retomada sem sobrescrever tentativas. Saída: tentativa interrompida preservada e nova tentativa identificada.
- [ ] **T05.07** Executar um caso de ponta a ponta e conferir logs/ambiente/solução/hash. Saída: ART-13 aceito para iniciar o piloto.
- [ ] **T05.08 — O** Implementar parser e manifesto OR-Library e uma campanha externa separada. Saída: ART-16; não é requisito do estudo reduzido.

## Medir viabilidade e congelar o estudo

### T06 — Piloto · ART-17, ART-18 · P2

**Dependência:** M3 e ART-09. **Orçamento M4:** 8h.

- [ ] **T06.01** Criar configuração pequena do piloto com casos fáceis, extremos e células candidatas. Saída: limites, seeds e ordem registrados.
- [ ] **T06.02** Executar e auditar cada tentativa; conservar falhas e rejeições. Saída: manifesto do piloto, logs e verificação das soluções.
- [ ] **T06.03** Comparar fatores solicitados/realizados e medir dependências, colunas eliminadas e duplicação entre instâncias. Saída: diagnóstico do gerador e presolve.
- [ ] **T06.04** Verificar eventos de solução, alvo de qualidade e prova; calcular censura/falhas. Saída: diagnóstico da capacidade de observar H1r/H2r.
- [ ] **T06.05** Estimar custo total de CPU, memória, disco e supervisão para a campanha. Saída: orçamento compatível com equipamento e calendário.
- [ ] **T06.06** Redigir relatório e revisar com a orientação o que manter, reduzir ou repetir. Saída: ART-18 e decisão de liberação; qualquer repetição diagnóstica fica identificada.

### T07 — Campanha principal · ART-19, ART-20 · P2

**Dependência:** M4, protocolo e análise revisados. **Orçamento M5:** 8h de trabalho humano; tempo de máquina separado.

- [ ] **T07.01** Congelar revisão de código, ambiente, protocolo, fatores/níveis, réplicas, seeds e regras de análise. Saída: ART-19 com data anterior à campanha.
- [ ] **T07.02** Gerar instâncias e manifesto, validando medidas, hashes e exclusões previstas. Saída: todas as células contabilizadas.
- [ ] **T07.03** Executar lotes na ordem registrada e acompanhar recursos; documentar interrupções e novas tentativas. Saída: logs imutáveis e estado de cada execução.
- [ ] **T07.04** Auditar cobertura da campanha: previstos, executados, rejeitados, erros e censurados. Saída: tabela de completude; não excluir seletivamente resultados difíceis.
- [ ] **T07.05** Arquivar dados brutos com hashes, localização e instruções de recuperação. Saída: ART-20 aceito; dados ignorados pelo Git com cópia verificável fora dele.
- [ ] **T07.06 — O** Executar validação externa se ART-16 tiver sido realizado e houver orçamento. Relatar separadamente.

## Analisar, escrever e entregar

### T08 — Análise · ART-21 · P2

**Dependência:** ART-09 e ART-20. **Orçamento M6:** 8h.

- [ ] **T08.01** Derivar tabela de análise dos logs, conferindo unidades, tentativas e estados. Saída: transformação reproduzível, sem edição manual de resultados.
- [ ] **T08.02** Produzir diagnóstico de distribuição das propriedades, falhas e censura. Saída: tabelas e figuras com contagens e procedência.
- [ ] **T08.03** Avaliar o contraste/interação de H1r conforme plano e quantidade de dados. Saída: estimativa e incerteza quando sustentadas; caso contrário, descrição e limitação explícita.
- [ ] **T08.04** Avaliar obtenção de soluções e prova em H2r, preservando censura e metas não alcançadas. Saída: comparação compatível com os eventos realmente registrados.
- [ ] **T08.05** Verificar sensibilidade prevista e separar qualquer exploração adicional. Saída: conclusões restritas ao recorte, com referências a tabelas e gráficos reproduzíveis.

### T09 — Redação e pacote final · ART-22, ART-23 · P2

**Dependência:** introdução/método usam T01–T03; resultados/discussão usam T08. **Orçamento:** 16h de redação em M7 + 4h de finalização em M8, com reserva de 4h para atrasos. As notas produzidas nas etapas anteriores alimentam o texto.

- [ ] **T09.01** Definir formato de entrega e estrutura do texto após T00.06. Saída: sumário com problema, contribuição, revisão, método, resultados, discussão e conclusão.
- [ ] **T09.02** Consolidar introdução, revisão focalizada e lacuna a partir dos fichamentos. Saída: citações válidas e contribuição delimitada.
- [ ] **T09.03** Redigir método com detalhes suficientes de geração, backend, recursos, desenho, censura e reprodução. Saída: texto consistente com a versão congelada.
- [ ] **T09.04** Redigir resultados e discussão a partir de ART-21. Saída: afirmações ligadas a evidências, hipóteses inconclusivas ou negativas tratadas explicitamente.
- [ ] **T09.05** Revisar o texto com a orientação e registrar correções, bibliografia e limitações. Saída: versão final revisada no formato combinado.
- [ ] **T09.06** Reproduzir uma amostra em ambiente limpo, restaurando os dados do arquivo. Saída: registro de execução e limites de reprodutibilidade.
- [ ] **T09.07** Preparar manifesto final com código, configuração, dados, logs, análise e texto; conferir links e acesso. Saída: ART-23 e entrega identificada por versão.
- [ ] **T09.08 — O** Adaptar a entrega para submissão a evento/periódico, se destino, prazo e carga forem definidos.

## Atualização documental — 04/11/2026

**Revisão v0.3:** o [protocolo atual](desenho-experimental.md) especifica estudo exploratório, H2r bilateral/decomposta e diagnósticos do alvo/piloto. Próximas ações de até 2 h: (1) revisar com a orientação o alcance e a referência gulosa usando seções 1, 7 e 12; (2) preparar a matriz de auditoria por célula da seção 5.1 e conferir critérios da seção 11. Registrar horas dentro das sessões existentes, sem somar carga ao plano. T02/T03 continuam pendentes dos critérios de aceite; não houve execução. A descrição seguinte registra a versão anterior.

O [protocolo v0.2](historico/desenho-experimental-v0.2.md) prepara as especificações de T02.03–T02.07 e T03.02–T03.07, incluindo plano de análise integrado. As caixas permanecem abertas até revisão e verificações requeridas; não houve instalação, implementação ou campanha. Usar as sessões de até 2 h da seção 10 para revisar e depois implementar. Próxima ação recomendada: conferir as fontes focalizadas e discutir o alcance da intervenção de duplicação com perda de diversidade; decisões estão na seção 12. O trecho seguinte preserva a recomendação de 28/10.

## Próxima ação concreta — registro de 28/10

**Começar T01.04/T01.06:** resolver a versão de Bowly no catálogo e produzir o fichamento de Vasko com evidências. Usar o restante da primeira semana para T01.07. T00.06 pode ser resolvida em paralelo com a organização pessoal; não há necessidade de esperar PDFs adicionais para iniciar essas leituras.

Ao terminar uma sessão, registrar nesta tabela sem estimar horas retroativamente:

| Semana | Tarefas trabalhadas | Horas reais de Felipe | Entrega/evidência | Próxima ação |
| --- | --- | --- | --- | --- |
| 28/10–03/11 | Planejamento e inventário preparados com apoio automatizado; leituras ainda pendentes | Não informadas | Plano v2, mapa, tarefas e inventário local | T01.04, T01.06 e T01.07 |
