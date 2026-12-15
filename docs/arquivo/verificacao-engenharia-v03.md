# Verificação de engenharia e prontidão — 04/11/2026

**Não é piloto, calibração de fatores ou resultado científico. Piloto não liberado.**

## Estado e entregas

Inspecionados README, protocolo v0.3, plano, decisões, tarefas, artefatos, acompanhamento, código, configuração e testes anteriores. Nenhum AGENTS.md foi localizado no repositório e ancestrais consultados. A árvore inicial estava limpa em `e087a9b4e5ca21dc7286c39fea934db5ea9bf21a`; não se reverteu trabalho local. A demonstração e seus nove testes foram preservados.

| Entrega | Evidência | Alcance |
| --- | --- | --- |
| Síntese para orientação | [Pauta de uma página](sintese-orientacao-v03.md) | Preparada, não enviada nem aprovada |
| Ambiente | [Reprodução](reprodutibilidade.md), requirements-lock.txt, environment.json e solver.log | Instalado e exercitado localmente; restauração externa pendente |
| Gerador | factorial.py, esquema 2 / versão 0.3.0 | Peso constante, união por rejeição, multiplicidades 1/2, custos 1, seeds, tentativas/rejeições, descritores e hashes |
| Referência/modelo/verificador | solution.py, solver.py | Gulosa determinística; modelo binário; certificados fora do solver; enumeração até 20 variáveis |
| Instrumentação mínima | runner.py, [esquema](esquema-registros.md) | Eventos nos dois estágios, tempos separados, bounds/gaps/estados, logs e diretórios exclusivos; relógio primário provisório |

## Verificações executadas

A suíte final contém **32 testes aprovados**, incluindo os nove anteriores; resultado/código de saída em [evidência final](../../results/engineering/20261104-tests-final/execution.json) e [log completo](../../results/engineering/20261104-tests-final/unittest.log). `pip check` também passou. Não inferir aceitação de campanha dessa contagem.

- Gerador: 40 configurações minúsculas cruzando k=2/3, rho=0/0,5 e dez seeds; exemplo manual dos três pares de três linhas; extremos m=1; reprodução por seed/JSON; invariantes; entradas inviáveis; corrupção semântica mesmo recalculando hash.
- Rejeições: fonte aleatória simulada só nos testes força suportes repetidos até 100q sorteios e 100 tentativas; outro caso força cobertura incompleta e rejeição integral. O algoritmo real não repara nem escolhe instâncias por desempenho.
- Gulosa/verificador: desempate lexicográfico/índice, duplicatas e múltiplos ótimos; rejeição de frações, não finitos, cobertura insuficiente e custo errado.
- Solver: seis problemas minúsculos comparados com enumeração, incluindo inviável de engenharia, duplicatas e múltiplos ótimos. Cada incumbente usado e solução final são conferidos na matriz original.
- Eventos: BESTSOLFOUND em PRESOLVING e SOLVING; ordenação dos endpoints e T_G≤T_P; ausência sem horário inventado. Nenhuma gulosa/cobertura de representantes foi injetada no solver.
- Estados: timeout real sem solução com limite zero; timeout com incumbente induzido por mudança de limite em callback; interrupção nativa via interruptSolve; limite interno de memória zero. Exceções Python de memória/interrupção/erro e falha de escrita do callback são injetadas separadamente. Não se provocaram esgotamento físico de RAM ou morte abrupta do processo.
- Persistência: recusa de sobrescrita, hashes, tentativa anterior conservada e vínculo de nova tentativa após falha simulada.

Histórico em `results/engineering/20261104-tests-development/`: primeira suíte, 28 testes e 12 erros de limpeza de logs abertos no Windows; corrigido com fechamento explícito em finally. Segunda: 28 aprovados. Terceira: 31 aprovados. A final acrescenta exemplo manual e verifica o código final. Logs anteriores não foram substituídos pelo aprovado.

## Exemplo auditável e relógio

`engineering-v03.json`: m=6, n=8, k=3, rho=0,5, seed=20261104. Quatro suportes distintos duplicados em pares; 24 incidências, densidade 1/2. G=3; SCIP prova custo 3, conferido por enumeração na suíte. Não é evidência sobre dificuldade da família.

Primeiro registro em [smoke-01](../../results/engineering/20261104-smoke-01/result.json); exemplo atualizado em [smoke-02](../../results/engineering/20261104-smoke-02/result.json). Ambos incluem certificados, parâmetros completos, modelo, log, estatísticas, snapshot de fontes e manifesto de bytes. O primeiro não contém campos posteriores; sua fonte foi preservada, sem migração silenciosa.

**Limitação concreta:** a [sonda do relógio](../../results/engineering/20261104-clock-01/clock.json), de uma variável, contém 13 observações com pausas artificiais de 0,1 s. SCIP retornou apenas 0/1/2 s, total 2 s contra cerca de 1,308 s externo. O exemplo inicial tinha eventos internos em 0 s e cerca de 0,053 s externos de solve. Empates internos não demonstram simultaneidade física.

O monotônico externo usa QueryPerformanceCounter, resolução declarada 1e-7 s; isso não mede precisão efetiva do endpoint. Guardam-se ambos os relógios e custo do callback. **Ajuste mínimo recomendado:** adotar escala monotônica externa para endpoints, conservar interna como diagnóstico e revisar explicitamente protocolo/sobrecarga. Não houve troca de backend nem interpolação de timestamps. Precisão submilissegundo e desempenho nos tamanhos candidatos não foram validados.

## Checklist de prontidão do piloto

| Requisito | Estado/evidência |
| --- | --- |
| Recorte/H1r/H2r revisados | **Pendente**, T03.08; síntese preparada |
| Instalação/versões/parâmetros | **Atendido localmente**: Python 3.13.2 / PySCIPOpt 6.2.1 / SCIP 10.0.2 / SoPlex 8.0.2 |
| Gerador/invariantes | **Atendido em engenharia**; custo/aceitação nos tamanhos do piloto não medidos |
| Gulosa determinística sem injeção | **Atendido**, testes/código/certificado |
| Verificação e enumeração | **Atendido nos casos minúsculos** |
| Eventos presolve/busca e ordenação | **Captura atendida**; escala temporal **pendente** |
| Timeout/memória/erro/interrupção | **Atendido para estados internos/controlados**; morte externa/watchdog pendentes |
| Seeds/ordem/manifesto do piloto | **Parcial**: derivação pronta; manifesto prévio e agenda não criados |
| RSS/watchdog/limite externo de geração/hardware | **Pendente**; limite SCIP não é teto RSS; consulta CIM indisponível |
| Cópia externa/restauração | **Pendente**; snapshots locais não são backup |
| Configuração/adaptação/matriz de auditoria | Propostas nas seções 5/11 do protocolo; revisão/materialização **pendentes** |
| Resolução temporal/sobrecarga | **Bloqueio técnico identificado**, ajuste mínimo proposto |

O executor recusa tamanhos acima de m=12 ou n=20. Nenhuma execução em `results/pilot/` ou `results/main/`. Não se calibraram fatores, seeds ou réplicas por tempo/sinal. Próximas sessões no [plano atualizado](plano-execucao.md); método permanece exploratório.
