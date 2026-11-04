# Dados

- `raw/`: instâncias externas preservadas como recebidas.
- `generated/`: instâncias sintéticas com configuração e descritores.
- `processed/`: tabelas derivadas por scripts reproduzíveis.

Essas pastas são ignoradas pelo Git, exceto seus marcadores. Cada campanha deverá ter um manifesto versionado em `experiments/` com localização do arquivo completo, procedência, versão, seeds e hashes. Não usar o Git como única cópia de experimentos. O arquivamento de campanhas ainda não está implementado. A demonstração pode ser regenerada pela configuração versionada.
