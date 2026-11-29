# Plano — 02 · Guia da Escolha Estratégica (SCA)

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. Ele tem quatro abas
livres (os 4 modos da SCA), guarda o trabalho sozinho e monta um relatório
pronto para virar PDF. Muita coisa é reaproveitada do Guia SSM, que já foi
testado no seu computador.

## O que vem pronto do Guia SSM
- **Guarda automática** no *armazenamento local* do navegador: um pequeno
  "armário" que só existe naquele computador, sem envio pela internet.
  O nome do autor nunca vai para o armário.
- **Salvar / Abrir arquivo**: o estudo inteiro vira um arquivo `.json`
  (um arquivo de texto organizado) que você guarda onde quiser.
- **Caixas de confirmação da própria página** (em vez das janelinhas do
  navegador, que davam problema na pré-visualização).
- **Compatibilidade com navegadores a partir de 2017** e a mensagem de erro
  na própria tela, caso algo falhe ao abrir.
- **Relatório** com a impressão do navegador ("Imprimir / Salvar em PDF"),
  em A4.

## Tela
- **Cabeçalho**: título do estudo e os botões Carregar exemplo, Resetar,
  Abrir arquivo, Salvar arquivo e Apagar dados deste navegador.
- **Abas** (sempre visíveis, nenhuma bloqueada): Início · 1 Quais decisões
  temos? · 2 Quais caminhos são possíveis? · 3 Qual caminho parece melhor? ·
  4 O que fazemos agora? · Relatório. Cada aba tem uma bolinha de status
  (cinza = vazio, amarela = em andamento, verde = preenchido), só informativa.
- **Área principal**: passos numerados, cada um num cartão, com a pergunta em
  português comum, o selo com o termo técnico, "Como fazer, na prática" e
  "Saiba mais" recolhido.
- **Glossário**: um botão "?" no cabeçalho abre o glossário em qualquer aba.

## Como as informações ficam organizadas
Por dentro, o estudo é uma lista de **perguntas** (áreas de decisão). Cada
pergunta tem um número de identidade fixo, que não muda quando você edita o
texto. Assim, opções, ligações e itens do pacote ficam "presos" à pergunta
certa (a mesma lição do estágio 5 do SSM).

## Como funcionam as partes "inteligentes"

### Mapa das decisões (grafo)
As perguntas são desenhadas como círculos distribuídos numa roda, e as
ligações como linhas entre eles. O desenho é feito em *SVG* (um formato de
desenho que o próprio navegador entende e que fica nítido no PDF).
Perguntas urgentes ganham borda grossa; importantes ganham cor forte; as do
foco ficam destacadas.

### Sugestão de foco
Cada pergunta ganha pontos: +2 se for urgente, +2 se for importante, +1 por
ligação. A ferramenta sugere as 3 de maior pontuação que estejam ligadas
entre si. O grupo aceita a sugestão com um clique ou escolhe outras.

### Caminhos possíveis (o coração da AIDA)
A ferramenta monta **todas** as combinações (uma resposta por pergunta do
foco) e descarta as que têm algum par marcado como "não combina". Com 4
perguntas de 5 respostas, são no máximo 625 combinações, o que o navegador
confere num piscar de olhos. Os caminhos com par "talvez" ficam com "?".
Isso será conferido por testes com casos de resultado conhecido (inclusive
o caso de nenhum caminho possível).

## Avisos (sempre dizendo o que fazer)
- Pergunta escrita como solução ("construir ecoponto…") → sugere reescrever
  como pergunta ("onde…?").
- Foco com mais de 4 perguntas, ou com pergunta solta.
- Pergunta do foco com menos de 2 respostas.
- Nenhum caminho possível.
- Apagar algo usado em outro modo → caixa de confirmação explicando o que
  será afetado.

## Relatório
Capa, sumário, um capítulo por modo (com "Proposto por"), figuras e tabelas
numeradas, pendências, glossário e referências em ABNT com link. Usa os
nomes técnicos do método. Sai mesmo com o estudo incompleto.

## Testes
Um "robô" (o programa *Playwright*, que abre a página num navegador de
verdade e clica sozinho) confere cada critério de aceite da spec, como no
SSM: abas livres, guarda automática, arquivo, mapa, foco, caminhos
possíveis em casos conhecidos, avisos, relatório e ausência de qualquer
conexão externa.

## Etapas
- **A**: estrutura, Início (autoria e texto-base), modos 1 e 2, glossário,
  relatório dessas partes, exemplo de Vila Serena nos modos 1 e 2.
- **B**: modo 3 (critérios, finalistas, avaliação, frente a frente,
  incertezas).
- **C**: modo 4 (pacote de compromissos), relatório completo, revisão e
  `/registro` para o INPI.
