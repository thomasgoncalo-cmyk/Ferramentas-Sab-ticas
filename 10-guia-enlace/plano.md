# Plano: 10 · Guia Enlace Causal

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. Ele tem sete abas
livres, desenha o diagrama sozinho, encontra os ciclos, conta a história de
cada um e monta um relatório pronto para virar PDF ou Word. A "casca" vem do
Guia SODA, já testado.

## O que vem pronto das outras ferramentas
- Guarda automática no *armazenamento local* do navegador (um "armário" que
  só existe naquele computador). O nome do autor nunca vai para lá.
- Salvar e abrir arquivo (`.enlace.json`), caixas de confirmação, abas livres
  com bolinha de situação, mensagem de erro na tela, link "Todos os guias".
- Relatório em A4 para PDF e o gerador de Word de `_comum/gerador-word.js`.
- Do SODA: a busca de caminhos fechados e o arrastar das caixas.
- Início enxuto e "Explicação mais detalhada", seguindo o `PADROES.md`.

## Como as informações ficam organizadas
O estudo tem uma lista de **fatores** e uma de **setas**. Cada fator tem um
número e uma identidade fixa, que não mudam quando o nome muda. Um ciclo é
reconhecido pela sequência dos seus fatores. Por isso o nome dele fica
guardado mesmo que uma seta suma, e volta se a seta voltar.

## Como funcionam as partes "inteligentes"

### Desenho do diagrama
As caixas se comportam como se houvesse molas entre elas: as ligadas se
aproximam e as outras se afastam, até o desenho ficar equilibrado. Depois, um
ajuste garante que nenhuma fique em cima da outra. As setas são curvas, para
os ciclos parecerem redondos. O mesmo diagrama sai sempre com o mesmo desenho.

### Ciclos
A ferramenta procura todos os caminhos que voltam ao ponto de partida sem
repetir fator, conta as setas de menos e escreve a história em frases. Se
houver muitos, mostra os 20 mais curtos e os que já têm nome.

### Padrões e efeitos
Regras simples, escritas na tela. A resposta do grupo sempre prevalece.

## Relatório
Capa, sumário, um capítulo por etapa, limites, pendências, glossário e
referências. Uma figura para o diagrama e uma para cada ciclo com nome.

## Testes
Um "robô" (o programa *Playwright*, que abre a página num navegador de
verdade e clica sozinho) confere os critérios de aceite. Outro teste preenche
um caso novo do zero.

## Etapas
- **A**: estrutura, Início, etapas 1 a 4, com o diagrama.
- **B**: etapas 5 e 6: ciclos, histórias, padrões e explicação.
- **C**: etapa 7, relatório, exemplo, tela inicial da suíte e revisão final.
