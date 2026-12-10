# Plano: 04 · Guia do Pensamento Focado em Valores (VFT)

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. Ele tem sete abas
livres (as 7 etapas do VFT), guarda o trabalho sozinho e monta um relatório
pronto para virar PDF ou Word. Quase toda a "casca" vem do Guia SCA 1.0,
que já foi testado.

## O que vem pronto das outras ferramentas
- **Guarda automática** no *armazenamento local* do navegador (um pequeno
  "armário" que só existe naquele computador). O nome do autor nunca vai
  para o armário.
- **Salvar / Abrir arquivo**: o estudo inteiro vira um arquivo `.vft.json`.
- **Caixas de confirmação da própria página** e mensagem de erro na tela.
- **Abas livres com bolinha de status**, como no SCA.
- **Relatório** em A4 com "Imprimir / Salvar em PDF" e o gerador de Word de
  `_comum/gerador-word.js`, copiado para dentro do `index.html`.
- **Início enxuto** e **"O que é esta etapa?" + "Explicação mais
  detalhada"**, seguindo o `PADROES.md`.

## Tela
- **Cabeçalho**: título do estudo e os botões Carregar exemplo, Resetar,
  Abrir arquivo, Salvar arquivo, Apagar dados deste navegador e "?"
  (glossário).
- **Abas** (nenhuma bloqueada): Início · 1 Qual é a decisão? · 2 O que
  importa para nós? · 3 É um fim ou um meio? · 4 Como os objetivos se
  ligam? · 5 Como saber se estamos indo bem? · 6 Que alternativas os
  valores sugerem? · 7 Como as alternativas se saem? · Relatório.
- **Área principal**: passos numerados, cada um num cartão, com a pergunta
  em português comum, o selo com o termo técnico, "Como fazer, na prática"
  e "Saiba mais" recolhido.

## Como as informações ficam organizadas
Por dentro, o estudo é uma lista de **objetivos**. Cada objetivo tem um
número de identidade fixo, que não muda quando o texto é editado, e guarda:
de que valor nasceu, se é fim ou meio, quem é o "pai" na hierarquia, quais
fins ele ajuda (se for meio) e a sua medida. As alternativas e as células
da tabela de consequências apontam para esse número. Assim, editar um
objetivo não quebra nada nas outras etapas (a mesma lição do SSM e do SCA).

## Como funcionam as partes "inteligentes"

### Perguntas para lembrar valores
As dez perguntas de Keeney ficam guardadas no próprio arquivo, cada uma
com um exemplo. O carrossel mostra uma por vez. Cada resposta entra na
lista de valores com a etiqueta da pergunta, e o relatório mostra quantos
valores vieram de cada pergunta.

### Aviso "isso parece uma alternativa"
Uma lista curta de verbos de ação (comprar, contratar, construir, criar,
instalar, implantar...) no começo da frase dispara o aviso, sempre com a
sugestão "Pergunte: por que isso é importante?". É só um aviso; o usuário
pode manter o texto.

### Teste do por quê
Para cada objetivo, dois botões: "ajuda a alcançar outro" e "importa por
si só". No primeiro caso, abre uma lista para escolher o fim (ou escrever
um novo). A ferramenta não deixa ligar um objetivo a ele mesmo nem criar
um círculo (A ajuda B, B ajuda A), e explica por quê.

### Figuras
- **Hierarquia**: árvore desenhada de cima para baixo em *SVG* (formato de
  desenho que o navegador entende e que fica nítido no PDF). Os níveis são
  calculados pelos "pais" de cada objetivo.
- **Rede meios-fins**: os fins ficam numa faixa no alto e os meios embaixo,
  em camadas (um meio que ajuda outro meio fica mais abaixo), com setas
  apontando para cima.
- No Word, as duas figuras vão como imagens PNG (o SVG é convertido no
  próprio navegador, como no SSM e no SCA).

### Tabela de consequências
Montada sozinha a partir dos objetivos fundamentais da ponta e da lista
final de alternativas. Cada célula guarda o texto e a marcação verbal. A
cor é suave e vem acompanhada da palavra (para quem não distingue cores e
para a impressão em preto e branco).

## Avisos (sempre dizendo o que fazer)
- Objetivo que parece alternativa ou restrição.
- Objetivo meio sem fim ligado.
- Nenhum objetivo fundamental, ou mais de 10.
- Fundamental da ponta sem medida; medida indireta sem observação.
- Menos de 2 alternativas na lista final.
- Apagar algo usado em outra etapa → caixa de confirmação explicando o que
  será afetado.

## Relatório
Capa, sumário, um capítulo por etapa (com "Proposto por"), capítulo de
oportunidades de decisão, figuras e tabelas numeradas, pendências, glossário
e referências em ABNT com link. Usa os nomes técnicos do método. Sai mesmo
com o estudo incompleto, em PDF e em Word.

## Testes
Um "robô" (o programa *Playwright*, que abre a página num navegador de
verdade e clica sozinho) confere cada critério de aceite da spec, como nas
outras ferramentas: abas livres, guarda automática, arquivo, teste do por
quê (inclusive o bloqueio de círculos), figuras, tabela de consequências,
avisos, relatório em PDF e Word (estilos, tabelas e imagens), Início
enxuto, explicações por etapa, ausência de travessões e de conexões
externas. Um teste de ponta a ponta preenche um caso novo do zero e guarda
as telas e os relatórios.

## Etapas
- **A**: estrutura, Início, etapas 1, 2 e 3, glossário, relatório dessas
  partes, exemplo nas etapas 1 a 3.
- **B**: etapas 4 e 5 (hierarquia, rede, atributos) com figuras.
- **C**: etapas 6 e 7, oportunidades de decisão, relatório completo em PDF
  e Word, exemplo completo e revisão final.
