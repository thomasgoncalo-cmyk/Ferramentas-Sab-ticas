# Plano: 13 · Guia Planejamento Interativo

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. O grupo descreve o que
tem, desenha o que queria ter hoje, e o programa conta de trás para frente até
quando cada coisa precisa começar. A "casca" vem do Guia Análise Morfológica,
já testado.

## O que vem pronto das outras ferramentas
- Guarda automática no *armazenamento local* do navegador (um "armário" que só
  existe naquele computador). O nome do autor nunca vai para lá.
- Salvar e abrir arquivo (`.interativo.json`), caixas de confirmação, abas
  livres com bolinha de situação, link "Todos os guias".
- Relatório em A4 e o gerador de Word de `_comum/gerador-word.js`.

## Como as informações ficam organizadas
Cada item tem uma identidade que nunca muda. O código que aparece na tela (D1,
L2, M3) vem da posição. Por isso dá para mudar textos e a ordem sem desfazer
nenhuma ligação. O que se escreve numa etapa aparece nas seguintes.

## Como funcionam as partes "inteligentes"
- **Projeções:** a mesma mudança repetida a cada ano, até o ano escolhido.
- **Prazos:** duas passadas pelos meios escolhidos. Na ida, o mais cedo que
  cada um pode começar. Na volta, do prazo das lacunas até hoje, o mais tarde.
  A diferença é a folga. Se ela for negativa, o plano não cabe.
- **Quem manda no prazo:** o programa guarda qual lacuna ou qual meio impôs a
  data e mostra isso em uma frase.
- **Círculos:** antes de aceitar "só pode começar depois de", o programa segue
  as ligações para ver se elas voltam ao ponto de partida.
- **Recursos:** uma soma por período. Cada ajuste mexe no que se precisa ou no
  que se tem.

## Testes
Um "robô" (o programa *Playwright*, que abre a página e clica sozinho) confere
os critérios de aceite. Ele sorteia projeções, planos e recursos e compara os
números com contas feitas fora da página. Outro teste preenche um caso novo do
zero.

## Etapas
- **A**: estrutura, Início, etapas 1 a 3.
- **B**: etapas 4 e 5, com a conta de prazos e a escada de volta.
- **C**: etapas 6 e 7, relatório, exemplo, tela inicial da suíte e revisão.
