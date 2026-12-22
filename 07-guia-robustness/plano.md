# Plano: 07 · Guia Robustness Analysis (Análise de Robustez)

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. Ele tem sete abas
livres (as 7 etapas da Análise de Robustez), faz as contas sozinho, desenha
os caminhos que cada passo deixa abertos e monta um relatório pronto para
virar PDF ou Word. A "casca" vem do Guia SODA 1.0, que já foi testado.

## O que vem pronto das outras ferramentas
- Guarda automática no *armazenamento local* do navegador (um "armário" que
  só existe naquele computador). O nome do autor nunca vai para lá.
- Salvar e abrir arquivo (`.robustez.json`), caixas de confirmação, abas
  livres com bolinha de situação, mensagem de erro na tela.
- Relatório em A4 para PDF e o gerador de Word de `_comum/gerador-word.js`.
- Início enxuto e "Explicação mais detalhada", seguindo o `PADROES.md`.

## Como as informações ficam organizadas
O estudo tem três listas: **passos**, **futuros** e **chegadas**. Cada item
tem uma identidade fixa, que não muda quando o nome muda ou quando a ordem
muda. Duas tabelas ligam as listas:
- **compatibilidade**: para cada par (passo, chegada), sim, não ou ainda não
  respondido;
- **notas**: para cada par (chegada, futuro), uma das cinco respostas e o
  porquê.
Os rótulos P1, F1 e C1 seguem a ordem da lista.

## Como funcionam as partes "inteligentes"

### Contas
Para cada passo e cada futuro, a ferramenta conta as chegadas boas (ou muito
boas) que o passo permite e divide por todas as chegadas boas daquele
futuro: é a robustez. A debilidade é a mesma conta com as ruins. As frações
são comparadas por multiplicação de números inteiros, para que 1 de 3 e 2 de
6 sejam sempre iguais, sem erro de arredondamento.

### Passo que perde em tudo
A ferramenta compara os passos dois a dois. Um passo é apontado quando outro
é igual ou melhor em todas as células das duas tabelas e melhor em pelo
menos uma.

### Desenho dos caminhos
Um desenho em *SVG* (formato que fica nítido no PDF), com os passos à
esquerda e as chegadas à direita. As linhas ligam cada passo ao que ele
deixa possível. Clicar num passo destaca as linhas dele.

## Relatório
Capa, sumário, um capítulo por etapa, pendências, glossário e referências.
A regra da conta sai escrita por extenso.

## Testes
Um "robô" (o programa *Playwright*, que abre a página num navegador de
verdade e clica sozinho) confere os critérios de aceite. As contas são
comparadas com a tabela da spec e com uma conta independente, feita fora da
página, em estudos sorteados. Um estudo no tamanho máximo mede se a página
responde. Outro teste preenche um caso novo do zero.

## Etapas
- **A**: estrutura, Início, etapas 1, 2 e 3.
- **B**: etapas 4 e 5 (chegadas, compatibilidade, desenho, notas).
- **C**: etapas 6 e 7, relatório completo, exemplo e revisão final.
