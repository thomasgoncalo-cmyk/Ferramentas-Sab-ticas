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
- No alto, acima do nome do guia, o link **"← Todos os guias"** volta à tela
  inicial da suíte. Ele guarda o estudo antes de sair e avisa se não
  conseguir guardar. Copiar de um guia pronto as três partes: o estilo
  `header .voltar`, o link `id="btnTodosGuias"` (primeiro item do
  `<header>`) e o trecho `$("btnTodosGuias")` do programa. O teste da tela
  inicial confere se o link existe e se nada se perde.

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

## 6. Tela inicial da suíte: como incluir um guia novo
A página `index.html` da raiz lista todos os guias prontos. Todo guia novo
entra nela no mesmo envio em que fica pronto (antes disso, não aparece).
1. Na pasta do guia (`NN-guia-nome/`), ter o `index.html` e o
   `relatorio-exemplo.pdf`.
2. No `index.html` da raiz, copiar um bloco da lista `GUIAS`, colar no fim e
   trocar os textos:
   - `pasta`, `nome` (igual ao começo do título da página do guia) e `cor`
     (a cor `--primaria` do guia);
   - `metodo`: nome do método em português e autores;
   - `serve`: uma frase que completa "Para que serve:";
   - `quando`: a situação de quem deve escolher este guia e não outro,
     completando "Use quando:" (começa com minúscula);
   - `exemplo`: o que a imagem mostra, completando "Exemplo de resultado:"
     (começa com minúscula);
   - `topo: true`, só se a imagem for alta (mostra a parte de cima).
3. Gerar a imagem: acrescentar uma linha em `RECEITAS`, no arquivo
   `inicio/gerar_imagens.py`, e rodar
   `python inicio/gerar_imagens.py NN-guia-nome`. Escolher o **resultado mais
   típico** do método no "Carregar exemplo" (mapa, quadro ou tabela), e não a
   figura que explica o método. A imagem vai para `inicio/imagens/`.
4. Rodar `python inicio/testes/teste_inicio.py`. Ele falha se algum guia do
   repositório estiver fora da lista, sem imagem ou sem relatório.
5. Incluir a linha do guia na tabela do `README.md`.

## 7. Depois de mudar qualquer guia ou a tela inicial
1. Rodar os testes do guia que mudou.
2. Rodar `python inicio/montar_pacote.py`, que refaz o pacote para baixar
   (`baixar/ferramentas-sabaticas.zip`).
3. Rodar `python inicio/testes/teste_padrao.py`. Ele abre os guias de dentro do
   pacote e confere o padrão em todas as etapas: a caixa "O que é esta
   etapa?", a explicação fechada, os botões, os travessões e se tudo cabe na
   tela do computador, do tablet e do celular. Falha também se o pacote
   estiver desatualizado.
