# Guia Drama Theory: Teoria do Drama e Análise de Confrontos

Ferramenta que guia uma pessoa ou um grupo pela Teoria do Drama (*Drama
Theory*), de Nigel Howard, Peter Bennett, Jim Bryant e Morris Bradley, na
sua forma prática, a Análise de Confrontos (*Confrontation Analysis*), e gera
um relatório organizado e bem documentado, pronto para salvar em PDF ou
baixar em Word (.docx).

O método trata um conflito ou uma negociação como uma peça de teatro:
**personagens** com **opções**, **posições** e **ameaças** enfrentam
**dilemas** (a ameaça não assusta, ninguém acredita na promessa...). São os
dilemas que geram pressão e mudança. A ferramenta monta o quadro de opções,
**sugere os seis dilemas** de cada personagem para o grupo confirmar e
ajuda a pensar as saídas, com novas cenas para comparar o antes e o depois.

Serve para **qualquer confronto**: entre empresas, órgãos públicos,
comunidades, sindicatos, sócios ou setores de uma organização. Nada vem
preenchido; o caso da greve é só um exemplo.

Versão: 1.2 (25/12/2026): telas ajustadas ao celular.
A 1.1 é de 21/12/2026: botão "Todos os guias", para voltar à tela inicial. A 1.0 é de 11/12/2026.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pela
   etapa 1**. Para ver antes um estudo fictício já preenchido (a ameaça de
   greve na fábrica Calçados Passo Firme), use **Carregar exemplo** no alto
   da página; **Resetar** volta ao estudo em branco. O que é a Teoria do
   Drama, como usar, autores e glossário ficam em blocos fechados que abrem
   com um clique.
3. As 7 etapas ficam no menu à esquerda e **podem ser abertas a qualquer
   momento**. A bolinha indica a situação: cinza (vazio), amarela (em
   andamento), verde (preenchido).
   - **Etapa 1: Qual é o confronto?** O episódio, o momento da verdade, o
     ponto de vista da análise e a fase do confronto.
   - **Etapa 2: Quem está em cena?** De 2 a 6 personagens, por papel, e os
     afetados que não decidem.
   - **Etapa 3: O que cada um pode fazer?** As opções de sim ou não de cada
     personagem (até 4 por personagem, 15 no total), que formam o quadro de
     opções.
   - **Etapa 4: O que cada um propõe e ameaça?** A posição de cada
     personagem (sim, não ou tanto faz em cada opção) e o futuro ameaçado.
     A ferramenta diz se já há acordo ou se há confronto.
   - **Etapa 5: Quem prefere o quê e quem acredita em quem?** A ordem de
     preferência dos futuros de cada personagem (com empate) e as dúvidas
     (duvida que queira, duvida que consiga).
   - **Etapa 6: Quais são os dilemas?** Os dilemas sugeridos pela
     ferramenta (cooperação, confiança, persuasão, rejeição, ameaça e
     posicionamento), para confirmar ou descartar, o mapa dos dilemas e o
     teorema fundamental.
   - **Etapa 7: Como sair dos dilemas?** Saídas típicas para cada dilema,
     emoção e racionalização, nova cena (até 3), comparação das cenas,
     plano de ação e conclusão.
4. Em cada etapa, a caixa **O que é esta etapa?** resume a etapa e o link
   **Explicação mais detalhada** traz para que serve, como fazer, o ponto
   próprio da etapa e o cuidado mais importante.
5. Ao final, abra **Relatório** e clique em **Imprimir / Salvar em PDF** ou
   **Baixar em Word (.docx)**. O Word abre no Word, no LibreOffice e no
   Google Docs, com títulos, tabelas de verdade e figuras.

## Como a ferramenta sugere os dilemas
Para cada par de personagens (A diante de B):

| Dilema de A | Quando aparece |
|---|---|
| Cooperação | B duvida que A cumpriria a parte de A na posição de B. |
| Confiança | A duvida que B cumpriria a parte de B na posição de A. |
| Persuasão | B prefere o futuro ameaçado à posição de A. |
| Rejeição | A prefere (ou gosta tanto quanto) a posição de B ao futuro ameaçado. |
| Ameaça | B duvida que A cumpriria a parte de A no futuro ameaçado. |
| Posicionamento | A prefere a posição de B à própria. |

Persuasão, rejeição e posicionamento só são conferidos quando as posições
de A e de B se chocam. A ferramenta só sugere; quem confirma é o grupo.

## Privacidade
- Nada é coletado nem enviado: tudo acontece no navegador.
- O estudo é guardado automaticamente só neste navegador (botão "Apagar
  dados deste navegador" para remover) e no arquivo `.drama.json` que você
  decidir salvar. O nome do autor nunca é guardado automaticamente.
- Registre personagens e afetados por papel ou grupo ("Sindicato dos
  Trabalhadores"), nunca pelo nome de pessoas. O método registra ameaças e
  desconfianças, por isso esse cuidado é ainda mais importante.

## Testes
- `testes/teste_drama.py`: critérios de aceite da spec (84 testes),
  inclusive cada uma das seis regras de dilema.
- `testes/teste_ponta_a_ponta.py [pasta]`: um caso novo digitado do zero
  (coleta seletiva em Vila Nova, fictício), com as telas e os relatórios
  guardados na pasta (13 testes).

## Referências principais
- BENNETT, P.; BRYANT, J.; HOWARD, N. Drama theory and confrontation
  analysis. In: ROSENHEAD, J.; MINGERS, J. (ed.). *Rational analysis for a
  problematic world revisited*. 2. ed. Chichester: Wiley, 2001. p. 225-248.
- HOWARD, N. *Confrontation analysis: how to win operations other than
  war*. Washington, DC: CCRP Publications, 1999.
- BRYANT, J. *The six dilemmas of collaboration: inter-organisational
  relationships as drama*. Chichester: Wiley, 2003.
