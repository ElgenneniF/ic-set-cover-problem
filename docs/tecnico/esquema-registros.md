# Registros de engenharia v0.3

O esquema 1 e o comando `python -m setcover` permanecem inalterados. O esquema 2 usa `factorial.py` e `python -m setcover.runner`; não reinterpretar o campo histórico de densidade ou incidências como k por coluna.

## Instância

`schema_version=2`, `generator_version=0.3.0`, configuração m/n/k/rho/seed, RNG MT19937, tetos, lista de tentativas. Cada tentativa registra número de sorteios, cada rejeição de suporte duplicado (sorteio/suporte/motivo), linhas descobertas e aceite/rejeição. Tentativas usam o mesmo fluxo, sem reseeding. Uma falha matemática ou esgotamento retorna `generation_failed`, motivo e hash, sem chamar solver.

Sucesso inclui matriz binária, custos 1, suportes únicos, mapa coluna→classe, cobertura de representantes e descritores recalculados. O SHA-256 canônico segue o esquema anterior: JSON UTF-8, chaves ordenadas, separadores compactos, excluindo apenas `sha256`. Timestamps/tempos não entram na instância. O ID de conteúdo é `sha256:<hash>`; UUID identifica a tentativa de execução. Não há ainda manifesto de réplicas/células do piloto. `derive_seed` codifica `[master,phase,size,cell,replicate]` como JSON compacto UTF-8 e lê os oito primeiros bytes SHA-256 em big endian.

## Diretório exclusivo de tentativa

| Arquivo | Conteúdo |
| --- | --- |
| attempt.json | UUID, configuração, início UTC, fuso do usuário, tentativa anterior/motivo opcionais; marcador imutável `started` |
| instance.json / reference.json | Instância ou falha; gulosa com ordem de seleção, certificado e hashes |
| source.json / source/ | HEAD, estado local, diff e hashes; cópias exatas das fontes, testes, configurações, scripts, dependências e protocolo usados, inclusive não rastreados |
| environment.json | Python, SO, arquitetura/CPU disponível, pacotes, variáveis de threads, propriedades do relógio monotônico; RAM ausente com motivo |
| effective.set / model.cip | Todos os parâmetros efetivos, inclusive padrões; modelo original |
| solver.log / statistics.txt | Log SCIP, versões de SCIP/LP/bibliotecas, presolve e estatísticas finais |
| events.jsonl | BESTSOLFOUND com estágio, ambos os relógios, bound e certificado original verificado; flush por incumbente |
| result.json | Estado nativo/normalizado, eventos, endpoints, bounds, gaps, custos separados e erros |
| completion.json | Hash dos bytes de cada arquivo acima e das fontes; duração total até imediatamente antes da escrita deste marcador |

Todos os arquivos Python usam criação exclusiva; o diretório é reservado com `exist_ok=False` antes de o SCIP escrever seus arquivos. O mesmo caminho é recusado. Repetições exigem novo diretório, ID anterior e motivo; não há escolha automática da tentativa mais rápida. Não foi implementada a política de elegibilidade/repetição de campanha. Marcador inicial sem conclusão significa tentativa incompleta a investigar, nunca timeout presumido. Interrupção abrupta pode perder o último buffer: persistência não é promessa de tolerância a queda de energia.

## Tempos e ausências

`generation_s` e `descriptors_s` separam amostragem/expansão do cálculo inicial de descritores. Validações redundantes e demais I/O estão também no total, sem afirmar que a soma das parcelas o esgota. `load_s` mede releitura/validação; `reference_s`, gulosa; `build_s`, criação/configuração/exportação do modelo e instalação dos callbacks. `solve_wall_s` inclui optimize inteiro; `solve_internal_s` é leitura bruta SCIP; `process_cpu_s` é CPU durante optimize e não se soma à parede. `validation_s` mede a solução final; validação dos incumbentes e flush ficam em `callback_total_s`, já contidos em solve. Esse custo não estima toda a sobrecarga causal da instrumentação.

`result_write_s` mede escrita de result.json. `total_wall_s_before_completion_write` inclui geração, fontes, ambiente, solver, verificação, escrita de resultado e hashing; exclui só a escrita final de completion.json, declarada indisponível. As parcelas ausentes em falhas são campos não produzidos; não imputar zero ao derivar tabelas.

Endpoints/bounds usam `{value, missing_reason}`: ausência é null com motivo. T_first/T_G/T_P são **leituras internas brutas provisórias**, não tempos científicos aprovados. T_first_wall/T_G_wall/T_P_wall guardam observações monotônicas externas, com origem imediatamente antes de optimize. Ocorrência equivale a `value != null`; zero interno observado é empate na resolução do relógio, não duração física nula. A sonda local mostrou saltos de 1 s; nenhuma interpolação ou reconstrução retrospectiva foi aplicada. O estado `optimal` é técnico; não indica prontidão científica.

Verificação: valores originais só viram 0/1 se dentro de 1e-6; cobertura e custo são recalculados em inteiros. A prova dual é a do SCIP sob tolerâncias, não uma prova racional independente. Gap absoluto é U−L; relativo é (U−L)/max(1,abs(U)); gap nativo também é preservado. Bound infinito vira null. Logs não representam trajetória dual contínua.

Estados distinguem ótimo, timeout com/sem solução, memória, interrupção, erro e falha de instrumentação. Inviabilidade é `unexpected_infeasible` para a família factível. Recursos externos, watchdog e recuperação após morte do processo seguem pendentes; não usar este executor limitado para campanha.
