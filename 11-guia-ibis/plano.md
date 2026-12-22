# Plano: 11 · Guia IBIS

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. As sete etapas mexem num
mesmo mapa de perguntas, respostas e argumentos, que se desenha sozinho e vira
um relatório em PDF ou Word. A "casca" vem do Guia VSM, já testado.

## O que vem pronto das outras ferramentas
- Guarda automática no *armazenamento local* do navegador (um "armário" que só
  existe naquele computador). O nome do autor nunca vai para lá.
- Salvar e abrir arquivo (`.ibis.json`), caixas de confirmação, abas livres com
  bolinha de situação, link "Todos os guias".
- Relatório em A4 e o gerador de Word de `_comum/gerador-word.js`.

## Como as informações ficam organizadas
Há uma só lista de **peças**. Cada peça é pergunta (P), resposta (R) ou
argumento (A) e sabe a qual outra está ligada. Por isso, o que se muda numa
etapa aparece em todas. O código (P1, R2, A3) nunca muda.

## Como funcionam as partes "inteligentes"
- **Encaixe:** a resposta só se liga a uma pergunta, o argumento só a uma
  resposta, e a pergunta a qualquer peça. A ligação errada é recusada com uma
  explicação.
- **Avisos de escrita:** reconhecem perguntas de sim ou não, duas perguntas
  numa só e respostas que já trazem o argumento. Podem ser ignorados.
- **Desenho:** a pergunta de partida fica à esquerda e tudo cresce para a
  direita. É feito em *SVG* (formato que fica nítido no PDF).
- **Sinais:** oito regras simples mostram os buracos da conversa. Um sinal
  dispensado volta se a peça mudar de situação.
- **Modo reunião:** uma linha de escrita, com atalhos de teclado.

## Relatório
Capa, sumário, um capítulo por etapa, mapa em figuras que cabem na folha, mapa
em texto, pendências, limites do método, glossário e referências.

## Testes
Um "robô" (o programa *Playwright*, que abre a página e clica sozinho) confere
os critérios de aceite. Ele sorteia 250 mapas e compara os sinais com uma
conta feita fora da página. Outro teste preenche um caso novo do zero.

## Etapas
- **A**: estrutura, Início, etapas 1 a 4.
- **B**: etapa 5, com mapa, modo reunião e sinais.
- **C**: etapas 6 e 7, relatório, exemplo, tela inicial da suíte e revisão.
