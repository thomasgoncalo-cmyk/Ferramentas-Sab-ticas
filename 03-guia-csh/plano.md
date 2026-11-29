# Plano — 03 · Guia da Heurística Crítica de Sistemas (CSH)

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. Ele conduz o grupo em
5 passos (o que olhamos e para quê → como deveria ser → como é → os modos
coincidem? → conforme o uso), guarda o trabalho sozinho e monta um relatório
pronto para virar PDF. A base técnica é reaproveitada do Guia SSM e do Guia
SCA.

## O que vem pronto dos guias anteriores
- **Guarda automática** no *armazenamento local* do navegador: um pequeno
  "armário" que só existe naquele computador, sem envio pela internet.
  O nome do autor nunca vai para o armário.
- **Salvar / Abrir arquivo** `.json` (um arquivo de texto organizado), com
  conferência do conteúdo ao abrir.
- **Caixas de confirmação da própria página.**
- **Compatibilidade com navegadores a partir de 2017** e mensagem de erro na
  própria tela.
- **Relatório** pela impressão do navegador, em A4.
- Padrão para leigos: cartões numerados, pergunta em português comum, selo
  com o termo técnico, "Como fazer, na prática", "Saiba mais", glossário.

## Tela
- Cabeçalho com os botões; menu lateral com status por passo; seletor de
  perspectiva só quando há mais de uma; os 4 grupos como blocos recolhidos,
  com uma linha separando envolvidos (1–3) de afetados (4).

## Como as informações ficam organizadas
- O estudo tem: sistema em análise, **uso** escolhido e de 1 a 3
  **perspectivas**.
- Cada perspectiva guarda, para cada uma das 12 perguntas: "deveria ser",
  "é", "coincidem?" e "questão em aberto", além dos campos do passo 5.
- As 12 perguntas ficam numa **tabela fixa dentro do programa**, conferida
  com o texto dos autores.
- Trocar o uso só muda o que aparece na tela; nada é apagado.

## Partes "inteligentes"
- **Ordem e obrigatoriedade conforme o uso** (passo 3 opcional no
  mapeamento ideal; renomeado na contestação).
- **Comparação**: os botões só funcionam com os dois modos; se um modo for
  apagado, a marcação volta a "sem resposta", com aviso.
- **Mapa das fronteiras** em *SVG* (formato de desenho que o navegador
  entende e que fica nítido no PDF), com cor e símbolo (=, ≠, –).
- **Entre perspectivas**: respostas lado a lado; a divergência é marcada
  pelo grupo (comparar textos automaticamente não seria confiável).
- **Modelo de frase** na contestação, montado com as respostas do grupo.

## Avisos (sempre dizendo o que fazer)
- Grupo 4 vazio; pergunta 10 igual à 4; uso não escolhido; comparação
  desfeita; apagar perspectiva ou trocar o uso pede confirmação.

## Testes
Um "robô" (o programa *Playwright*, que abre a página num navegador de
verdade e clica sozinho) confere cada critério de aceite da spec.

## Etapas
- **A**: estrutura, Início, passos 1 a 3, glossário, relatório parcial.
- **B**: passos 4 e 5, relatório completo, exemplo completo, `/registro`.
