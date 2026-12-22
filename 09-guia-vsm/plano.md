# Plano: 09 · Guia VSM (Modelo do Sistema Viável)

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. Ele tem sete abas
livres, examina uma função da organização por vez, desenha o modelo sozinho,
aponta sinais de alerta e monta um relatório pronto para virar PDF ou Word.
A "casca" vem do Guia SAST, já testado.

## O que vem pronto das outras ferramentas
- Guarda automática no *armazenamento local* do navegador (um "armário" que
  só existe naquele computador). O nome do autor nunca vai para lá.
- Salvar e abrir arquivo (`.vsm.json`), caixas de confirmação, abas livres
  com bolinha de situação, mensagem de erro na tela, link "Todos os guias".
- Relatório em A4 para PDF e o gerador de Word de `_comum/gerador-word.js`.
- Início enxuto e "Explicação mais detalhada", seguindo o `PADROES.md`.

## Como as informações ficam organizadas
O estudo tem uma lista de **áreas** (cada uma principal ou de apoio), uma de
**atritos** entre as partes principais e, para cada função, **quem faz** e as
**respostas** às perguntas. Cada item tem uma identidade fixa, que não muda
quando o nome ou a ordem mudam.

## Como funcionam as partes "inteligentes"

### Situação de cada função
Uma regra só, escrita na tela: falta, fraca, a esclarecer ou funciona. Não há
nota nem porcentagem.

### Sinais de alerta
Quinze regras simples olham as respostas. Cada sinal mostra a resposta que o
causou e leva até ela. A decisão do usuário fica guardada junto com a causa.
Se a causa mudar, a ferramenta avisa e não apaga nada.

### Desenho do modelo
Um desenho em *SVG* (formato que fica nítido no PDF), com o ambiente à
esquerda, as partes principais embaixo e as outras funções em cima. A altura
cresce com o número de partes.

### Olhar para dentro de uma parte
O botão salva o estudo atual em arquivo e só depois abre o novo.

## Relatório
Capa, sumário, um capítulo por etapa, pendências, limites do método,
glossário e referências. As regras saem escritas por extenso.

## Testes
Um "robô" (o programa *Playwright*, que abre a página num navegador de
verdade e clica sozinho) confere os critérios de aceite. Outro teste preenche
um caso novo do zero.

## Etapas
- **A**: estrutura, Início, etapas 1, 2 e 3.
- **B**: etapas 4, 5 e 6.
- **C**: etapa 7, relatório, exemplo, tela inicial da suíte e revisão final.
