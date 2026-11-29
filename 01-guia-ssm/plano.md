# Plano — Guia SSM (v2)

## Em uma frase
Continua sendo um único arquivo `index.html`. Agora ele tem um menu com
os estágios da SSM, guarda o trabalho sozinho no seu navegador e monta
um relatório pronto para virar PDF.

## Tela
- **Cabeçalho**: título e botões (Novo, Abrir arquivo, Salvar arquivo,
  Carregar exemplo, Apagar dados deste navegador).
- **Menu lateral**: Início, estágios 1 a 7 e Relatório. Ao lado de cada
  estágio, uma bolinha: cinza (vazio), amarela (em andamento) ou verde
  (completo). Os estágios 4 a 7 aparecem como "em breve" até as etapas B e C.
- **Área principal**: o estágio escolhido, sempre com explicação,
  perguntas-guia, exemplo e erro comum (o padrão da v1).

## Guarda automática (o que é e como funciona)
O navegador tem um pequeno "armário" para cada página, chamado
*armazenamento local* (*localStorage*): um espaço que só existe naquele
computador e naquele navegador, sem envio pela internet. A cada
alteração, a ferramenta guarda ali uma cópia do trabalho. Ao reabrir a
página, ela lê a cópia e devolve tudo.
- O **nome do autor nunca vai para esse armário**: fica só na memória
  da página e vai para o relatório e para o arquivo salvo.
- O botão **Apagar dados deste navegador** esvazia o armário.

## Figura rica
Você escolhe uma imagem (foto ou desenho). A ferramenta reduz o tamanho
dela (para caber no armário e no arquivo) e a guarda junto com o trabalho.

## Relatório
Na página "Relatório", você preenche autor (opcional), instituição e
versão. A ferramenta monta o documento: capa, sumário, um capítulo por
estágio (com explicação e conteúdo), figuras e tabelas numeradas,
quadro de pendências, glossário e referências. O botão
"Imprimir / Salvar em PDF" usa a impressão do navegador; uma folha de
estilo especial esconde o resto da tela e formata em A4.

## Testes
O mesmo robô da v1, agora conferindo também: guarda automática,
apagar dados, nome fora do armário, imagem salva e reaberta, e o
relatório com todas as partes.
