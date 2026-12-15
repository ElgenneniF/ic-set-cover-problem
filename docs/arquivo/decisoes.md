# Registro de decisões

| ID | Data | Decisão | Natureza e justificativa | Critério de revisão |
| --- | --- | --- | --- | --- |
| D01 | 21/10/2026 | Separar pesquisa, bibliografia, código, experimentos, dados, resultados e relatórios | Organização implementada; PDF v1.0 preservado | Ajustar conforme a rotina |
| D02 | 21/10/2026 | Iniciar com SCP ponderado, binário, estático, de custos inteiros positivos | Escolha provisória de implementação; inclui custos unitários como caso especial | Orientação e bibliografia em T03 |
| D03 | 21/10/2026 | Garantir apenas factibilidade plantada | A regra preliminar não provava otimalidade | Família com certificado ótimo exige demonstração própria |
| D04 | 21/10/2026 | Biblioteca padrão no primeiro gerador; backend e MiniZinc pendentes | Permite testar geração sem antecipar a escolha dos métodos exatos | Fechar versões e instrumentação antes de T05 |
| D05 | 21/10/2026 | Demonstração pequena, com uma seed | Verificação de engenharia; não é piloto ou desenho confirmatório | Definir piloto após T03 |
| D06 | 21/10/2026 | Não declarar fontes e fichamentos validados | F1/F2/F3 e artigos não estão presentes | Incorporar originais e evidências em T01 |
| D07 | 28/10/2026 | Planejar com 4h semanais de Felipe | Disponibilidade informada diretamente pelo pesquisador; 22 semanas, 76h planejadas e 12h de reserva | Confirmar prazo institucional e semanas indisponíveis em T00.06 |
| D08 | 28/10/2026 | Propor estudo reduzido: um backend, uma família de custos e dois fatores candidatos | Proposta para caber na capacidade; H1r/H2r devem explicitar o alcance parcial de H1/H2; fatores ainda sujeitos a viabilidade | Revisar com a orientação em M2 e após piloto em M4 |
| D09 | 28/10/2026 | Tratar OR-Library, quase duplicação, outros backends e fatores como ampliações opcionais | Priorização proposta; sem campanha externa não alegar validação externa | Só incluir com orçamento adicional ou substituição explícita de outra entrega |
| D10 | 28/10/2026 | Usar mapa de artefatos e tarefas como registro operacional | Plano v2 substitui calendário anterior; acompanhamento conserva sínteses datadas | Atualizar após cada marco e quando estimativas mudarem |
| D11 | 28/10/2026 | Registrar 12 PDFs presentes e manter validação bibliográfica pendente | Atualiza a situação de D06: arquivos agora presentes, com identidade/versões ainda a reconciliar; F1/F2/F3 permanecem ausentes | Validar versões e fichamentos de T01; preservar originais e BibTeX recebido |
| D12 | 04/11/2026 | Detalhar protocolo candidato v0.2: SCIP/PySCIPOpt, custos unitários, densidade e duplicação com perda de diversidade, alvo guloso e tempos restritos | Proposta documental para revisão; construção, H1r/H2r, análise e orçamento em desenho-experimental.md. Não implementado nem aprovado; v0.1 preservada no histórico | Revisão T03.08 e piloto M4; compatibilidade do backend e observabilidade ainda não verificadas |
| D13 | 04/11/2026 | Revisar proposta para estudo exploratório de famílias na v0.3 | H2r bilateral compara diferenças nos tempos de referência/prova, com decomposição; não atribui efeito exclusivo à simetria. Diagnóstico do alvo, observabilidade por célula e orçamento externo detalhados; v0.2 preservada | Orientação revisa alcance, referência e critérios do piloto; nenhum experimento, instalação ou validação foi concluído |

Escolhas provisórias permitem implementar a base técnica. Não equivalem à validação científica do protocolo pela orientação.

## Adendo técnico — 04/11/2026

| ID | Decisão e natureza | Evidência / revisão |
| --- | --- | --- |
| D14 | Preservar gerador/esquema 1 e adicionar gerador 0.3.0/esquema 2 separado | Testes históricos e novos aprovados; nenhum dado antigo reinterpretado |
| D15 | Usar Python 3.13.2 disponível com PySCIPOpt 6.2.1; manter backend SCIP | Wheel instalado com SCIP 10.0.2/SoPlex 8.0.2; parâmetros exportados. Python 3.12 era candidato, não congelado |
| D16 | Restringir executor entregue a m≤12,n≤20 e limite de 5 s de engenharia | Não executa piloto; níveis científicos permanecem os propostos para revisão |
| D17 | Conservar relógios interno e externo; recomendar mudança da escala primária para monotônico externo | Sonda detectou saltos internos de 1 s. **Recomendação provisória**, decisão metodológica pendente; nenhum timestamp reconstruído |
| D18 | Manter ART-13/15 e liberação do piloto pendentes apesar dos testes de engenharia | Faltam revisão, relógio, recursos externos, manifesto e recuperação. [Checklist](verificacao-engenharia-v03.md) |
