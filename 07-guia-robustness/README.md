# Guia Robustness Analysis: Análise de Robustez

Ferramenta que guia uma pessoa ou um grupo pela Análise de Robustez
(*Robustness Analysis*), método de Jonathan Rosenhead, e gera um relatório
organizado e bem documentado, pronto para salvar em PDF ou baixar em Word
(.docx).

O método serve para decidir quando o futuro é muito incerto e a decisão pode
ser tomada por partes. Em vez de procurar o plano perfeito, ele compara os
**primeiros passos** possíveis e mostra quais deixam abertos mais caminhos
bons em cada futuro.

Serve para **qualquer decisão** desse tipo. Nada vem preenchido; o caso da
renovação da frota é só um exemplo.

Versão: 1.2 (25/12/2026): telas ajustadas ao celular.
A 1.1 é de 21/12/2026: botão "Todos os guias", para voltar à tela inicial. A 1.0 é de 21/12/2026.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pela
   etapa 1**. Para ver antes um estudo fictício já preenchido (a frota da
   Distribuidora Rota Clara), use **Carregar exemplo** no alto da página;
   **Resetar** volta ao estudo em branco.
3. As 7 etapas ficam no menu à esquerda e **podem ser abertas a qualquer
   momento**. A bolinha indica a situação: cinza (vazio), amarela (em
   andamento), verde (preenchido).
   - **Etapa 1: Qual é a decisão?** O que decidir, até quando olhar, o que
     não se sabe, se o método serve para o caso e quem participa.
   - **Etapa 2: Que primeiro passo podemos dar?** De 2 a 8 passos.
   - **Etapa 3: Como o futuro pode ser?** De 1 a 6 futuros bem diferentes.
   - **Etapa 4: Aonde podemos chegar?** De 2 a 20 chegadas e, para cada
     passo, se ainda dá para chegar lá. O desenho dos caminhos sai sozinho.
   - **Etapa 5: Como cada chegada se sai?** Uma nota por chegada, um futuro
     por vez.
   - **Etapa 6: Que passo deixa mais portas abertas?** Os quadros de
     robustez e debilidade, e o que chama a atenção.
   - **Etapa 7: O que fazemos agora?** O passo escolhido, o que continua
     aberto, os cuidados e os sinais para acompanhar.
4. Em cada etapa, a caixa **O que é esta etapa?** resume a etapa e o link
   **Explicação mais detalhada** traz para que serve, como fazer, o ponto
   próprio da etapa e o cuidado mais importante.
5. Ao final, abra **Relatório** e clique em **Imprimir / Salvar em PDF** ou
   **Baixar em Word (.docx)**. O arquivo `relatorio-exemplo.pdf` mostra o
   relatório gerado com o exemplo.

## Como a ferramenta faz as contas
| Medida | Conta, em cada futuro |
|---|---|
| Robustez | Chegadas boas ou muito boas que o passo ainda permite, divididas por todas as boas ou muito boas daquele futuro. Quanto maior, melhor. |
| Debilidade | A mesma conta com as chegadas ruins ou muito ruins. Quanto menor, melhor. |
| Passo que perde em tudo | Outro passo é igual ou melhor nas duas medidas, em todos os futuros, e melhor em pelo menos uma. |

Notas "em dúvida" ou em branco não entram na conta. Não há média entre
futuros nem nota final. Os destaques "muita porta aberta, para o bem e para o
mal" e "o futuro que mais pesa na escolha" são leituras próprias da
ferramenta, e isso está escrito na tela e no relatório.

## Privacidade
- Nada é coletado nem enviado: tudo acontece no navegador.
- O estudo é guardado automaticamente só neste navegador (botão "Apagar
  dados deste navegador" para remover) e no arquivo `.robustez.json` que você
  decidir salvar. O nome do autor nunca é guardado automaticamente.
- Registre participantes e responsáveis por papel ("Gerência de frota"),
  nunca pelo nome de pessoas.
- O exemplo e os testes usam somente dados fictícios.

## Testes
- `testes/teste_robustness.py`: critérios de aceite da spec (107 testes). As
  contas são comparadas com a tabela da spec, com casos feitos à mão e com
  300 estudos sorteados, calculados de novo fora da página.
- `testes/teste_ponta_a_ponta.py [pasta]`: um caso novo digitado do zero (a
  água de uma cooperativa de frutas, fictício), com as telas e os relatórios
  guardados na pasta (15 testes).

## Referências principais
- ROSENHEAD, J. Robustness analysis: keeping your options open. In:
  ROSENHEAD, J.; MINGERS, J. (ed.). *Rational analysis for a problematic
  world revisited*. 2. ed. Chichester: Wiley, 2001. p. 181-207.
- ROSENHEAD, J. Robustness analysis. *Newsletter of the European Working
  Group "Multiple Criteria Decision Aiding"*, Fall 2002.
- NAMEN, A. A.; BORNSTEIN, C. T.; ROSENHEAD, J. The use of robustness
  analysis for planning actions in a poor Brazilian community. *Pesquisa
  Operacional*, v. 30, n. 2, p. 267-280, 2010.
- CAPLIN, D. A.; KORNBLUTH, J. S. H. Multiobjective investment planning under
  uncertainty. *Omega*, v. 3, n. 4, p. 423-441, 1975.
