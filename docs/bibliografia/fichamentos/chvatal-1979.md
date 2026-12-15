# Fichamento — Chvátal (1979): A Greedy Heuristic for the Set-Covering Problem

Estado: **validado (leitura integral)** | Responsável: Felipe / Apoio IA | Data: 15/12/2026

- **Referência completa, DOI/URL e versão:** Chvátal, V. (1979). *A Greedy Heuristic for the Set-Covering Problem*. Mathematics of Operations Research, Vol. 4, No. 3, pp. 233–235. DOI: `10.1287/moor.4.3.233`.
- **Arquivo original e SHA-256:** [greedy-scp.pdf](../fontes/pdfs/greedy-scp.pdf) · `a72636305542f1d3934778cf2cc4fe2809551c709636e62eb1ea2e9b7be25117`.
- **Pergunta e contribuição:** Qual o fator de aproximação garantido no pior caso para a heurística gulosa simples no WSCP? Demonstra por argumento dual (*price paid per element*, Eqs. 1–3, p. 234) que o custo retornado é no máximo $H(d) = \sum_{j=1}^d 1/j$ vezes o ótimo, onde $d = \max_j |P_j|$ é a maior cardinalidade de coluna (Teorema, p. 234).
- **Modelo, método e backend:** Formulação WSCP ($\min c^T x$ s.a. $Ax \ge e, x \in \{0,1\}^n$, p. 233). Algoritmo guloso iterativo: escolher coluna $k$ maximizando $|P_k|/c_k$ (pontos ainda descobertos por unidade de custo) e atualizar $P_j \leftarrow P_j \setminus P_k$ (p. 233).
- **Instâncias e procedência:** Artigo puramente teórico com construção adversarial de pior caso ($m+1$ conjuntos, razão tendendo a $H(m)$, p. 233).
- **Propriedades controladas / medidas:** Tamanho máximo dos conjuntos $d = \max_j \sum_i a_{ij}$ determina o limitante $H(d)$.
- **Métricas, protocolo e tratamento de falhas:** Razão de aproximação no pior caso (não há experimentos computacionais).
- **Resultados relevantes:** Generaliza o resultado unitário de Johnson/Lovász para custos positivos arbitrários $c_j > 0$ com limitante justo $H(d) \le H(m)$ (pp. 233–235).
- **O que o artigo NÃO faz (Lacuna para a IC):** Não avalia desempenho empírico de métodos exatos nem a distância média real entre a solução gulosa $G$ e o ótimo $z^*$ em função de densidade, sobreposição ou simetria.
- **Relação com H1/H2 e decisão concreta para a IC:** Fundamenta a referência gulosa determinística `greedy` em `src/setcover/solution.py` (usada para medir $T_G$ em H2r sem conhecer $z^*$ previamente). Alerta que $H(k)$ cresce com $k$, logo $G$ não garante distância uniforme ao ótimo entre densidades diferentes.
- **Divergências em relação ao acervo anterior:** Nenhuma.
- **Pendências:** Generalizar `greedy` em `solution.py` para aceitar custos positivos arbitrários ($c_j > 0$, maximizando $|P_k \cap U|/c_k$) na Parte 3 para suportar os experimentos WSCP (`D-022`).
