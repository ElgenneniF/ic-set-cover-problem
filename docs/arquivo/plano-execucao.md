# Plano de execução da pesquisa

Versão 2.0 | 28/10/2026 | Disponibilidade informada por Felipe: **4 horas por semana**

## Como usar o planejamento

Este documento define escopo, sequência, orçamento de tempo e marcos. O [mapa de artefatos](artefatos.md) define o que será entregue e como aceitar cada entrega. A [lista de tarefas](tarefas.md) é a lista operacional para marcar o que foi feito e escolher o próximo trabalho. O [acompanhamento](acompanhamento-pesquisa.md) guarda as fotografias datadas do progresso; [decisões](decisoes.md) registra mudanças de método.

Os IDs T01–T09 foram mantidos. T00 identifica organização e planejamento, e subtarefas como T04.03 permitem retomar o trabalho sem ambiguidade. ART-01–ART-24 identificam entregas e não se confundem com os IDs bibliográficos A01–A36.

A [versão anterior](historico/plano-execucao-v1.0.md) permanece como histórico. O cronograma e as prioridades desta versão substituem os anteriores. Este turno atualizou o planejamento e o inventário; não iniciou novos experimentos.

## Objetivo e recorte viável

**Adendo de 04/11/2026:** a [proposta v0.3](desenho-experimental.md) especifica o núcleo como estudo exploratório de famílias sintéticas, inclusive na opção de 20 instâncias por célula. Duplicação com n fixo implica perda de diversidade; H1r/H2r não isolam simetria. H2r compara bilateralmente diferenças nos tempos restritos de prova e de atingir/superar a referência gulosa, com decomposição dos efeitos. A comparação pareada com duplicação integral é alternativa de pergunta, não campanha adicional. Para planejamento daqui em diante, usar as seções 9–10 do protocolo: 84 h humanas remanescentes candidatas (72+12), até março de 2027, e envelope de 19 h de máquina; a tabela de 28/10 abaixo permanece histórica e não se soma a esse orçamento. Revisão da orientação, piloto e liberação continuam pendentes.

Pergunta original: como tamanho, densidade, sobreposição, simetria e custos influenciam a dificuldade de resolução exata do SCP? H1 trata de interações estruturais; H2 compara o efeito de simetria e quase duplicação na obtenção de soluções e na prova de otimalidade.

Com 4 horas semanais, o estudo recomendado concentra a primeira entrega em **um backend exato, uma família de custos, tamanho fixado após o piloto e dois fatores controláveis**. Candidatos: densidade e duplicação exata de colunas com custos iguais. Sobreposição e graus serão medidos como descritores para detectar dependências. A seleção é proposta de escopo a revisar, não resultado nem protocolo já aprovado.

Ao duplicar colunas, é preciso especificar como preservar dimensões e densidade, medir alterações colaterais e verificar o efeito do presolve. Se o gerador não conseguir separar os fatores, redesenhar o experimento ou restringir a interpretação. Não apresentar associações entre medidas correlacionadas como efeitos causais isolados.

**Alcance das hipóteses:** esse recorte investiga uma interação específica de H1 e a parte de H2 relacionada à duplicação exata. Não testa toda a formulação original, principalmente quase duplicação. O protocolo deverá escrever as hipóteses operacionais H1r/H2r, seus contrastes e suas limitações. Se houver poucas instâncias ou censura excessiva, os resultados serão exploratórios e descritivos; não prometer confirmação estatística.

### Núcleo e ampliações

| Núcleo da entrega | Ampliação condicionada a tempo e evidência |
| --- | --- |
| Quatro fichamentos centrais e notas de fundamentos | Fichamento completo de todas as 13 referências e expansão do acervo |
| Um backend exato com modelo e soluções verificados | Comparação entre backends/paradigmas e papel adicional de MiniZinc |
| Dois fatores candidatos; tamanho e família de custos fixos por campanha | Quase duplicação, múltiplos tamanhos, famílias de custo e controle de sobreposição |
| Piloto, campanha pequena rastreável e análise das limitações | Campanha externa OR-Library e desenho fatorial mais amplo |
| Relatório, código, dados e instruções reproduzíveis | Formatação de artigo para evento específico, se houver destino definido |

OR-Library continua relevante, mas é opcional nesta versão para caber na disponibilidade. Sem essa campanha, a entrega não alegará validação externa. GNN, multicover e variantes geométricas entram como contexto de literatura, sem implementação obrigatória.

## Situação verificada em 28/10

**Pronto no escopo atual:** estrutura de pastas e README; preservação do PDF histórico; captura de 13 citações; pasta para PDFs; inventário local de 12 arquivos com hashes; gerador mínimo com seed, cobertura factível, descritores e hash; configuração de demonstração; nove testes com execução bem-sucedida registrada em 21/10. Os testes não foram repetidos nesta revisão documental.

**Parcial:** conferência bibliográfica, protocolo v0.1, especificação do gerador, medidas e testes para o pipeline completo. Arquivo recebido não significa referência validada ou leitura concluída.

**Ainda falta:** fichamentos individuais, matriz de literatura, decisão de escopo e backend, ambiente reproduzível, gerador dos fatores escolhidos, solver, executor, piloto, campanha principal, análise, texto e pacote final.

O [catálogo](../bibliografia/catalogo.md) identifica versões divergentes e um arquivo sem identificação textual confirmada. Perez (2018) não foi localizado. F1/F2/F3 e referências históricas sem correspondência permanecem pendentes, mas não impedem começar a leitura dos materiais disponíveis.

## Capacidade, calendário e estimativas

De 28/10/2026 a 30/03/2027 há 22 blocos semanais de trabalho: **88 horas**, sendo **76 horas planejadas + 12 horas de reserva**. Usar duas sessões de 2 horas por semana, ou uma de 4 horas. As estimativas incluem leitura, compreensão, revisão e execução acompanhada por Felipe; automação pode ajudar, mas não elimina a revisão científica.

Março de 2027 é o prazo de referência existente; a data institucional exata e o formato de entrega ainda precisam ser confirmados. 31/03 é apenas o limite adotado para planejar. Férias ou semanas indisponíveis reduzem o orçamento e devem ser descontadas, não compensadas silenciosamente por mais horas.

| Janela proposta | Horas de Felipe | Entrega e marco | Condição para avançar |
| --- | ---: | --- | --- |
| 28/10–10/11 | 8 | M1: base bibliográfica prioritária; ART-02, ART-04, início de ART-05 | Quatro fichamentos centrais com páginas e divergências registradas |
| 11/11–24/11 | 8 | M2: escopo e protocolo para piloto; ART-06–ART-09 | Hipóteses operacionais, fatores, backend, métricas e análise escritos e revisados |
| 25/11–22/12 | 16 | M3: pipeline mínimo; ART-10, ART-12–ART-15 | Instância gerada, resolvida, validada e registrada; testes de extremos e falhas |
| 23/12–05/01 | 8 de reserva | Margem para atraso ou indisponibilidade de fim de ano | Não assumir trabalho ou disponibilidade nessas semanas |
| 06/01–19/01 | 8 | M4: piloto e orçamento; ART-17–ART-18 | Controle dos fatores e instrumentação suficientes; recursos estimados |
| 20/01–02/02 | 8 | M5: campanha congelada e dados; ART-19–ART-20 | Configuração/regras congeladas; todas as tentativas contabilizadas |
| 03/02–16/02 | 8 | M6: análise reproduzível; ART-21 | Tabelas/figuras rastreáveis, censura e limites reportados |
| 17/02–16/03 | 16 | M7: relatório completo; ART-22 | Método, resultados, discussão, bibliografia e limites revisáveis |
| 17/03–30/03 | 4 + 4 de reserva | M8: revisão e entrega; ART-23 | Amostra reproduzida em ambiente limpo e pacote final conferido |
| **Total** | **88** | **76 horas de trabalho + 12 de reserva** | Reestimar após M2 e M4 |

As horas são tetos de planejamento por frente, não estimativas de processamento do solver. Durante cada etapa, registrar notas que serão reaproveitadas no texto, para evitar depender de memória em fevereiro.

### Distribuição das próximas quatro semanas

| Semana | Sessão A — 2h | Sessão B — 2h |
| --- | --- | --- |
| 28/10–03/11 | Conferir versões prioritárias e fichar Vasko | Fichar Bowly; registrar limites da adaptação ao SCP |
| 04/11–10/11 | Fichar Bartz-Beielstein e extrair requisitos do protocolo | Fichar Chvátal, selecionar trechos de fundamentos e esboçar matriz/lacuna |
| 11/11–17/11 | Escrever escopo reduzido e H1r/H2r; definir fatores e descritores | Escolher backend e definir eventos de solução/prova, recursos e registros |
| 18/11–24/11 | Definir desenho candidato, regras de análise e orçamento de máquina | Revisar com a orientação e fechar protocolo para piloto; registrar alterações |

Leituras de Vasko, Bowly e Bartz-Beielstein são prioritárias pelo papel já atribuído no projeto; a conferência deverá confirmar esse uso. Chvátal fornece um fichamento de fundamento com escopo curto. Wolsey, Vazirani e Hochbaum serão consultados por seções necessárias. Se um fichamento não couber na sessão, reestimar o próximo bloco e reduzir ampliações; não marcá-lo como validado por haver terminado o horário.

## Dependências e pontos de revisão

1. **M1 → M2:** fontes centrais conferidas sustentam recorte e método. Materiais históricos ausentes não bloqueiam leituras disponíveis.
2. **M2 → M3:** implementar apenas fatores, métricas e backend especificados. Desenvolvimento exploratório pode ocorrer antes, mas não vale como método fechado.
3. **M3 → M4:** testar correção matemática e registros antes de gastar tempo com lotes.
4. **M4 → M5:** revisar viabilidade, censura e orçamento; só então congelar a campanha.
5. **M5 → M6 → M7 → M8:** auditar dados, analisar, consolidar texto e reproduzir a entrega. A redação de introdução e método começa antes de M7.

Felipe conduz as tarefas e valida as entregas; a orientação revisa escolhas científicas em M2, M4 e M7. A disponibilidade da orientação não foi combinada; enviar material com antecedência e usar o intervalo para tarefas independentes. Apoio automatizado pode preparar código e documentos, sempre com verificação de Felipe.

## Orçamento de máquina e campanha candidata

Calcular separadamente: número de células × réplicas de instância × configurações de solver × repetições por instância × limite de tempo. Acrescentar geração, serialização, memória/armazenamento, análise e margem explícita; paralelismo só entra após verificar recursos e interferência.

**Exemplo de dimensionamento, não configuração aprovada:** 2 níveis de densidade × 2 níveis de duplicação × 5 seeds = 20 instâncias. Com um backend, uma execução por instância e limite de 600 s, o teto da resolução sequencial seria 3h20, fora custos adicionais. Esses números não garantem precisão ou poder estatístico; o piloto deve decidir níveis, número de réplicas e limite. As execuções não substituem as horas de supervisão previstas no calendário.

Não comprar hardware ou assumir uso de nuvem para caber no prazo. Primeiro medir o equipamento disponível e reduzir a campanha de forma documentada.

## Critérios de corte e riscos

| Sinal observado | Resposta planejada | Consequência a declarar |
| --- | --- | --- |
| M2 demanda mais de 16 horas acumuladas de bibliografia/método | Adiar leitura integral de referências contextuais e manter um backend | Revisão focalizada, sem alegação de survey exaustivo |
| Gerador não controla densidade e duplicação de forma interpretável | Redesenhar construção; se necessário, estudar uma propriedade e suas covariáveis | H1r pode ficar sem teste; registrar resultado metodológico e limitação |
| Presolve elimina a estrutura de interesse | Registrar efeito e avaliar condição adicional somente se houver tempo | Conclusões restritas à configuração efetivamente estudada |
| Piloto quase todo trivial ou censurado | Ajustar tamanho/níveis/limite e repetir somente diagnóstico necessário | Congelamento adiado até haver respostas informativas |
| Prazo ou horas disponíveis diminuem | Remover opcionais, reduzir níveis/células com justificativa e priorizar relatório completo | Menor generalização; não remover falhas para melhorar resultados |
| Dados insuficientes para inferência | Relatar estatísticas descritivas, intervalos apropriados e limitações | Hipóteses permanecem inconclusivas quando necessário |
| Fonte ou revisão externa indisponível | Avançar nas tarefas independentes e manter a pendência explícita | Não atribuir validação ou aprovação inexistente |

## Rotina semanal

No início da semana, escolher na [lista de tarefas](tarefas.md) um conjunto que caiba em 4h, com no máximo duas tarefas em andamento. No fim, registrar IDs trabalhados, horas reais, artefatos alterados, evidência de verificação e próximo passo. A revisão de progresso usa até 15 minutos dentro das 4h, não como carga adicional.

Marcar uma tarefa concluída apenas após seu critério de aceitação; atualização do estado do artefato correspondente ocorre na mesma revisão. Não calcular percentual de pesquisa pelo número de caixas marcadas, porque as tarefas têm tamanhos diferentes. Datas vencidas devem ser replanejadas explicitamente.
