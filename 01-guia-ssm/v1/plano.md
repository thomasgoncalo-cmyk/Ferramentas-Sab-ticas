# Plano — Assistente SSM: CATWOE e Definição-Raiz

## Em uma frase
Um único arquivo `index.html` que você abre no navegador; tudo o que
você digita fica na memória da própria página e só sai dela quando você
mesmo clica em "Salvar arquivo".

## Como a ferramenta é organizada
- **HTML** (o esqueleto): define as áreas da tela — cabeçalho com
  botões, painel de explicação, os 4 passos e o glossário.
- **CSS** (a aparência): cores, espaçamentos e a versão para impressão.
- **JavaScript** (o comportamento): a linguagem que roda dentro do
  navegador e faz a página reagir ao que você digita.

## Como os dados ficam guardados enquanto você trabalha
Um único "objeto" (uma ficha organizada) com:
- a situação-problema (título e descrição);
- a lista de perspectivas, cada uma com P, Q, R, C, A, T-entrada,
  T-saída, W, O, E, os 3E e, se houver, o texto editado à mão.

Toda vez que um campo muda, a página redesenha a definição-raiz, os
avisos e a tabela de comparação a partir dessa ficha.

## Como a definição-raiz é montada
A frase-modelo é montada só com os trechos preenchidos, para não sair
"de propriedade de [vazio]". Cada trecho recebe a cor do seu elemento.
Se você editar o texto à mão, a ferramenta guarda a sua versão e, se os
campos mudarem depois, mostra um aviso com o botão "Regerar" (que pede
confirmação antes de substituir).

## Como salvar e abrir
- **Salvar**: a página cria um arquivo `.json` (texto organizado) e o
  navegador o baixa para o seu computador.
- **Abrir**: você escolhe esse arquivo; a página o lê e confere se é do
  formato certo antes de carregar.
- Nada é guardado no navegador nem enviado para a internet.

## Impressão
Uma folha de estilo de impressão esconde botões e formulários e mostra
a situação, as definições-raiz e a tabela de comparação.

## Como vamos testar
Um robô de testes abre a página num navegador invisível, preenche
campos com o exemplo fictício e confere cada critério de aceite da spec.
