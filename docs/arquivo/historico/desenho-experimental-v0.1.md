# Desenho experimental — rascunho v0.1

21/10/2026. Documento derivado do acompanhamento, ainda sem revisão pela orientação. Não libera o estudo principal. A validação bibliográfica e as decisões de T03 permanecem pendentes.

## Pergunta, hipóteses e formulação

Como tamanho, densidade, sobreposição, simetria e custos influenciam métodos exatos para SCP? H1: interações entre propriedades explicam a dificuldade mais que uma propriedade isolada. H2: simetria e quase duplicação afetam mais a prova de otimalidade que a obtenção de boas soluções. Antes da confirmação, transformar essas formulações em contrastes e modelos estatísticos explícitos.

Implementação provisória: minimizar `sum(c[j] * x[j])`, sujeito a `sum(A[i,j] * x[j]) >= 1` para toda linha; `x` binário, `A` binária, custos inteiros positivos. Não há hipótese de ótimo conhecido. Custos unitários são representáveis; a escolha de famílias de custos segue aberta.

## Gerador mínimo implementado

Configuração: linhas `m`, colunas `n`, densidade nominal `d`, seed e intervalo inclusivo `[cost_min, cost_max]`. Aceitar apenas `m,n >= 1`, `1/n <= d <= 1` e custos positivos.

Número de incidências: `k = floor(d*m*n + 0.5)`, limitado a `[m, m*n]`. Em cada linha, sortear uniformemente uma coluna e marcar sua incidência. Sortear sem reposição as `k-m` incidências restantes entre posições vazias. A união das colunas inicialmente sorteadas é uma cobertura factível plantada. Sortear custos independentemente no intervalo configurado.

Essa distribuição privilegia construções obtidas pelo procedimento de cobertura; não é uniforme entre todas as matrizes factíveis de k incidências. A densidade mínima `1/n` decorre da necessidade de cobrir todas as linhas. Colunas vazias são permitidas e medidas. A qualidade da cobertura plantada não é um alvo desta versão.

A seed reproduz os dados no mesmo ambiente e versão do gerador. Registrar a versão do Python por campanha: não presumir identidade entre futuras implementações de amostragem. A densidade realizada difere da nominal em no máximo `0.5/(m*n)`, salvo arredondamento numérico.

## Descritores

Seja `S[j]` o conjunto das linhas cobertas pela coluna j.

| Campo | Definição |
| --- | --- |
| `m`, `n`, `nonzeros`, `density` | Dimensões, soma de A e soma de A dividida por m*n |
| `row_degrees`, `column_degrees` | Somas de cada linha e coluna |
| `empty_columns` | Quantidade de colunas de grau zero |
| `mean_pairwise_jaccard` | Média de `abs(S[a] interseção S[b]) / abs(S[a] união S[b])` para a<b com união não vazia; abs significa cardinalidade |
| `jaccard_pairs` | Número de pares considerados; média nula em JSON se não houver pares |
| `duplicate_column_excess` | n menos o número de padrões distintos de coluna, incluindo vazios |
| `equal_cost_duplicate_excess` | n menos o número de pares distintos (padrão de coluna, custo) |
| `cost_min`, `cost_max`, `cost_mean` | Extremos e média dos custos realizados |

Duplicatas com mesmo custo permitem permutar variáveis equivalentes; isso não mede todo o grupo de simetrias. Duplicatas estruturais de custos diferentes são registradas separadamente. Quase duplicação exige limiar e convenção próprios, ainda não definidos nem implementados. Jaccard exato compara todos os pares; este protótipo destina-se a instâncias pequenas. Escalar exige rever custo ou documentar amostragem.

## Registro e integridade

Um JSON contém `schema_version`, `generator_version`, `config`, `matrix`, `costs`, `planted_cover`, `descriptors` e `sha256`. O hash cobre o objeto inteiro exceto `sha256`, serializado em UTF-8, com chaves ordenadas, separadores compactos e sem escapes ASCII desnecessários. Não é o hash dos bytes formatados do arquivo. A validação confere hash, dimensões/domínios, custos, cobertura e descritores; não infere ótimo ou bound.

Antes do piloto, acrescentar manifesto de campanha com ID de célula, origem, ambiente/dependências, revisão do código, caminhos e hashes de arquivos. Toda mudança do gerador exige incremento de versão. Registros do solver ficam separados das instâncias.

## Requisitos antes do piloto

- Fatores: níveis de m/n, densidade, sobreposição, duplicação, quase duplicação e custos; restrições e tolerâncias; não presumir ortogonalidade.
- Backend: método exato, versão, presolve, threads, memória, timeout e instrumentação; papel de MiniZinc e eventual comparação entre métodos.
- Amostragem: instância como unidade experimental; seeds e réplicas por célula. Repetições de solver exigem justificativa separada.
- Execuções: status, tempos de construção/resolução, eventos de incumbentes, bound, gap e solução validada. Métrica indisponível deve ser nula com motivo.
- H2: definir alvo de boa solução utilizável sem ótimo conhecido e registrar seu alcance. Tempo até prova só é observado quando a prova ocorre; timeout é censura.
- Estados: ótimo provado, timeout com/sem solução, inviabilidade provada, memória, erro, interrupção. Inviabilidade de instância construída factível exige investigação.
- Análise: efeitos/interações, incerteza, censura, confundimento, multiplicidade e exclusões definidos antes de E6.
- OR-Library: procedência e parser verificados; campanha separada da malha sintética.
- Reprodutibilidade: ambiente, manifestos, logs brutos, tentativas imutáveis, arquivo de dados e análise executável.

Não há níveis fatoriais, réplicas, limites ou orçamento aprovados. `demo.json` verifica funcionamento. Ver critérios de liberação no [plano](../plano-execucao.md).
