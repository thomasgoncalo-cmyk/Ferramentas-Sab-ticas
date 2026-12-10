# Padrões para todas as ferramentas

Valem para o Guia SSM, o Guia CSH, o Guia SCA, o Guia VFT e todas as próximas
ferramentas. Definidos pelo professor Thomas em 10/12/2026.

## 1. Tela inicial enxuta
- Aberto, só o cartão de boas-vindas: "Bem-vindo ao Guia ...", uma frase
  dizendo o método e o autor, o campo **Título do estudo** e o botão
  **"Começar pelo ... 1 →"**.
- Sem frase de efeito no cabeçalho (só o nome da ferramenta e os botões).
- Fechados, abrindo com um clique: **"O que é o método?"** (explicação,
  figura e faixa de autoria), **"Como usar"**, **"Autores e textos
  originais do método"** e **"Glossário"**.
- O exemplo fictício fica no botão **Carregar exemplo** do alto da página.

## 2. Explicação em cada etapa
- Cada etapa (estágio, passo ou modo) abre com a caixa curta
  **"O que é esta etapa?"** (uma ou duas frases).
- Logo abaixo dela, o link **"Explicação mais detalhada"**, fechado por
  padrão, com quatro pontos:
  1. **Para que serve**;
  2. **Como fazer**;
  3. **um ponto próprio da etapa** (um conceito ou cuidado que só existe ali);
  4. **Cuidado**: o erro mais comum, com base na obra original do método.

## 3. Nenhum travessão
- Nada de "—" nem "–" nos textos do app, do relatório e do README.
- Nas frases: vírgula, ponto ou parênteses.
- Nos títulos: dois-pontos (ex.: "Passo 4: Os modos coincidem?").
- Em células vazias de tabelas: "-".
- Um teste automático confere que o arquivo não tem esses caracteres.

## 4. Relatório em PDF e em Word
- Na página do relatório, dois botões lado a lado:
  **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"**.
- O Word é o mesmo relatório, editável, para copiar para artigos,
  dissertações e teses:
  - títulos dos capítulos com o estilo **Título 1** e das seções com
    **Título 2** (o Word monta o sumário automático e o painel de navegação);
  - tabelas como **tabelas de verdade** (com cabeçalho que se repete
    quando a tabela passa de uma página para outra);
  - figuras (figura rica, modelos, mapas) como **imagens PNG** em boa
    resolução;
  - "Tabela N:" e "Figura N:" com o estilo **Legenda**;
  - página A4 com margens da ABNT (3 cm em cima e à esquerda, 2 cm embaixo
    e à direita), Times New Roman 12, espaço 1,5, número da página no
    rodapé (sem número na capa), idioma português do Brasil.
- Tudo é feito no navegador, sem internet e sem enviar nada a servidor.
- Como fazer numa ferramenta nova: copiar o bloco de
  `_comum/gerador-word.js` para dentro do `index.html` (num `<script>`
  próprio) e chamar `GeradorWord.baixar(relatorio, nome, titulo)` no botão.
  O gerador lê a prévia do relatório, então basta seguir as mesmas classes
  do SSM e do CSH (`capa`, `sumario`, `quebra`, `titulo-tab`,
  `legenda-fig`, `explicacao`, `ref`, `rodape-rel`).
- Teste automático: baixar o .docx e conferir os estilos, o número de
  tabelas e de imagens.

## 5. Sempre
- Textos em português, em linguagem simples, pensando no usuário mais leigo.
- Toda versão nova vai para o GitHub.
