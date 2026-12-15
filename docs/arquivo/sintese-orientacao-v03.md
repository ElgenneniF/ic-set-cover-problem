# Síntese para orientação — protocolo v0.3

04/11/2026 · Pauta de uma página · **Proposta exploratória; revisão ainda pendente.**

**Pergunta operacional.** Nesta família sintética e configuração do SCIP, como variam os tempos até provar otimalidade e até atingir/superar uma referência gulosa ao cruzar densidade com duplicação exata acompanhada de perda de diversidade? A unidade experimental é uma instância independente. Pré-especificar contrastes não transforma o estudo em confirmação de H1/H2 originais.

**Fatores e construção.** Fixar m,n após piloto. Cada coluna tem k linhas e custo 1: densidade d=k/m e incidências n·k. Sortear q suportes distintos uniformemente por rejeição; rejeitar a tentativa inteira se não cobrir todas as linhas. Com rho=0, q=n e multiplicidade 1; com rho=0,5, q=n/2 e multiplicidade 2. Permutar colunas. Tetos: 100q sorteios por tentativa e 100 tentativas por ID, sem reparar cobertura, trocar seed ou selecionar dificuldade. Medir graus, Jaccard expandido/único, classes e rejeições.

**Limitação central.** Com n fixo, r=n−q: aumentar duplicação reduz necessariamente a diversidade. Graus, sobreposição e ótimo também podem mudar. Os contrastes comparam famílias dessa intervenção conjunta; não isolam simetria. Presolve padrão pode eliminar redundância. A alternativa de duplicar integralmente a mesma base preserva o ótimo, mas dobra n e incidências: substitui a pergunta, não acrescenta um braço.

**Respostas e contrastes.** T_G é o primeiro incumbente validado com custo ≤G; T_P é o término ótimo com solução válida. Para horizonte comum tau, usar Y_E=min(T_E,tau), com indicador de ocorrência; timeout íntegro não é conclusão. Falhas antecipadas não recebem automaticamente tau. Seja mu_E(d,rho) a média restrita e Delta_E(d)=mu_E(d,0,5)−mu_E(d,0). H1r: interação I_P=Delta_P(dH)−Delta_P(dL), bilateral. H2r: C=Delta_P−Delta_G, com Delta_E a média das diferenças nas duas densidades, bilateral. Reportar as duas parcelas: C>0 pode ocorrer mesmo com prova mais rápida. Inferência/bootstrap são auxiliares e sujeitos às salvaguardas da seção 7 do protocolo.

**Referência gulosa.** Maximizar novas linhas cobertas; desempatar pelo suporte lexicográfico e depois índice original. Guardar custo/certificado sem fornecê-los ao solver. G não é alvo uniforme de proximidade ao ótimo. Diagnosticar exigência por célula, incluindo G/ceil(m/k), eventos precoces e G/z* somente nas resolvidas, com ressalva de seleção.

**Decisões pendentes e recomendações.**

| Decisão | Recomendação para discussão |
| --- | --- |
| Alcance/família | Manter intervenção conjunta, custos unitários e peso constante; explicitar generalização limitada |
| Solver/relógio | Manter SCIP padrão. Wheel instalado: SCIP 10.0.2, PySCIPOpt 6.2.1, Python 3.13.2. Relógio interno mostrou saltos de 1 s; recomendar escala monotônica externa, após revisão explícita e verificação da sobrecarga |
| Alvo/análise | Manter G, contrastes bilaterais e tempos restritos; não procurar sinal favorável |
| Amostra/recursos | Números do protocolo são candidatos; decidir pelo piloto autorizado, observabilidade por célula e orçamento, sem alegar poder |
| Calendário | Confirmar data/formato em março de 2027 e semanas indisponíveis; duas sessões de até 2 h/semana |

**Evidência atual:** engenharia em exemplos minúsculos, sem piloto/campanha ou aprovação. Ver [relatório técnico e prontidão](verificacao-engenharia-v03.md). Próxima ação: discutir esta pauta e registrar decisões em T03.08.
