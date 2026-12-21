# Plano: 06 · Guia SODA (mapas cognitivos)

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. Ele tem sete abas
livres (as 7 etapas da SODA), desenha o mapa cognitivo sozinho, faz as
contas da análise e monta um relatório pronto para virar PDF ou Word. A
"casca" vem do Guia VFT 1.1, que já foi testado. A parte nova é o mapa.

## O que vem pronto das outras ferramentas
- Guarda automática no *armazenamento local* do navegador (um "armário" que
  só existe naquele computador). O nome do autor nunca vai para lá.
- Salvar e abrir arquivo (`.soda.json`), caixas de confirmação, abas livres
  com bolinha de situação, mensagem de erro na tela.
- Relatório em A4 para PDF e o gerador de Word de `_comum/gerador-word.js`.
- Início enxuto e "Explicação mais detalhada", seguindo o `PADROES.md`.

## Como as informações ficam organizadas
O estudo é uma lista de **ideias** e uma lista de **ligações** entre elas.
Cada ideia tem uma identidade fixa e um número que não muda, e guarda a
frase, o contraste, quem a disse, o papel e o tema. Cada ligação guarda de
onde sai, aonde chega e se é negativa. Por isso, mudar o texto de uma ideia
não quebra o mapa, a análise nem o acordo.

## Como funcionam as partes "inteligentes"

### Desenho do mapa
O mapa é um desenho em *SVG* (formato que o navegador entende e que fica
nítido no PDF).
1. Quando há círculos, uma das setas do círculo é ignorada, só para decidir
   a altura das caixas.
2. As ideias sem seta saindo ficam no alto. As outras descem um degrau a
   cada seta.
3. Dentro de cada degrau, as caixas mudam de lugar algumas vezes para
   diminuir o cruzamento de setas.
4. A seta desvia das caixas que estão no caminho, para não parecer que liga
   ideias que não se ligam.
Quando o usuário arrasta uma caixa, todas as posições ficam guardadas. Uma
ideia nova entra no espaço livre mais perto das ideias ligadas a ela.

### Juntar ideias
A ideia que sai fica guardada dentro da que fica, com as suas ligações.
Assim, "Desfazer" devolve tudo ao lugar.

### Análise (Eden, 2004)
- **Círculos**: procura do menor para o maior, até 20. Há um limite de
  esforço, para mapas muito emaranhados não travarem a página.
- **Domínio**: setas que chegam mais setas que saem.
- **Centralidade**: 1 para as vizinhas, 1/2 a dois passos, 1/3 a três, e
  assim por diante, até o fim do mapa.
- **Opções potentes e dilemas**: segue as setas da opção até cada objetivo,
  sem passar duas vezes pela mesma ideia. Duas setas negativas no caminho se
  anulam. O resultado diz se a opção ajuda, atrapalha ou faz as duas coisas.

## Relatório
Capa, sumário, um capítulo por etapa, pendências, glossário e referências.
O mapa sai como figura. Com mais de 40 ideias, sai também um mapa por tema.

## Testes
Um "robô" (o programa *Playwright*, que abre a página num navegador de
verdade e clica sozinho) confere os critérios de aceite. As contas da
análise são comparadas com mapas pequenos resolvidos à mão. Um mapa de 200
ideias mede se a página continua respondendo. Outro teste preenche um caso
novo do zero e guarda as telas e os relatórios.

## Etapas
- **A**: estrutura, Início, etapas 1, 2 e 3, mapa.
- **B**: etapas 4 e 5 (juntar, ilhas, temas, papéis).
- **C**: etapas 6 e 7, relatório completo, exemplo e revisão final.
