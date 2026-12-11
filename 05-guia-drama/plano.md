# Plano: 05 · Guia Drama Theory (Teoria do Drama e Análise de Confrontos)

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. Ele tem sete abas
livres (as 7 etapas da Análise de Confrontos), guarda o trabalho sozinho e
monta um relatório pronto para virar PDF ou Word. Quase toda a "casca" vem
do Guia VFT 1.0 e do Guia SCA 1.0, que já foram testados.

## O que vem pronto das outras ferramentas
- **Guarda automática** no *armazenamento local* do navegador (um pequeno
  "armário" que só existe naquele computador). O nome do autor nunca vai
  para o armário.
- **Salvar / Abrir arquivo**: o estudo inteiro vira um arquivo `.drama.json`.
- **Caixas de confirmação da própria página** e mensagem de erro na tela.
- **Abas livres com bolinha de status**, como no SCA e no VFT.
- **Relatório** em A4 com "Imprimir / Salvar em PDF" e o gerador de Word de
  `_comum/gerador-word.js`, copiado para dentro do `index.html`.
- **Início enxuto** e **"O que é esta etapa?" + "Explicação mais
  detalhada"**, seguindo o `PADROES.md`.

## Tela
- **Cabeçalho**: título do estudo e os botões Carregar exemplo, Resetar,
  Abrir arquivo, Salvar arquivo, Apagar dados deste navegador e "?"
  (glossário).
- **Abas** (nenhuma bloqueada): Início · 1 Qual é o confronto? · 2 Quem
  está em cena? · 3 O que cada um pode fazer? · 4 O que cada um propõe e
  ameaça? · 5 Quem prefere o quê e quem acredita em quem? · 6 Quais são os
  dilemas? · 7 Como sair dos dilemas? · Relatório.
- **Seletor de cena** no alto das etapas 2 a 7 (só aparece quando há mais
  de uma cena).
- **Área principal**: passos numerados, cada um num cartão, com a pergunta
  em português comum, o selo com o termo técnico, "Como fazer, na prática"
  e "Saiba mais" recolhido.

## Como as informações ficam organizadas
Por dentro, o estudo é uma lista de **cenas**. Cada cena guarda:
- **personagens** (cada um com um número de identidade fixo);
- **opções** (cada uma com número fixo e o número do personagem dono);
- **posições**: para cada personagem, uma marca por opção (sim, não ou
  tanto faz);
- **futuro ameaçado**: uma marca por opção;
- **preferências**: para cada personagem, a ordem dos futuros (com empate);
- **dúvidas**: quem duvida, de quem, de qual opção e o tipo;
- **dilemas**: os sugeridos (com a situação: a confirmar, confirmado ou
  descartado) e os anotados à mão;
- **saídas** escolhidas para cada dilema.

Tudo aponta para os números fixos, e não para os textos. Assim, editar o
nome de um personagem ou de uma opção não quebra nada nas outras etapas (a
mesma lição do SSM, do SCA e do VFT). "Criar nova cena" faz uma cópia
completa da cena atual, mantendo os mesmos números, o que permite comparar
as cenas linha a linha.

## Como funcionam as partes "inteligentes"

### Rascunho do futuro ameaçado
Ao abrir a etapa 4 pela primeira vez, a coluna do futuro ameaçado vem
preenchida com o que cada personagem faria na própria posição (cada um
"segue o seu plano"). O usuário ajusta onde a ameaça é diferente.

### Acordo ou confronto
Compara o futuro ameaçado com cada posição, opção por opção ("tanto faz"
combina com qualquer marca). Se todas batem, mostra "já existe acordo";
senão, lista onde estão as diferenças.

### Sugestão dos dilemas
Para cada par de personagens (A diante de B), aplica as seis regras da
spec (seção 7.6) usando as preferências e as dúvidas. Uma regra sem dados
suficientes (por exemplo, preferência ainda não informada) não sugere nada
e vira uma pendência ("Falta a preferência de B para conferir o dilema de
persuasão de A"). A situação de cada dilema (confirmado ou descartado)
fica guardada; se as etapas 4 ou 5 mudarem e o dilema deixar de valer,
ele aparece riscado com um aviso, em vez de sumir sem explicação.

### Saídas típicas
Uma pequena tabela guardada no próprio arquivo liga cada tipo de dilema a
2 a 4 saídas típicas, com uma frase cada, tiradas de Bryant (2003) e de
Bennett, Bryant e Howard (2001).

### Figuras e quadros
- **Quadro de opções**: tabela HTML com ✔, ✘ e ?, com o quadradinho de
  dúvida ao lado da marca. No Word vai como tabela de verdade.
- **Comparar cenas**: os quadros lado a lado, com as células que mudaram
  em destaque (cor suave e um asterisco, para a impressão em preto e
  branco).
- **Ciclo do drama** (Início e relatório): figura em *SVG* (formato de
  desenho que o navegador entende e que fica nítido no PDF), convertida em
  PNG no Word, como nas outras ferramentas.

## Avisos (sempre dizendo o que fazer)
- Menos de 2 personagens, ou mais de 6.
- Personagem sem opção; opção que parece vaga.
- Posição incompleta (opção sem marca).
- Preferência ou dúvida faltando para conferir um dilema.
- Dilema confirmado sem saída escolhida.
- Apagar algo usado em outra etapa ou em outra cena → caixa de confirmação
  explicando o que será afetado.

## Relatório
Capa, sumário, um capítulo por etapa (com "Proposto por"), quadro de
opções e mapa de dilemas de cada cena, comparação de cenas, plano de ação,
pendências, glossário e referências em ABNT com link. Usa os nomes
técnicos do método. Sai mesmo com o estudo incompleto, em PDF e em Word.

## Testes
Um "robô" (o programa *Playwright*, que abre a página num navegador de
verdade e clica sozinho) confere cada critério de aceite da spec, como nas
outras ferramentas: abas livres, guarda automática, arquivo, quadro de
opções, acordo ou confronto, preferências, dúvidas, cada uma das seis
regras de dilema (com casos montados para disparar e para não disparar
cada uma), teorema fundamental, cenas e comparação, avisos, relatório em
PDF e Word (estilos e tabelas), Início enxuto, explicações por etapa,
ausência de travessões e de conexões externas. Um teste de ponta a ponta
preenche um caso novo do zero e guarda as telas e os relatórios.

## Etapas
- **A**: estrutura, Início, etapas 1, 2 e 3, glossário, relatório dessas
  partes, exemplo nas etapas 1 a 3.
- **B**: etapas 4 e 5 (posições, futuro ameaçado, quadro, preferências e
  dúvidas).
- **C**: etapas 6 e 7 (dilemas, saídas, cenas, comparação, plano), relatório
  completo em PDF e Word, exemplo completo e revisão final.
