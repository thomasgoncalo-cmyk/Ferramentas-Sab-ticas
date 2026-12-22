# Plano: 12 · Guia Análise Morfológica

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. O usuário monta um quadro
de partes e formas, risca os pares impossíveis e clica no quadro para ver o que
ainda é possível. A "casca" vem do Guia IBIS, já testado.

## O que vem pronto das outras ferramentas
- Guarda automática no *armazenamento local* do navegador (um "armário" que só
  existe naquele computador). O nome do autor nunca vai para lá.
- Salvar e abrir arquivo (`.morfo.json`), caixas de confirmação, abas livres com
  bolinha de situação, link "Todos os guias".
- Relatório em A4 e o gerador de Word de `_comum/gerador-word.js`.

## Como as informações ficam organizadas
Cada parte e cada forma têm uma identidade que nunca muda. O código que aparece
na tela (A1, B2) vem da posição. Por isso dá para mudar textos e a ordem sem
perder nenhuma marcação de par.

## Como funcionam as partes "inteligentes"
- **A conta:** o programa passa por todas as combinações (até 100 mil) e guarda
  as que não têm nenhum X. Só refaz a conta quando algo que a afeta muda.
- **O quadro "e se?":** a cada clique, conta de novo quantas das que sobraram
  têm as formas fixas.
- **"Por que ficou de fora?":** procura a coluna em que tudo o que está aberto é
  barrado. Se não achar, diz que é o conjunto que impede.
- **Julgamentos que mais pesam:** conta as combinações que têm um único X. São
  as que voltariam se aquele X fosse retirado.

## Testes
Um "robô" (o programa *Playwright*, que abre a página e clica sozinho) confere
os critérios de aceite. Ele sorteia 200 quadros e compara os números com uma
conta feita fora da página. Outro teste preenche um caso novo do zero.

## Etapas
- **A**: estrutura, Início, etapas 1 a 3.
- **B**: etapas 4 e 5, com os pares e o quadro interativo.
- **C**: etapas 6 e 7, relatório, exemplo, tela inicial da suíte e revisão.
