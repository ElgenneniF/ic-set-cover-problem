# Desenho experimental — proposta v0.3 para revisão

**Adendo técnico de 04/11/2026:** implementação e testes independentes estão no [relatório de engenharia](verificacao-engenharia-v03.md). As descrições abaixo de “não implementado” preservam o estado da proposta documental; o adendo é a fonte atual do estado técnico. Não houve aprovação nem piloto. Instalação concreta: Python 3.13.2, SCIP 10.0.2/PySCIPOpt 6.2.1. O relógio interno mostrou saltos de 1 s: a mudança proposta para escala externa exige revisão explícita, sem alterar silenciosamente a seção 6.

04/11/2026. **Proposta sem aprovação da orientação; não libera piloto ou campanha.** O conteúdo do [rascunho v0.1](historico/desenho-experimental-v0.1.md), de 21/10, foi preservado, ajustando apenas o link relativo ao plano após movê-lo para o histórico. Documentos de contexto: [plano v2](plano-execucao.md), [acompanhamento](acompanhamento-pesquisa.md), [decisões](decisoes.md), [artefatos](artefatos.md) e [tarefas](tarefas.md). Esta tarefa não implementou o pipeline nem executou experimentos.

## 1. Síntese da recomendação

**Natureza do estudo: exploratório, com contrastes definidos antes da campanha.** A pré-especificação reduz escolhas oportunistas, mas não torna este estudo uma confirmação das hipóteses originais. A [v0.2](historico/desenho-experimental-v0.2.md) foi preservada com ajuste apenas dos links relativos; esta revisão incorpora a avaliação crítica sem ampliar o núcleo experimental.

Recomenda-se **SCIP via PySCIPOpt, custos unitários, dimensões fixadas após o piloto e quatro células**, cruzando duas densidades com dois níveis de excesso de duplicatas exatas. Usar colunas de cardinalidade constante para manter exatamente dimensões, incidências e densidade entre níveis de duplicação. Na configuração principal, manter presolve e tratamento de simetria padrões da versão congelada.

Pergunta operacional: **nessa família sintética e configuração do solver, como variam os tempos restritos até provar otimalidade e até atingir ou superar a referência gulosa ao cruzar densidade com duplicação exata acompanhada de perda de diversidade de colunas?**

O desenho controla os dois fatores nominais, mas não identifica um efeito puro de “simetria”. Com n fixo, mais duplicatas significam necessariamente menos conjuntos distintos; também podem mudar graus das linhas, sobreposição e ótimo do problema reduzido. Os contrastes comparam distribuições produzidas por essa intervenção, incluindo mudanças colaterais. Não declarar efeito causal isolado de duplicação mantendo todo o restante constante; regressão com descritores que são consequências da geração não resolve essa limitação.

H1r investiga uma interação específica, sem demonstrar a predominância geral de interações postulada em H1. H2r compara diferenças entre famílias nos dois tempos, sem atribuí-las exclusivamente à simetria. Quase duplicação, simetria em sentido geral e proximidade garantida ao ótimo não serão testadas. OR-Library, outros backends, custos e tamanhos adicionais ficam fora do núcleo. Sem campanha externa, não alegar validade externa.

Números abaixo são **propostas de calibração**, não resultados, escolhas aprovadas ou cálculo de poder estatístico.

### 1.1 Avaliação incorporada nesta revisão

| Problema identificado | Alteração realizada | Limitação remanescente |
| --- | --- | --- |
| Duplicação confundida com diversidade | Tratamento nomeado como intervenção conjunta; n e q relacionados por r=n-q | Não identifica efeito causal isolado de simetria |
| H1 original mais ampla que o desenho | H1r restrita à interação de dois fatores em segundos restritos | Não compara a importância de todas as propriedades/interações |
| C positivo interpretável como prejuízo à prova | H2r bilateral e decomposição obrigatória em Delta_P e Delta_G | Resultados pertencem às distribuições das células, não ao mesmo problema |
| Alvo guloso pode ter exigência desigual | Linguagem operacional e diagnósticos por célula de custo, bounds e eventos | Não é alvo comum de percentual de otimalidade |
| Presolve pode remover redundância | Manter padrão e distinguir desempenho completo de mecanismos da busca | Nem sempre será possível rastrear classes na representação transformada |
| Piloto agregado pode esconder célula sem eventos | Relatório por célula com estados conjuntos, empates e qualidade da captura | Três réplicas por célula não estimam precisão da principal |
| Réplicas/bootstrap poderiam sugerir confirmação | Inferência auxiliar ao estudo exploratório; regras de degeneração e influência explícitas | Sem garantia de poder ou cobertura finita dos intervalos |
| Custos externos pouco discriminados | Provisão externa desdobrada e instrumentação contabilizada dentro do solve | Estimativas dependem das medições do piloto |
| Versões anteriores precisam continuar verificáveis | v0.2 arquivada; documentos de gestão recebem adendos datados | Aprovação, implementação e validação continuam pendentes |

## 2. Estado verificado do projeto

Foram consultados README, os seis documentos de pesquisa solicitados além deste protocolo, catálogo, BibTeX, fontes locais da seção 13, gerador, CLI, testes, configuração e políticas de dados/resultados. Não foi localizado AGENTS.md no repositório ou nos ancestrais consultados. Existem mudanças locais anteriores, que não foram revertidas nem atribuídas a esta tarefa.

| Estado | Evidência e alcance |
| --- | --- |
| Implementado | Gerador 0.1.0, seed, custos inteiros positivos, cobertura factível, descritores, validação semântica e SHA-256; CLI recusa sobrescrita |
| Implementado sem controle fatorial | `k=floor(d*m*n+0.5)` incidências, uma sorteada por linha e as restantes em posições vazias; permite colunas vazias e duplicatas acidentais |
| Implementado como medida | Graus, Jaccard médio exato, excesso de padrões de coluna e de pares padrão/custo; medir não equivale a controlar |
| Testes existentes | Nove testes de cobertura/densidade, reprodução, descritores, custos de duplicatas, entradas inválidas, corrupção, semântica e sobrescrita. Aprovação registrada em 21/10; não repetidos nesta tarefa documental |
| Configuração existente | Demonstração m=12, n=20, d=0,2, seed=42, custos 1–10; não é piloto |
| Proposto aqui | Construção de peso constante, backend, hipóteses, desenho, instrumentação, análise e orçamento |
| Sem validação executada | Novo gerador, instalação do backend, eventos, controle de recursos, tempos, precisão amostral e reprodução integral |
| Bibliografia | 13 entradas e 12 PDFs no catálogo. Consulta focalizada nesta tarefa não conclui fichamentos ou valida todo o BibTeX |

O gerador atual privilegia matrizes obtidas por sua cobertura inicial; não é uniforme entre matrizes factíveis com o mesmo número de incidências. Ele não controla duplicação, sobreposição ou simetria e não planta ótimo. Preservar a demonstração; a família nova exige versão e esquema novos, sem alterar silenciosamente o significado dos campos antigos.

## 3. Formulação e controle dos fatores

### 3.1 Formulação

Minimizar `sum_j x_j`, sujeito a `sum_j A_ij*x_j >= 1` para cada linha i, com variáveis binárias. A é binária, m×n, e `c_j=1`. É o caso unitário do SCP ponderado provisório de D02. Uma cobertura factível conhecida não é um certificado de otimalidade.

### 3.2 Construção proposta, ainda não implementada

Nesta seção k significa cardinalidade de **cada coluna**, diferentemente do uso histórico para incidências totais. Definir `d=k/m`, q padrões distintos, `r=n-q` excesso de duplicatas e `rho=r/n`. Adotar `rho in {0, 1/2}`, n par. Para rho=0, q=n suportes únicos; para rho=1/2, q=n/2 suportes, cada qual exatamente duas vezes. A distribuição de multiplicidades integra o tratamento: mesmo rho com uma classe enorme seria outro experimento.

1. Conferir viabilidade matemática. Inicializar um fluxo pseudoaleatório exclusivo da instância.
2. Sortear uniformemente subconjuntos de k linhas. Rejeitar suportes já sorteados até obter q distintos; limitar a 100*q sorteios por tentativa. Atingir o limite é falha registrada.
3. Rejeitar a tentativa inteira se a união não cobrir todas as m linhas. Não reparar seletivamente linhas: isso mudaria a distribuição.
4. Expandir cada suporte em uma ou duas colunas conforme rho. Permutar a ordem das colunas aleatoriamente, preservando mapa de classes; custos sempre 1.
5. Registrar um representante de cada classe como cobertura factível conhecida. Calcular a cobertura gulosa separadamente, sem afirmar que a cobertura de representantes é boa ou ótima.
6. Recalcular propriedades e validar a matriz final. Permitir até 100 tentativas completas por ID; se esgotadas, registrar `generation_failed`, sem substituir nível ou seed. O piloto decidirá eventual redesenho.

Sem truncamento, a coleção de q suportes é uniforme entre coleções distintas de tamanho q, condicionada à cobertura. Os tetos limitam a possibilidade de entrega; não autorizam escolher instâncias pelo tempo de resolução. A distribuição é restrita a peso constante e não representa todo SCP.

**Dedução matemática:** todas as colunas têm k incidências, logo `nnz=n*k` e `density=k/m`, independentemente de rho. União completa garante factibilidade. Suportes únicos antes da expansão garantem q classes e excesso n-q. Custos iguais tornam idênticos os excessos estrutural e de pares suporte/custo. Não há colunas vazias. Suportes distintos com mesma cardinalidade não têm inclusão estrita entre si, eliminando uma forma simples de dominância de colunas, mas não outras reduções.

### 3.3 Viabilidade matemática e células de exemplo

Exigir inteiros m,n positivos, `1<=k<=m`, `1<=q<=n`, `q<=binomial(m,k)` e `q*k>=m`. As duas últimas condições permitem uma coleção de q suportes cobrindo as linhas: construir primeiro `ceil(m/k)` suportes distintos com união completa e completar com suportes ainda disponíveis. Isso prova existência, não eficiência da rejeição. O tratamento em pares exige n par e q=n/2. Densidades viáveis estão na grade k/m. Para k=m existe apenas um suporte, tornando impossível rho=0 quando n>1. A condição genérica `d>=1/n` do protótipo não basta; em pares também é necessário `d>=2/n`.

Para tornar a demonstração construtiva: se k<m, dividir as linhas em blocos de k; quando houver resto, completar o último bloco com linhas já usadas. O último suporte contém linhas novas e difere dos anteriores. São ceil(m/k) suportes distintos com união completa; os demais vêm dos k-subconjuntos ainda não usados. Para k=m, um único suporte basta. Essa construção serve apenas como prova de existência: não substitui o algoritmo aleatório especificado, pois produziria outra distribuição.

| m | n | k | d realizado | rho | q | nnz |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | 400 | 10 | 0,10 | 0 | 400 | 4.000 |
| 100 | 400 | 10 | 0,10 | 0,50 | 200 | 4.000 |
| 100 | 400 | 20 | 0,20 | 0 | 400 | 8.000 |
| 100 | 400 | 20 | 0,20 | 0,50 | 200 | 8.000 |

Essas células são matematicamente viáveis; não se sabe se têm dificuldade útil. A média dos graus das linhas é `n*k/m` em cada densidade. Em pares, todos esses graus são pares; sua distribuição e variância não ficam controladas. Existem q pares de colunas idênticas, fração `q/binomial(n,2)=1/(n-1)`: rho=50% não significa 50% de pares idênticos.

Medir Jaccard médio tanto na matriz expandida quanto entre suportes únicos, min/média/desvio/máximo dos graus, linhas idênticas, q e multiplicidades. Sobreposição entre classes continua variável. Não chamar Jaccard alto de simetria. Custos distintos em colunas iguais quebrariam equivalência de objetivo e introduziriam dominância por menor custo; por isso não sortear custos após a expansão. Permutar cópias de mesmo custo preserva o modelo, mas outras simetrias podem existir: excesso de duplicatas não conta o grupo completo.

**Aceite da instância:** domínio binário; dimensões; k em cada coluna; união completa; custos 1; q e excessos exatos; multiplicidades todas 1 ou todas 2 conforme célula; `nnz=n*k`; densidade racional k/m; certificado factível; descritores recalculados e hashes. Comparar inteiros/racionais, sem tolerância para aceitar células erradas. Guardar toda rejeição com motivo.

### 3.4 Limite de identificação e alternativa mínima

É impossível manter simultaneamente n e q fixos e variar r=n-q. O desenho também não fixa automaticamente graus e sobreposições. Células com rho diferente não são o mesmo problema com “mais simetria”: têm coleções distintas e podem ter ótimos distintos. Conclusões devem se referir ao efeito conjunto da intervenção de geração.

Se a orientação exigir o mesmo problema combinatório, gerar uma base de q suportes únicos e comparar a base com a duplicação de **todas** as colunas. Ótimo e densidade permanecem, mas n e nnz dobram. Parear por base; interpretar como custo de representação redundante, confundido com tamanho de entrada. Manter duas densidades permitiria uma interação com essa intervenção, sob hipóteses e protocolo renomeados. Não é isolamento de simetria.

Essa comparação pareada é **alternativa de pergunta científica**, não um braço adicional da campanha de 80 execuções. Só substituirá o núcleo por decisão documentada antes de novos dados, com análise e orçamento próprios.

Se nenhum controle couber no prazo, mínimo seguro: rho=0, duas densidades e 10 instâncias por nível. Estudar apenas diferenças de desempenho e descritores; H1r de interação e H2r ficam sem teste. Não disfarçar ausência de controle com covariáveis numa amostra pequena.

## 4. Backend, configuração e presolve

### 4.1 Escolha e disponibilidade

SCIP/PySCIPOpt oferece modelagem Python, eventos e bounds relevantes sem depender de acesso institucional a solver comercial. O SCIP declara licença Apache 2.0 [S1]. A instalação oficial oferece wheels Windows x86-64 com SCIP incluído [S2]; testar a combinação concreta de Python e pacote. MiniZinc não será camada adicional; OR-Tools, por ser uma suíte, não define sozinho um backend. Não há comparação experimental entre bibliotecas neste núcleo.

**Versão candidata:** PySCIPOpt 6.2.1, documentação de eventos/API consultada [S3–S4]. Fixar também SCIP e LP solver efetivamente vinculados ao pacote, imprimindo versões antes do piloto. A página corrente de parâmetros consultada identifica SCIP 10.1.0; não presumir que seja o binário embutido. Essa compatibilidade permanece pendente. Se API/parâmetro diferir, revisar antes do piloto. Propor ambiente Python 3.12 de 64 bits, com patch e dependências congelados após teste. Nenhuma instalação foi executada ou validada nesta tarefa.

| Item | Configuração proposta a verificar/exportar |
| --- | --- |
| Resolução | `optimize()`, sem modo concorrente |
| Threads | `parallel/maxnthreads=1`, `lp/threads=1`; bibliotecas auxiliares com uma thread |
| Tempo | `timing/clocktype=2`; `limits/time=120` piloto, 600 principal |
| Memória interna | `limits/memory=2048` MB |
| Otimalidade | `limits/gap=0`, `limits/absgap=0` |
| Tolerâncias | `numerics/feastol=1e-6`, `numerics/dualfeastol=1e-7`; demais padrões exportados |
| Seeds | `randomization/randomseedshift=0`, `randomization/permutationseed=0`, `randomization/lpseed=0` |
| Presolve, simetria, cortes, heurísticas | Padrões da versão congelada, salvos integralmente |

Nomes/unidades foram conferidos em [S5]; testar sua existência no binário. “Exato” descreve o método, não aritmética racional certificada: status ótimo depende das tolerâncias. Verificação inteira independente da solução confirma cobertura/custo, não toda a prova dual.

Usar mesma máquina, energia e perfil de desempenho, sem cargas intensas ou solvers concorrentes. Registrar CPU, núcleos, RAM, SO/build, arquitetura, Python, pacotes, SCIP, LP solver, compilação e variáveis de threads. Evitar suspensão/atualização durante lotes; não prometer identidade bit a bit entre máquinas.

O limite interno de memória não é teto físico de RAM. Propor monitoramento de RSS e encerramento separado acima de 3 GiB; liberar somente se houver folga para SO e processo. Watchdog externo da resolução em tau+30 s, com acionamento classificado `interrupted_watchdog`, não timeout administrativo. Registrar overshoot, inclusive atraso de monitoramento. Reduzir dimensões se recursos não couberem.

### 4.2 O que o presolve implica

**Dedução:** com custos positivos iguais, uma cobertura que usa duas cópias pode perder uma sem perder cobertura e reduzindo custo. Manter um representante por classe conserva o ótimo. Isso permite eliminar duplicatas, mas não demonstra qual rotina uma versão do SCIP executará. Presolve, propagação, tratamento de simetria e busca podem aproveitar redundância de formas distintas.

Guardar tempo/log de presolve, variáveis e restrições antes/depois, reduções e soluções nessa fase quando acessíveis. Redução global de variáveis não demonstra eliminação de duplicatas específicas. Testar mapeamento em exemplos pequenos; se indisponível, usar `duplicate_classes_after_presolve=null` com motivo. A representação transformada pode nem ser uma matriz de cobertura comparável.

Se a redundância desaparecer antes da busca, H2r ainda descreve execução completa com configuração padrão, mas não uma busca exposta à simetria original. Efeito nulo ou benefício são admissíveis. Diagnóstico opcional no piloto: `setPresolve(SCIP_PARAMSETTING.OFF)` [S4], demais configurações iguais. Não afirmar que isso desliga propagação e simetria. Não promover esse diagnóstico à principal por produzir sinal favorável; nova condição exige hipótese, orçamento e revisão prévios.

## 5. Piloto e campanha principal candidata

| Etapa | Dimensões (m,n) | Densidades | rho | Réplicas/célula/tamanho | Configurações × repetições | Limite | Execuções |
| --- | --- | --- | --- | ---: | --- | ---: | ---: |
| Piloto inicial | (100,400), (200,800) | 0,10; 0,20 | 0; 0,50 | 3 | 1 padrão × 1 | 120 s | 24 |
| Uma recalibração no máximo | Um tamanho ajustado | Dois níveis pela regra abaixo | 0; 0,50 | 3 | 1×1 | 120 s | até 12 |
| Principal recomendada | Um tamanho congelado | Dois congelados | 0; 0,50 | 20 | 1×1 | 600 s | 80 |
| Principal reduzida, alternativa | Mesmo desenho | Dois | Dois | 10 | 1×1 | 600 s | 40 |
| Diagnóstico opcional | Instâncias do piloto, menor tamanho viável | Dois | Dois | 3 | Uma execução extra sem presolve | 120 s | +12 |
| Ampliação opcional | Principal, mesmos níveis | Dois | Dois | +10 | 1×1 | 600 s | +40 |

**Unidade experimental:** instância gerada independentemente. Três por célula no piloto só dão diagnóstico grosseiro. Vinte na principal é compromisso custo/precisão, sem poder calculado. Uma seed de solver fixa concentra replicação na variabilidade de instâncias; conclusões ficam restritas a essa configuração. Repetições do solver não são novas instâncias.

**Seeds:** manifesto prévio com fluxo exclusivo para `(fase,tamanho,célula,réplica)`. Derivar inteiros dos primeiros 64 bits de SHA-256 de uma string UTF-8 com campos e seed-mestre publicada; não usar `hash()` do Python. Registrar algoritmo pseudoaleatório e versão. Tentativas avançam o fluxo da instância; não procurar seeds difíceis. Usar fluxo separado para ordem de execução e seeds novas na principal.

Não há pareamento científico entre células: número de réplica igual não cria pares. Intercalar células em blocos de agenda, com uma instância por célula e ordem aleatória dentro do bloco, registrando sessão e posição. Isso reduz deriva temporal; não equivale a compartilhar matriz-base. Se mudar máquina/configuração, interromper e revisar. Na alternativa de duplicação integral, o bloco científico é a base e a análise preserva seus pares.

### 5.1 Calibração sem buscar significância

O relatório deve ter uma linha por célula e tamanho, com: fatores nominais/realizados e rejeições; q/multiplicidades; graus/Jaccard; número de eventos de alvo e prova; eventos no presolve; empates entre eventos; estados sem alvo, alvo sem prova e prova; erros de captura; tempos de construção/resolução, memória e disco. Usar o horizonte comum do piloto (120 s) para essas contagens. Descrever separadamente provas com T_P-T_G maior que a resolução temporal aferida; não selecionar instâncias por apresentarem essa separação.

1. Corrigir primeiro invalidez, perda de eventos ou falhas de recursos. Não compensar bugs mudando fatores.
2. Preferir o menor tamanho em que ao menos 3/12 execuções levem mais de 1 s até prova, ao menos 3/12 provem em 120 s e pelo menos metade alcance o alvo. Examinar cada célula: censura total limita contrastes. Limiares são operacionais, não estatísticos.
3. Se ambos os tamanhos forem triviais (ao menos 10/12 provas abaixo de 1 s em cada), testar (400,1600) na única recalibração. Se ambos tiverem censura excessiva (ao menos 10/12 sem prova), testar (50,200). Se um for trivial e outro excessivo, testar (150,600). Manter d/rho. Nos demais casos, usar menor tamanho que atenda ao item 2 ou registrar calibração insuficiente.
4. Se somente uma densidade for sistematicamente trivial/censurada, é admissível aproximar níveis para 0,12/0,16, em tamanho múltiplo de 50, **em substituição** à recalibração de tamanho. Justificar por observabilidade, nunca por sinal, p-valor ou contraste maior. Não percorrer grades até encontrar efeito.
5. Sem eventos úteis após recalibração, não iniciar nova busca automática: adotar estudo descritivo de limites ou revisar escopo com a orientação. Se o alvo guloso for sempre imediato, declarar sua facilidade; não trocá-lo por percentual de melhor resultado posterior.
6. Os 600 s da principal são uma proposta comum a todas as células. O piloto de 120 s não garante resolução nesse prazo. Qualquer mudança deve anteceder congelamento e recalcular orçamento. Não estender seletivamente timeouts da principal.

Critério adicional: antes de liberar a principal, classificar cada célula como informativa no horizonte, quase instantânea, totalmente censurada ou tecnicamente inválida. Se alguma não apresentar prova, ou todos os pares de eventos forem indistinguíveis na resolução do relógio, a revisão deve declarar H1r/H2r potencialmente não identificáveis com a precisão disponível. É possível optar por campanha descritiva com os mesmos níveis; isso não autoriza mais recalibrações ou troca de alvo. Falha de captura bloqueia o endpoint afetado; ausência real de eventos é resultado, não falha a corrigir por seleção de dados.

Congelar pergunta, dimensões, níveis, réplicas, alvo, gerador, parâmetros, seeds/ordem, recursos, esquema, análise e falhas após relatório do piloto e revisão de M4/T03.08 prevista no projeto. Todos os dados exploratórios, diagnósticos e recalibração ficam em `results/pilot/`, fora das estimativas principais. A principal usa instâncias novas e `results/main/`.

## 6. Qualidade, prova e instrumentação

### 6.1 Alvo reproduzível sem ótimo conhecido

Antes da execução, construir cobertura gulosa: escolher maior número de linhas ainda descobertas por custo; como c=1, maximizar cobertura nova. Desempatar pelo suporte em ordem lexicográfica de índices de linhas, depois pelo índice original. Parar ao cobrir tudo, sem busca local. Validar e guardar conjunto, custo G, versão, tempo e hash. A heurística se baseia em Chvátal [B4]; desempate é escolha desta proposta.

O endpoint é **atingir ou superar a referência gulosa**, isto é, obter incumbente do solver com U<=G. Não usar “boa solução” como sinônimo de proximidade ao ótimo. Não fornecer solução gulosa, G ou cobertura plantada ao solver como warm start, cutoff ou critério de parada: isso tornaria o evento trivial por construção. G é externo à trajetória, mas sua dificuldade relativa pode variar entre células. Reportar G e `G/ceil(m/k)` como diagnóstico de escala, não gap ao ótimo; `ceil(m/k)` é bound inferior combinatório porque cada coluna cobre no máximo k linhas.

**Diagnóstico da exigência do alvo:** por célula, mostrar distribuição de G e G/ceil(m/k), proporção que supera a referência antes de 1 s, durante presolve e até tau, e distribuição de U_final/G entre execuções com solução (informar também quantas não têm solução). Se houver ótimo provado, reportar G/z* apenas nesse subconjunto, com seu tamanho e aviso de seleção pelas instâncias resolvidas. Com bound final válido L>0, G/L é somente um limite superior para G/z*, dependente da força do bound; não é razão observada de aproximação. Esses diagnósticos não alteram G, não filtram instâncias e não entram automaticamente como ajustes de H2r. Se G for relativamente mais fácil numa célula, atribuir parte possível da diferença ao alvo específico da instância, sem chamar a comparação de qualidade uniforme.

Alternativas: `(1+epsilon)*z*` depende de ótimo desconhecido; alvo via bound certificado mistura progresso primal e dual; melhor solução posterior depende do orçamento e talvez da própria trajetória. Nenhuma é primária. Se houver análise futura com referência posterior, fixar previamente algoritmo/orçamento independente, executá-lo em todas as instâncias e guardar dados separados. Sem certificado, chamar de melhor valor conhecido, não ótimo. Não usar mínimo da trajetória avaliada como seu próprio alvo nem excluir instâncias sem prova.

### 6.2 Relógios e eventos

Origem do tempo: início da resolução, incluindo transformação/presolve; construção do modelo fica fora. Registrar relógio monotônico externo e tempo interno de parede, escolhendo este como escala dos eventos após teste de consistência. Capturar `BESTSOLFOUND` desde o início [S3], com solução original recuperável, U, L e timestamp. Coletar estado final independentemente. Tempo de prova primário é término com status ótimo, não descoberta da última solução.

Verificar callbacks durante presolve em casos pequenos. Se o evento não foi capturado, não inventar horário retrospectivo. Caso a API ofereça tempo original da solução, usá-lo apenas após teste da mesma escala/origem e registrar a procedência.

| Campo | Definição/tratamento |
| --- | --- |
| `generation_s`, `descriptors_s`, `reference_s` | Custos externos de geração, descritores e gulosa |
| `load_s`, `build_s` | Leitura/validação inicial e criação/configuração do modelo |
| `solve_wall_s`, `solve_internal_s`, `process_cpu_s` | Parede externa de optimize, tempo interno e CPU; não somar entre si |
| `validation_s`, `write_s`, `total_wall_s` | Verificação, escrita final e duração total externa da tentativa, sem dupla contagem |
| `T_first` | Primeiro incumbente factível validado, com indicador de ocorrência |
| `T_G` | Primeiro incumbente validado com U<=G, com indicador próprio |
| `G`, `reference_solution`, `reference_version` | Custo, certificado/hash e regra da referência; diagnósticos derivados por célula, sem fornecer dados ao solver |
| `T_P` | Término com status ótimo e solução válida; indicador separado |
| `U_final`, `L_final` | Melhor custo factível do solver e bound inferior; infinitos/indisponíveis como null com motivo |
| `gap_abs`, `gap_rel` | `U-L` e `(U-L)/max(1,abs(U))`, só com bounds finitos coerentes; guardar também gap nativo, cuja convenção difere |
| Trajetória | Timestamp/tipo/U/L e ID/hash/caminho de solução a cada incumbente; bound nos eventos e log padrão, sem alegar trajetória dual contínua |
| Trabalho/recursos | Nós, iterações LP, tempo/reduções de presolve, pico RSS e memória interna quando acessíveis |
| Estado final | Status nativo e normalizado, causa da parada, limite, tempo observado e validação |

Métodos documentados em [S4]: `getSolvingTime`, `getDualbound`, `getPrimalbound`, `getGap`, `getNNodes`, `getNLPIterations`, `getStatus`, `writeStatistics` e exportação de parâmetros; validar estágios permitidos. Métrica não disponível é `null` e `missing_reason` (`unsupported`, `not_reached`, `instrumentation_failure` etc.), nunca zero. Campos secundários ausentes não impedem endpoints primários. Usar buffer e persistência periódica; medir sobrecarga no piloto, sem escrever log completo por nó.

Para execução normal, `T_G<=T_P`, pois ótimo não é pior que cobertura gulosa factível. Testar essa invariância para detectar eventos perdidos. Guardar empates e eventos no presolve. `T_P-T_G` é tempo depois de atingir o alvo, não CPU exclusivamente de prova; o solver continua melhorando soluções e bounds. Eventos são dependentes e devem ser analisados conjuntamente.

## 7. H1r/H2r e análise pré-especificada

### 7.1 Respostas no horizonte comum

Seja tau=600 s ou limite comum congelado. Para E em {P,G}, definir `Y_E=min(T_E,tau)` e `delta_E=1` somente se o evento ocorreu até tau. Sem evento, mas com acompanhamento íntegro até tau, Y=tau é **tempo restrito**, não conclusão no timeout. Evento após tau por overshoot não conta no horizonte.

Com acompanhamento até tau ou encerramento por ótimo, a média de Y estima `E[min(T,tau)]`, tempo médio restrito. **Dedução:** `min(T,tau)=integral_0^tau 1(T>t) dt`; a média é a área sob a curva empírica de não ocorrência. Não exige extrapolar além de tau ou ajustar sobrevivência paramétrica. Não calcular só a média das resolvidas.

Definir `W=Y_P-Y_G`, tempo restrito entre alvo e prova. W=0 tanto se nenhum evento ocorrer até tau quanto se ocorrerem juntos; mostrar esses estados separadamente. W maior pode vir de alvo mais rápido ou prova mais lenta; decompor efeitos antes de interpretar H2r.

### 7.2 Contrastes

Seja `mu_E(d,rho)` a média populacional restrita na distribuição da célula; dL/dH são densidades baixa/alta.

Os fatores são d e rho, este último com multiplicidades fixas 1 versus 2 e redução de q. Definir `Delta_E(d)=mu_E(d,0.5)-mu_E(d,0)` e `Delta_E=[Delta_E(dL)+Delta_E(dH)]/2`: diferenças entre famílias, em segundos restritos ao mesmo tau. Os pesos de 1/2 são pré-especificados, não dependem de quantas execuções terminarem. Valores positivos representam maior tempo restrito na família com duplicação/perda de diversidade.

| Hipótese | Resposta e contraste | Alcance |
| --- | --- | --- |
| H1r | `I_P=[mu_P(dH,0.5)-mu_P(dH,0)]-[mu_P(dL,0.5)-mu_P(dL,0)]`; nula I_P=0, alternativa bilateral | A intervenção de duplicação/diversidade tem efeito diferente por densidade, em segundos restritos. Não testa predominância geral de interações |
| H2r | `C=0.5*sum_d{[mu_P(d,0.5)-mu_P(d,0)]-[mu_G(d,0.5)-mu_G(d,0)]}=Delta_P-Delta_G`; nula C=0, alternativa bilateral | A diferença entre famílias não é igual para prova e referência gulosa; não identifica efeito exclusivo de simetria nem tempo exclusivamente dedicado à prova |

Não há direção universal justificada para I_P ou C: redução de diversidade e presolve podem alterar ambos os eventos. C>0 permanece uma possibilidade motivada por H2 original, não uma previsão confirmada pela bibliografia. Reportar Delta_P, Delta_G e contrastes de W por densidade; não esconder sinais opostos na média.

| Exemplo apenas aritmético (segundos) | C | Leitura correta |
| --- | ---: | --- |
| Delta_P=40, Delta_G=10 | 30 | Maior tempo restrito para ambos, com diferença maior para prova |
| Delta_P=-20, Delta_G=-40 | 20 | Ambos mais rápidos; alvo acelera mais. Não houve prejuízo à prova |
| Delta_P=0, Delta_G=-30 | 30 | Diferença inteiramente associada à obtenção mais rápida do alvo |

Esses números não são dados da IC. Para descrever “maior tempo de prova na família com duplicação”, exigir Delta_P positivo e apresentar sua incerteza; para “diferença maior na prova que no alvo”, mostrar também C e sua incerteza. Mesmo sinais claros não autorizam atribuição à simetria. Se alvo/prova forem imediatos ou ambos censurados, as comparações podem ficar inconclusivas. Não adicionar testes direcionais depois de ver os sinais.

### 7.3 Procedimento e incerteza

1. Auditar células, propriedades, falhas e estados. Apresentar n planejado/gerado/válido, frações de alvo/prova até tau, valores individuais e curvas acumuladas dos dois eventos. Separar sem alvo, alvo sem prova e prova. Não chamar essas curvas de performance profiles entre solvers.
2. Estimar quatro médias por endpoint, I_P, C, Delta_P e Delta_G em segundos; mostrar também divisão por tau. Evitar razões instáveis de tempos próximos de zero.
3. Quando houver acompanhamento íntegro até tau ou prova anterior, e dados não degenerados, usar bootstrap estratificado por célula, 10.000 reamostragens, seed 20261104, como avaliação auxiliar de incerteza [B5]. Timeout administrativo é registro completo para Y, embora censurado para T. Reamostrar **registro inteiro da instância**, com reposição, mantendo os dois endpoints/indicadores juntos. Recalcular I_P, C, Delta_P e Delta_G em cada amostra. Células independentes; não criar pares pelo número da réplica. Inferência vale para gerador, tamanho, seed de solver e ambiente fixados, condicionada à independência das instâncias e estabilidade das condições.
4. Mostrar intervalos percentis aproximados de 95% para I_P/C e também 97,5% cada, ajuste de Bonferroni para os dois contrastes principais. Trata-se de controle nominal: a cobertura finita do bootstrap não está garantida e o ajuste não corrige estimação ruim. Intervalos que excluam zero indicam incompatibilidade exploratória com contraste nulo sob essas condições, não confirmação de H1/H2 originais. Mostrar intervalos marginais de 95% para Delta_P/Delta_G como decomposição descritiva, sem criar novas conclusões formais por múltiplos testes. Mesmo 20 por célula não garante precisão; mais reamostragens não substituem novas instâncias.
5. Avaliar influência retirando uma instância por vez somente como diagnóstico; manter todas na estimativa final. Graus, Jaccard e reduções são análises exploratórias, não covariáveis automáticas para alegar isolamento causal.
6. Com menos de 15 registros com Y observável em qualquer célula, priorizar descrição. Em endpoint com mistura de eventos/censura, menos de 5 de qualquer tipo exige tratar intervalos como diagnóstico instável. Célula sem evento, tempos todos iguais no horizonte ou poucos valores efetivos não permitem interpretar bootstrap degenerado como certeza. Todas as provas observadas com tempos variados não são problema por si só. Se o sinal mudar ao retirar uma instância, declarar fragilidade; não excluir essa instância. Se horários/sessões mostrarem deriva importante, relatar sensibilidade e limitar inferência, pois reamostrar como independente não repara dependência ambiental. Esses critérios são salvaguardas propostas, não garantias de validade/poder; o estudo inteiro permanece exploratório.

Na alternativa de 10 por célula, assumir caráter exploratório/descritivo: contrastes pontuais, curvas, valores individuais e incerteza com ressalvas, sem “confirmar H1/H2”. Com censura dominante, concluir que os tempos não puderam ser distinguidos até tau. Modelos Cox/AFT e numerosas covariáveis não são necessários para o núcleo.

### 7.4 Falhas não são timeout

Timeout com/sem solução é censura administrativa de cada evento não ocorrido. `memory_limit`, `error`, `interrupted`, `interrupted_watchdog`, `invalid_solution`, `unexpected_infeasible` e `unbounded` são estados distintos. Os dois últimos contradizem a família factível, binária e limitada, exigindo investigação. Não descartar nem imputar Y=tau para falha antecipada.

Se falha persistir após a política de repetição, evento não observado até c<tau deixa Y no intervalo [c,tau]. Reportar sensibilidade dos contrastes com extremos compatíveis, preservando `Y_G<=Y_P` e eventos já observados. Não presumir censura independente para memória/erro e aplicar Kaplan–Meier automaticamente. Inferência principal exige dados completos ou falhas resolvidas pela política; caso contrário, descrição, limites e conclusão restrita. Análise de casos completos seria secundária e potencialmente enviesada.

## 8. Registros, validação e novas tentativas

| Registro | Campos mínimos |
| --- | --- |
| Campanha | ID/fase/data, versão/hash do protocolo, fatores/regras, manifestos de seeds/ordem, ambiente, parâmetros, revisão Git e estado dirty |
| Instância | ID/célula/réplica, seeds/tentativa, gerador/esquema, m/n/k/q/rho, matriz/custos/classes, certificado, G e cobertura gulosa, descritores, caminhos/hashes |
| Execução | ID/instance_id, configuração/seed, horários UTC e fuso, sessão/ordem, hardware/software, limites, tempos, métricas, eventos/soluções, status, logs/hashes |
| Tentativa | attempt_id/anterior, motivo, exit code/exceção, observação até falha, versão e decisão de inclusão |

Hash atual é SHA-256 do JSON canônico sem o próprio campo, UTF-8, chaves ordenadas e separadores compactos. Preservar distinção entre esse hash e hash dos bytes do arquivo, acrescentado ao manifesto. HEAD não identifica arquivos não commitados: registrar diff e hashes de todos os arquivos usados, inclusive não rastreados. Revisão observada nesta preparação: `0c966785d82e373a57f593e02a7e2522e78c4665`, árvore modificada; não é revisão congelada de campanha.

Verificador independente deve conferir domínio binário, ler valores dentro de tolerância documentada de 0/1, só então convertê-los, e reconstruir cobertura/custo na matriz original por aritmética inteira. Verificar todo incumbente usado para evento e solução final. Comparar com enumeração exaustiva em exemplos minúsculos, inclusive duplicatas/múltiplos ótimos. Casos inviáveis são apenas testes de engenharia. Não usar modelador como único verificador; solução válida não certifica independentemente toda a prova do solver.

Timeout normal é definitivo, sem reinício. Falha externa transitória comprovada admite **uma** repetição com mesma instância/configuração/seed; preservar a primeira e usar primeira tentativa íntegra elegível, nunca a mais rápida. Bug determinístico, solução inválida ou bound incoerente suspende lote. Se correção mudar resultados, invalidar de modo documentado todas as execuções afetadas e replanejar o lote correspondente; não misturar versões. Não substituir instâncias difíceis ou com limite de memória por novas seeds.

Exclusões só por integridade, célula errada ou falha técnica justificada, mantendo registros e contagens. Rejeições de geração ficam no manifesto e taxa de aceitação, não contam como solve. Dados/logs imutáveis; tabelas derivadas por script. Como pastas são ignoradas pelo Git, preparar cópia verificável e recuperação fora delas antes da campanha. Nenhuma cópia externa foi feita nesta tarefa.

## 9. Orçamento e viabilidade

### 9.1 Máquina: resolução sequencial e custos adicionais

| Parcela | Cálculo | Teto nominal de resolução |
| --- | --- | ---: |
| Piloto inicial | 24×120 s | 48 min |
| Uma recalibração | 12×120 s | 24 min |
| Principal recomendada | 80×600 s | 13h20 |
| Total recomendado com recalibração | 116 execuções | 14h32 |
| Principal reduzida | 40×600 s | 6h40 |
| Total reduzido com recalibração | 76 execuções | 7h52 |
| Diagnóstico opcional | 12×120 s | +24 min |
| Ampliação de réplicas | 40×600 s | +6h40 |
| Recomendado com ambos opcionais | 168 execuções | 21h36 |

Limites acima são de resolução. Para o recomendado, 116×30 s de margem do watchdog somam 58 min; reservar 1 h para geração/descritores/gulosa/modelagem/validação/escrita e 30 min de análise automática. Total operacional proposto: **17 h** (14h32+0h58+1h+0h30), mais 10 min para engenharia em casos minúsculos. Provisões precisam ser medidas; não são teto rígido de todos os custos.

| Componente externo ou sobrecarga | Provisão e contabilização |
| --- | --- |
| Geração + descritores, incluindo rejeições | 20 min dentro da provisão externa de 1 h |
| Referência gulosa + certificado | 10 min dentro da mesma hora |
| Leitura + criação do modelo | 15 min dentro da mesma hora |
| Verificação posterior + escrita + arquivo | 15 min dentro da mesma hora |
| Instrumentação durante optimize | Já consome o limite de resolução; medir duração acumulada dos callbacks, sem somá-la novamente ao tempo total |
| Análise automática | 30 min adicionais, incluindo bootstrap; trabalho humano está na seção 9.2 |

Essa divisão é uma reserva de planejamento, não estimativa validada por execução. A soma externa de 60 min equivale a cerca de 31 s por instância para 116 tentativas; se a taxa de rejeição ou os descritores a tornarem inviável, recalcular antes da principal. Contar no tempo de máquina todas as tentativas de geração, inclusive as que nunca chegam ao solver. O teto de 100 tentativas por ID protege o procedimento de geração, mas não garante caber nessa reserva.

Reservar no máximo 8 repetições transitórias no lote: 8×630 s=1h24, mais 6 min externos; reserva 1h30. Envelope arredondado: **19 h de máquina**, incluindo engenharia e reserva. Ao exceder, parar e reestimar. Alternativa reduzida: 7h52+38 min de watchdog+1h30 externos+10 min engenharia+1h30 reserva = 11h40; reservar **12 h**. Opcionais exigem novo envelope, cerca de +8 h com margem, sem consumir silenciosamente a reserva.

No maior candidato (400,1600), A contém 640.000 entradas: aproximadamente 1,3 MB para matriz em JSON compacto; listas Python ocupam mais RAM. Até 116 dessas matrizes representam cerca de 150 MB, antes de descritores/formatação. Reservar **2 GB de disco** para dados/logs/soluções; projetar bytes medidos no piloto com fator 2. Isso não garante espaço para logs ilimitados: usar logs padrão e incumbentes, sem tracing por nó.

Geração deve ser medida, não presumida desprezível. Jaccard ingênuo custa da ordem de `n²*m`; n=1600 tem cerca de 1,28 milhão de pares. Preferir bitsets e cálculo exato, distinguindo matriz expandida e suportes únicos. Se não couber, amostra uniforme sem reposição de até 10.000 pares, seed própria e tamanho/erro amostral registrados; criar campos distintos para estimativas. Congelar escolha antes da principal. No piloto, limitar cada tentativa de geração+descritores a 30 s externos e diagnosticar estouros. O orçamento de 1 h total externo só será aceito após medições; se excedido, reduzir desenho ou ampliar provisão explicitamente.

### 9.2 Trabalho humano: 4 h semanais

O plano de 28/10 previa 88 h até 30/03 (76+12). Em 04/11 restam aproximadamente **21 blocos semanais = 84 h** até 30/03: propor 72 h de trabalho e 12 h de reserva, sem presumir realização das 4 h anteriores. Confirmar data institucional, férias e formato; isso não impede esta proposta. Não somar esse orçamento ao anterior.

| Frente | Horas humanas | Sessões de até 2 h |
| --- | ---: | ---: |
| Bibliografia focalizada, protocolo e orientação | 12 | 6 |
| Ambiente, gerador, modelo, eventos, verificação e executor | 18 | 9 |
| Preparação/supervisão/auditoria do piloto | 8 | 4 |
| Congelamento, supervisão e auditoria principal | 6 | 3 |
| Análise/figuras reproduzíveis | 8 | 4 |
| Texto/revisão | 16 | 8 |
| Reprodução/empacotamento | 4 | 2 |
| Reserva | 12 | 6 |
| Total | 84 | 42 |

São estimativas. Pipeline ainda inexistente pode demandar mais de 18 h; reestimar após três sessões de implementação. Retirar opcionais e usar principal reduzida/descritiva se necessário, preservando validação e redação. Processamento pode ocorrer sem acompanhamento contínuo entre sessões, mas supervisão/auditoria contam como trabalho humano. Não assumir nuvem paga ou compra de hardware.

## 10. Próximas tarefas em sessões de até 2 h

Escolher até duas tarefas em andamento. Cada sessão inclui registro breve de horas/pendências; uma tarefa não terminada retorna à fila, sem marcar aprovação por ter esgotado o tempo.

| Sessão | IDs | Saída |
| --- | --- | --- |
| 1 | T01.04–T01.07 | Notas com páginas/versões de Vasko e Bowly; iniciar fichamentos |
| 2 | T01.08–T01.09 | Notas de benchmarking/gulosa e leituras ainda pendentes |
| 3 | T02.03–T02.06 | Revisão de construção, exemplo manual e alcance; decidir desenho ou alternativa |
| 4 | T03.02–T03.05 | Prova de instalação, versões reais, parâmetros e evento em caso pequeno |
| 5 | T03.06–T03.08 | Revisão de contrastes, orçamento e decisões da orientação |
| 6 | T01.11/T03 | Matriz focalizada e incorporação da revisão metodológica |
| 7 | T04.04 | Suportes distintos, expansão e tentativas registrados |
| 8 | T04.05–T04.06 | Validação de células, limites, seeds e certificado |
| 9 | T04.07/T05.01 | Custo de descritores e modelo binário |
| 10 | T05.02–T05.03 | Verificador e comparação com enumeração |
| 11 | T05.04 | Incumbentes, alvo, tempos e bounds |
| 12 | T05.05 | Status, captura em presolve e timeout |
| 13 | T05.06 | Persistência e retomada sem sobrescrita |
| 14 | T05.07 | Execução de ponta a ponta auditada |
| 15 | T03.09/T04–T05 | Integração/documentação e ajustes pendentes |
| 16–19 | T06 | Uma sessão cada: preparar piloto; auditar lote; recalibrar se preciso; relatório/revisão |
| 20–22 | T07 | Uma sessão cada: congelar; supervisionar; auditar/arquivar |
| 23–26 | T08 | Uma sessão cada: tabela; curvas/estados; contrastes; sensibilidade/interpretação |
| 27–34 | T09 | Redação e revisão em oito blocos de até 2 h |
| 35–36 | T09.06–T09.07 | Reprodução de amostra e pacote final |

Outras seis sessões são reserva do calendário, não ampliações automáticas. Esta versão avança documentação de T02/T03; implementação, fichamentos integrais e aprovação seguem pendentes.

## 11. Checklists objetivos

### Liberar piloto

- [ ] Recorte, H1r/H2r e perda de diversidade revisados; registrar orientação conforme T03.08, sem inventar aprovação.
- [ ] Versões instaladas, parâmetros exportados e compatibilidade comprovada.
- [ ] Novo gerador versionado passa exemplos manuais, extremos, rejeições e células exatas.
- [ ] Alvo guloso validado/reproduzível e não injetado no solver.
- [ ] Soluções verificadas fora do solver e objetivos comparados com enumeração.
- [ ] Eventos em presolve/busca capturados; T_G<=T_P verificado em provas.
- [ ] Timeout, memória, erro e interrupção distinguíveis; ausência não vira zero.
- [ ] Seeds, ordem, logs, manifesto, watchdog, cópia e recursos definidos.
- [ ] Configuração e regras de adaptação datadas antes de executar.
- [ ] Matriz de auditoria por célula e diagnósticos da exigência de G definidos; linguagem “atingir ou superar a referência gulosa” adotada.
- [ ] Resolução temporal e método de registro da sobrecarga dos callbacks definidos; não confundir atraso de instrumentação com separação entre eventos.

### Liberar principal

- [ ] Relatório do piloto contabiliza todas as tentativas, propriedades, presolve, eventos, censura e custos reais.
- [ ] Tamanho/níveis viáveis congelados ou alternativa/descritivo assumidos explicitamente.
- [ ] Motivos de escolhas documentados sem seleção por significância/direção favorável.
- [ ] Hipóteses, alvo, horizonte, amostra, análise, multiplicidade, exclusões e repetições congelados.
- [ ] Novos seeds/IDs, código/ambiente/parâmetros com hashes; piloto separado.
- [ ] Orçamentos recalculados; cópia e recuperação testadas.
- [ ] Revisão M4 registrada; se pendente, campanha não liberada pelo fluxo do projeto.
- [ ] Cada célula classificada por observabilidade; empates, eventos no presolve e censura total explicados. Se necessário, caráter somente descritivo registrado antes da principal.
- [ ] H2r bilateral, decomposição Delta_P/Delta_G e regras de fragilidade mantidas; nenhuma conclusão causal isolada de simetria prevista.

## 12. Decisões para a orientação

| Decisão | Recomendação fundamentada |
| --- | --- |
| Alcance | Aceitar intervenção “duplicação com perda de diversidade”; efeito puro de simetria não é identificável neste recorte |
| Família | Custos unitários/peso constante para controle exato dos fatores; reconhecer menor generalização |
| Solver | SCIP padrão para pergunta aplicada; presolve desligado somente como diagnóstico opcional |
| Qualidade | Atingir ou superar referência gulosa, com diagnósticos por célula; não dizer “próxima do ótimo” sem certificado |
| Amostra/análise | Estudo exploratório mesmo com 20 por célula; H2r bilateral, tempos restritos e incerteza auxiliar. Reduzir a 10 com prioridade descritiva se capacidade cair |
| Calendário | Confirmar prazo/formato/semanas indisponíveis; priorizar conclusão em março antes de ampliar fatores |

São propostas para revisão, não concordância ou disponibilidade já combinadas com a orientação.

## 13. Evidência verificável e lacunas

**B** indica bibliografia consultada; **S**, documentação oficial consultada em 04/11/2026. Deduções e recomendações próprias estão indicadas no texto. Não atribuir gerador, hipóteses ou números desta proposta aos autores.

| ID | Fonte/localização | Uso e limite |
| --- | --- | --- |
| B1 | Vasko et al. (2025), [PDF local](<../bibliografia/fontes/pdfs/filing the gaps.pdf>), p. impressa 24 / página 8 do PDF, seção 4; [DOI](https://doi.org/10.12928/ijio.v6i1.10836) | Calibração por tamanho/densidade. Conclusão discute lacuna de tamanhos OR-Library e ajuste de solver; não sustenta a frase histórica sobre isolamento fatorial de simetria |
| B2 | Bowly et al. (2020), [PDF local](<../bibliografia/fontes/pdfs/Bowly2020_Article_GenerationTechniquesForLinearP (1).pdf>), pp. 389–390 e 413 / páginas 1–2 e 25; [DOI](https://doi.org/10.1007/s12532-019-00170-6) | Geração controlada de LP e limites de extensão. Não prova este gerador SCP; entrada recebida de 2017 não é automaticamente a versão consultada |
| B3 | Bartz-Beielstein et al., [PDF arXiv v2](../bibliografia/fontes/pdfs/2007.03488v2.pdf), pp. 4–5, introdução | Alinhamento entre pergunta, instâncias e medidas; limites de generalização. Não fornece amostra/limiares desta proposta |
| B4 | Chvátal (1979), [PDF local](../bibliografia/fontes/pdfs/greedy-scp.pdf), pp. 233–235; algoritmo p. 233 e teorema p. 234; [DOI](https://doi.org/10.1287/moor.4.3.233) | Fundamenta gulosa; limite de aproximação não equivale a ótimo ou pequeno gap nesta família |
| B5 | Efron (1979), *Bootstrap Methods: Another Look at the Jackknife*, The Annals of Statistics 7(1), 1–26; [artigo em cópia acadêmica](https://sites.stat.washington.edu/courses/stat527/s13/readings/ann_stat1979.pdf), seção 2, pp. impressas 2–4 / páginas 3–5 do PDF | Fundamenta reamostragem com reposição e extensão a amostras independentes. Consulta focalizada nesta revisão; não valida cobertura dos intervalos, limiares de 5/15 casos ou amostra de 20 nesta IC |
| S1 | [Licença SCIP](https://www.scipopt.org/doc/html/LICENSE.php), cabeçalho Apache 2.0 | Licença declarada; preservar também licenças das dependências instaladas |
| S2 | [Instalação PySCIPOpt](https://pyscipopt.readthedocs.io/en/latest/install.html), PyPI/Conda | Wheels e SCIP incluído; instalação local ainda não testada |
| S3 | [Eventos PySCIPOpt 6.2.1](https://pyscipopt.readthedocs.io/en/v6.2.1/tutorials/eventhandler.html), SCIP Events e Adding Event Handlers | BESTSOLFOUND/callbacks; captura e custo precisam de teste |
| S4 | [Model API 6.2.1](https://pyscipopt.readthedocs.io/en/v6.2.1/api/model.html), métodos da seção 6 e setPresolve | Métricas/estatísticas e parâmetros, respeitando estágio do modelo |
| S5 | [Parâmetros SCIP](https://www.scipopt.org/doc/html/PARAMETERS.php), limits/timing/numerics/randomization/parallel/lp/misc | Página identificada como 10.1.0; reconciliar com binário. Configuração de recurso não certifica comportamento do processo |

Consulta focalizada: trechos de Vasko, Bowly, Bartz-Beielstein e as três páginas de Chvátal foram extraídos para esta proposta. Não houve leitura integral dos demais livros/artigos nem conclusão de fichamentos. [Catálogo](../bibliografia/catalogo.md) e [BibTeX recebido](../bibliografia/referencias.bib) foram preservados. Pendências: autoria/versão de Bartz-Beielstein, demais divergências do catálogo, F1/F2/F3 e Perez ausentes, identificação visual de Wolsey. Não inventar citações nem afirmar novidade geral.

A identidade do tempo médio restrito, conservação de densidade e garantias de cobertura/duplicação são deduções explicitadas. Bootstrap, limiares, amostra e orçamento são escolhas metodológicas propostas, sujeitas à revisão; não resultados atribuídos à literatura.

## 14. Histórico

- 21/10/2026: v0.1 registrou formulação, gerador mínimo, descritores e pendências; preservada integralmente no histórico.
- 28/10/2026: plano v2 propôs recorte com dois fatores e 4 h semanais, sem aprovação metodológica.
- 04/11/2026: v0.2 especifica construção, confundimentos, piloto, backend, alvo, hipóteses, análise, rastreabilidade e orçamento. Sem campanha, pipeline implementado ou aprovação declarada. Substitui exemplos candidatos anteriores, sem alterar retrospectivamente estados registrados em 28/10.
- 04/11/2026: v0.3 incorpora avaliação crítica: estudo exploratório de famílias, H2r bilateral e decomposta, diagnóstico de exigência da referência, auditoria de observabilidade por célula e tabela de alterações. Preserva v0.2; não muda configurações executadas, pois ainda não houve execução. Documentação e contas conferidas, sem validação experimental ou aprovação da orientação.
