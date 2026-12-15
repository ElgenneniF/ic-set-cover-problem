# Reprodução da base técnica v0.3

04/11/2026. Escopo: **engenharia minúscula, sem piloto estatístico**. O executor recusa m>12 ou n>20. A demonstração histórica continua disponível. Para evidências, ver [relatório](verificacao-engenharia-v03.md) e [esquemas](esquema-registros.md).

## Ambiente realmente instalado

Ambiente novo `.venv`, Windows 11 build 26200, AMD64; Python **3.13.2**, pip **24.3.1**, PySCIPOpt **6.2.1**, NumPy **2.5.4**. O wheel informou **SCIP 10.0.2**, **SoPlex 8.0.2**, precisão 8 bytes, modo optimized, GitHash NoGitInfo. Outras bibliotecas e versões constam do cabeçalho de solver.log. CPU disponível: Intel64 Family 6 Model 154 Stepping 4, 12 processadores lógicos. Modelo comercial, núcleos físicos e RAM ainda não verificados: consulta CIM não estava disponível. Não presumir folga para o limite externo proposto de 3 GiB.

Python 3.12 era candidato, não requisito congelado; adotou-se o 3.13.2 disponível e verificou-se o wheel correspondente, sem troca de backend. `requirements-lock.txt` registra as versões instaladas. Uma segunda instalação/restauração em outra máquina ainda não foi verificada.

## Comandos PowerShell na raiz do repositório

```powershell
# Na primeira instalação; usar Python 3.13.2 de 64 bits para reproduzir esta combinação.
New-Item -ItemType Directory -Force tmp | Out-Null
$env:TEMP = Join-Path (Get-Location) 'tmp'
$env:TMP = $env:TEMP
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m pip check

$env:PYTHONPATH = 'src'
$env:OMP_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$env:NUMEXPR_NUM_THREADS = '1'

# Cada execução exige um caminho NOVO; nunca reaproveitar uma pasta de evidência.
.\.venv\Scripts\python.exe scripts/record_tests.py --output results/engineering/minha-verificacao-01
.\.venv\Scripts\python.exe -m setcover.runner --config experiments/configs/engineering-v03.json --output results/engineering/meu-exemplo-01
.\.venv\Scripts\python.exe scripts/check_clock.py --output results/engineering/meu-relogio-01
```

A primeira criação local falhou porque a pasta temporária padrão não permitia escrita. Configurar TEMP/TMP na pasta `tmp` resolveu; `ensurepip --upgrade` completou o ambiente já criado. O primeiro download falhou por resolução de rede; a instalação com acesso à rede foi bem-sucedida. Esses problemas não indicaram incompatibilidade do backend.

O teste de relógio contém deliberadamente 13 pausas de 0,1 s em um callback de modelo com uma variável. Serve apenas para observar o relógio, **nunca** para medir desempenho do SCP. Os testes de falhas injetadas também não representam execuções científicas.

## Parâmetros e observabilidade

`solver.PARAMETERS` aplica o protocolo com limite de **5 s para engenharia**, memória interna 2048 MB, uma thread em SCIP/LP, gap zero, feastol 1e-6, dualfeastol 1e-7 e seeds zero. Presolve, simetria, cortes e heurísticas permanecem padrões, salvo testes explicitamente injetados. Todos os parâmetros são exportados por execução com `onlychanged=False`; não inferir o binário pela documentação corrente (que mostrava SCIP 10.1.0).

A configuração de bibliotecas auxiliares é registrada, mas ainda não houve auditoria do número real de threads do processo. O limite de memória SCIP não limita RSS. Watchdog, pico RSS, proteção externa, limite externo da geração e backup fora do repositório permanecem requisitos antes de lotes.

O relógio interno retornou 0/1/2 s na sonda, enquanto o externo mediu cerca de 1,308 s no total. Assim, os tempos internos brutos são preservados, mas sua adequação como escala primária não foi aprovada. Menor ajuste proposto: usar o monotônico externo já registrado para endpoints, conservar o interno para diagnóstico e documentar a precisão/sobrecarga. A recomendação não altera automaticamente o protocolo. Sem reconstrução de timestamps perdidos.

## Fontes oficiais consultadas antes da implementação

- [Instalação PySCIPOpt](https://pyscipopt.readthedocs.io/en/stable/install.html): wheels e ambiente virtual.
- [Eventos PySCIPOpt](https://pyscipopt.readthedocs.io/en/stable/tutorials/eventhandler.html): inscrição BESTSOLFOUND desde eventinit.
- [API Model](https://pyscipopt.readthedocs.io/en/stable/api/model.html): acesso à solução original, métricas, estágios, exportação e fechamento de log.
- [Parâmetros SCIP](https://www.scipopt.org/doc/html/PARAMETERS.php): nomes/unidades; valores reconciliados com o binário instalado por exportação integral.

## Integridade e recuperação

O exemplo guarda snapshot de fontes, configuração, instância, referência, parâmetros, log, certificados, ambiente e manifesto de bytes. Conferir hashes de completion.json antes de usar os arquivos. Os registros de engenharia nesta entrega ficam em `results/engineering/`, separado das pastas ignoradas de piloto/principal. Não há commit automático nem cópia externa: presença no diretório não equivale a backup. Para a campanha, definir destino externo e testar restauração antes da liberação. Para retomada manual, usar novo diretório e `--previous-attempt <UUID> --retry-reason <motivo>`; o registro anterior permanece intacto.
