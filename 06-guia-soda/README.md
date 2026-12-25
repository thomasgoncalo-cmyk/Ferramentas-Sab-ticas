# Guia SODA: mapas cognitivos

Ferramenta que guia uma pessoa ou um grupo pela SODA (*Strategic Options
Development and Analysis*), método de Colin Eden e Fran Ackermann, e gera um
relatório organizado e bem documentado, pronto para salvar em PDF ou baixar
em Word (.docx).

O método registra o que cada um pensa sobre um problema, com as próprias
palavras, e liga as ideias por setas que querem dizer "pode levar a". O
desenho é o **mapa cognitivo**: ações embaixo, questões no meio, objetivos
no alto. Os mapas de todos viram um só, o grupo analisa o que ele mostra e
combina o que fazer.

Serve para **qualquer problema**. Nada vem preenchido; o caso do posto de
saúde é só um exemplo.

Versão: 1.2 (25/12/2026): telas ajustadas ao celular e ao tablet.
A 1.1 é de 21/12/2026: botão "Todos os guias", para voltar à tela inicial. A 1.0 é de 21/12/2026.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pela
   etapa 1**. Para ver antes um estudo fictício já preenchido (filas e
   faltas no Posto de Saúde Jardim das Acácias), use **Carregar exemplo** no
   alto da página; **Resetar** volta ao estudo em branco.
3. As 7 etapas ficam no menu à esquerda e **podem ser abertas a qualquer
   momento**. A bolinha indica a situação: cinza (vazio), amarela (em
   andamento), verde (preenchido).
   - **Etapa 1: Qual é a questão?** A situação que preocupa, os
     participantes (por papel, até 8) e como as ideias foram colhidas.
   - **Etapa 2: Que ideias aparecem?** As frases de cada um, uma por linha
     (dá para colar várias), e o contraste: em vez de quê?
   - **Etapa 3: O que leva a quê?** A escada de perguntas (por que isso
     importa? como chegar a isso?) cria as setas, e o mapa se desenha
     sozinho. As caixas podem ser arrastadas.
   - **Etapa 4: Como as visões se juntam?** O mapa de cada participante,
     ideias iguais juntadas (dá para desfazer), pontas soltas e temas.
   - **Etapa 5: Qual é o papel de cada ideia?** Objetivos (a alcançar ou a
     evitar), questões estratégicas e opções.
   - **Etapa 6: O que o mapa mostra?** Círculos, ideias mais ligadas e mais
     centrais, opções que ajudam mais objetivos, objetivos sem ação e
     dilemas.
   - **Etapa 7: O que vamos fazer?** Ações em discussão, apoio de cada
     participante, primeiro passo, responsável, prazo e aprendizado.
4. Em cada etapa, a caixa **O que é esta etapa?** resume a etapa e o link
   **Explicação mais detalhada** traz para que serve, como fazer, o ponto
   próprio da etapa e o cuidado mais importante.
5. Ao final, abra **Relatório** e clique em **Imprimir / Salvar em PDF** ou
   **Baixar em Word (.docx)**. O mapa vai como figura e as tabelas são de
   verdade, para copiar em outros textos.

## Como a ferramenta analisa o mapa
| Análise | Conta |
|---|---|
| Círculo | Caminho de setas que volta ao começo. Com número par de setas negativas (ou nenhuma), se reforça; com número ímpar, se controla. |
| Domínio | Setas que chegam mais setas que saem. |
| Centralidade | Soma de todas as ideias alcançáveis, com peso 1 (vizinhas), 1/2 (a dois passos), 1/3 (a três) e assim por diante, pelo caminho mais curto. |
| Opção potente | Quantos objetivos a opção alcança seguindo as setas, e se ajuda ou atrapalha. |
| Dilema | Opção que ajuda e atrapalha ao mesmo tempo. |
| Objetivo sem ação | Nenhuma opção ajuda o objetivo. Leitura própria da ferramenta, não está na obra. |

As demais análises seguem Eden (2004). Os números só indicam para onde
olhar; quem decide é o grupo.

## Privacidade
- Nada é coletado nem enviado: tudo acontece no navegador.
- O estudo é guardado automaticamente só neste navegador (botão "Apagar
  dados deste navegador" para remover) e no arquivo `.soda.json` que você
  decidir salvar. O nome do autor nunca é guardado automaticamente.
- Registre participantes e responsáveis por papel ("Equipe do posto"),
  nunca pelo nome de pessoas, e não cole trechos que identifiquem alguém.

## Testes
- `testes/teste_soda.py`: critérios de aceite da spec (129 testes), com as
  contas da análise conferidas à mão em mapas pequenos e um mapa de 200
  ideias.
- `testes/teste_ponta_a_ponta.py [pasta]`: um caso novo digitado do zero
  (falta de água num assentamento rural, fictício), com as telas e os
  relatórios guardados na pasta (17 testes).

## Referências principais
- ACKERMANN, F.; EDEN, C. Strategic options development and analysis. In:
  REYNOLDS, M.; HOLWELL, S. (ed.). *Systems approaches to making change: a
  practical guide*. 2. ed. London: Springer, 2020. p. 139-199.
- EDEN, C. Cognitive mapping. *European Journal of Operational Research*,
  v. 36, n. 1, p. 1-13, 1988.
- EDEN, C. Analyzing cognitive maps to help structure issues or problems.
  *European Journal of Operational Research*, v. 159, n. 3, p. 673-686, 2004.
