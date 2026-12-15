# Plano de execução da pesquisa

**Documento histórico:** substituído pelo [plano v2](../plano-execucao.md) em 28/10/2026 após Felipe informar disponibilidade de 4h semanais. Datas, prioridades e escopo abaixo registram a proposta anterior.

Versão 1.0 | 21/10/2026 | Responsável pela execução: Felipe; revisão científica: orientação

## Objetivo e ponto de partida

Investigar como propriedades estruturais e suas interações afetam a resolução exata do Set Cover Problem (SCP), preservando H1 e H2 do acompanhamento. Prazo de referência: março de 2027. As datas abaixo são metas propostas, não compromissos aprovados pela orientação.

Inventário em 21/10: README, acompanhamento em Markdown, fotografia desse acompanhamento em PDF e script de exportação. Não há artigos, planilha, fichamentos individuais, código experimental ou resultados no repositório. A pasta de fontes contém somente um marcador. O acompanhamento é a fonte de contexto disponível; suas referências não equivalem a artigos conferidos nesta etapa.

## Estrutura de destino

```text
docs/
  pesquisa/                  acompanhamento, plano, protocolo e decisões
  bibliografia/
    fontes/                  materiais originais e instruções de procedência
    fichamentos/             sínteses com evidências localizáveis
src/setcover/                código reutilizável do gerador e descritores
tests/                       verificações matemáticas e de reprodutibilidade
experiments/configs/         configurações versionadas de cada campanha
data/
  raw/                       instâncias externas originais e manifestos
  generated/                 instâncias sintéticas e metadados gerados
  processed/                 tabelas derivadas, sem alterar dados originais
results/
  pilot/                     saídas exploratórias do piloto
  main/                      saídas do estudo principal
reports/pdf/                 documentos para leitura e versões históricas
scripts/                     comandos de apoio e exportação
```

Documentação em português e nomes técnicos usuais para código/dados. Configurações, código, manifestos e decisões entram no Git; dados volumosos e saídas regeneráveis ficam ignorados. Cada campanha deverá preservar fora do Git os arquivos completos e registrar sua localização e hashes no manifesto versionado. Não considerar um lote arquivado enquanto essa localização não estiver registrada e verificada.

## Sequência detalhada e critérios de saída

### E0 — Organizar e preparar a execução (21–23/10; habilita T01–T09)

1. Salvar este plano antes de iniciar as mudanças.
2. Separar pesquisa, bibliografia, implementação, experimentos, dados, resultados e relatórios.
3. Preservar o acompanhamento e o PDF original; corrigir caminhos de leitura e exportação.
4. Criar instruções de entrada no projeto, registro de decisões e configuração de demonstração.
5. Conferir integridade dos arquivos movidos e referências locais.

**Saída:** navegação clara a partir do README, fontes históricas preservadas, nenhum caminho antigo em instruções ativas e plano rastreável. Sem excluir materiais de pesquisa.

### E1 — Recuperar e validar a base bibliográfica (23–30/10; T01)

1. Incorporar os dois PDFs e a planilha F1–F3 com procedência, data e hash; localizar os artigos originais correspondentes.
2. Priorizar Vasko e Markarian; depois Bowly e Martínez; em seguida Akgün, Contardo e Hertz e as referências metodológicas indicadas no acompanhamento.
3. Para cada artigo, registrar referência/versionamento, pergunta, método, propriedades controladas versus medidas, instâncias, solver, métricas, limitações e páginas de evidência.
4. Corrigir a atribuição a Vasko e reconciliar as versões de Bowly, a síntese de Markarian e demais divergências já apontadas.
5. Reclassificar a matriz estrutural distinguindo controle de propriedade, medição e mera menção; só então redigir a lacuna.

**Saída:** fichamentos verificáveis e matriz reconciliada. **Dependência externa:** materiais originais ausentes; nenhum fichamento será marcado como validado com base apenas no acompanhamento.

### E2 — Fechar o desenho experimental (até 31/10; T02–T03)

1. Escrever um protocolo preliminar com formulação, H1/H2, definições operacionais e esquema dos registros.
2. Separar factibilidade plantada de certificado de otimalidade; tratar eventual família com gap zero separadamente.
3. Definir densidade, graus, Jaccard, duplicação exata, quase duplicação e estrutura de custos; registrar suas dependências.
4. Após E1, revisar com a orientação variante ponderada, backend exato, papel do MiniZinc, presolve e definições dos fatores.
5. Definir níveis candidatos, réplicas de instâncias, repetições de solver, seeds, limites de tempo/memória, threads e regras de rejeição.
6. Especificar análise de censura, interações e multiplicidade antes do estudo principal. Planejar tamanho amostral usando o piloto e orçamento, sem assumir poder estatístico a priori.

**Saída:** protocolo v1 revisado, decisões com justificativa, configurações candidatas e requisitos mensuráveis. O rascunho inicial não libera a campanha principal.

### E3 — Implementar gerador e descritores (primeira quinzena de novembro; T04)

1. Iniciar um gerador binário mínimo com cobertura garantida, custos positivos e seed explícita.
2. Salvar instância, configuração nominal, propriedades realizadas, cobertura plantada, versão do gerador e hash.
3. Verificar forma, domínio, factibilidade, determinismo, serialização e consistência das medidas.
4. Acrescentar controle de sobreposição, duplicação e quase duplicação em mudanças separadas, medindo seus efeitos sobre densidade e graus.
5. Validar limites de viabilidade e tolerâncias. Combinações não atingidas devem gerar registros de rejeição; não substituir silenciosamente uma célula.
6. Comparar medidas solicitadas e realizadas; estabelecer se o gerador permite identificar os efeitos propostos.

**Saída:** gerador versionado, testes passando e relatório de controle dos fatores. O protótipo inicial atende somente ao passo 1 e parte dos passos 2–3; não é o gerador fatorial completo.

### E4 — Implementar resolução e registros (primeira quinzena de novembro; T05)

1. Escolher o backend após E2 e registrar versão, licença/disponibilidade, recursos e métricas suportadas.
2. Implementar modelo de SCP e verificar cada solução independentemente do solver.
3. Comparar objetivos em instâncias minúsculas com enumeração exaustiva; incluir inviabilidade e interrupções.
4. Registrar incumbente, bound, gap, tempo até solução, eventos de melhora e prova, além de tempo de construção e resolução.
5. Padronizar estados de execução e conservar logs brutos. Registrar ausência de métricas como indisponível.
6. Implementar retomada por ID de execução sem sobrescrever tentativas anteriores e registrar ambiente e revisão do código.
7. Importar OR-Library preservando arquivos originais, procedência, hashes e resultados de validação do parser; mantê-la fora do desenho sintético.

**Saída:** executor reproduzível, solução validada, registros completos e importação conferida. Biblioteca de modelagem não deve aparecer como se fosse um backend.

### E5 — Piloto e calibração (segunda quinzena de novembro; T06)

1. Executar uma malha pequena definida em E2, incluindo casos fáceis, extremos e combinações recusadas.
2. Auditar medidas realizadas, correlações entre fatores, duplicatas entre instâncias, falhas e censura.
3. Verificar se os eventos registrados permitem testar H2; distinguir tempo até boa solução de tempo até prova.
4. Medir tempo e armazenamento reais. Calcular teto de orçamento: células × réplicas × configurações × repetições × limite por execução; acrescentar geração, análise e margem operacional explícita.
5. Ajustar faixas, tolerâncias, réplicas e limites com justificativa. Selecionar desenho reduzido se o orçamento não couber.
6. Registrar relatório exploratório e congelar protocolo/configuração para a campanha principal.

**Saída:** piloto auditado, orçamento viável e revisão com a orientação. Dados exploratórios identificados e separados dos confirmatórios.

### E6 — Estudo principal e validação externa (dezembro–janeiro; T07)

1. Congelar revisão do código, ambiente, desenho, seeds e regras de análise.
2. Gerar manifesto completo; executar lotes com ordem aleatorizada documentada, limites consistentes e rastreamento de falhas.
3. Monitorar integridade e recursos; toda mudança de método exige decisão e versão, sem misturar protocolos.
4. Executar OR-Library como campanha externa separada; verificar cobertura e objetivos disponíveis sem presumir equivalência de distribuições.
5. Conferir completude e armazenar pacote bruto com hashes e instruções de restauração.

**Saída:** todos os casos planejados com estado e evidência, incluindo falhas, interrupções e rejeições.

### E7 — Análise e redação (fevereiro; T08)

1. Construir tabelas auditáveis a partir dos registros brutos e conferir unidades e status.
2. Avaliar H1 por efeitos e interações definidos no protocolo, incluindo incerteza e dependência entre medidas realizadas.
3. Avaliar H2 por obtenção de soluções e prova, tratando timeouts como censura; ausência de eventos suficientes limita a conclusão.
4. Produzir curvas acumuladas de resolução e, se houver comparação entre backends, perfis com regras explícitas de falhas.
5. Separar achados sintéticos, validação externa e análise exploratória; relatar limitações, inclusive presolve.
6. Redigir método, resultados e discussão sem converter ausência de evidência em confirmação das hipóteses.

**Saída:** análise reproduzível, figuras/tabelas rastreáveis e primeira versão do relatório/artigo.

### E8 — Revisão e entrega (março; T09)

1. Revisar texto e afirmações com a orientação.
2. Reproduzir uma amostra do pipeline em ambiente limpo; conferir manifests, hashes e instruções.
3. Arquivar dados e resultados, preparar versão final do texto e pacote reprodutível.

**Saída:** entrega revisada e roteiro que permita reproduzir os resultados relatados.

## Primeiro ciclo autorizado nesta execução

Executar E0, redigir E2 como **rascunho** e iniciar E3 com gerador mínimo e verificações. Isso permite começar sem inventar conclusões bibliográficas nem antecipar o fechamento científico do protocolo. Não executar lotes principais antes dos critérios de E1–E5.

## Gestão de progresso e riscos

- Atualizar o acompanhamento após cada entrega, mantendo T01–T09; usar este plano para detalhes, sem duplicar o status em vários lugares.
- Registrar decisões em `decisoes.md` com data, natureza provisória/fechada, justificativa e critério de revisão.
- Fontes ausentes bloqueiam validação bibliográfica, mas não organização, formalização e testes do protótipo.
- Dependência entre fatores e redução por presolve ameaçam a interpretação; precisam de medidas e piloto, não apenas mais execuções.
- Cronograma sem tempo de máquina conhecido é provisório; recalcular após E5 e priorizar um estudo menor e completo.
- Conclusão de tarefas exige arquivo e verificação; exemplos, scaffolding e demonstrações não contam como resultado científico.
