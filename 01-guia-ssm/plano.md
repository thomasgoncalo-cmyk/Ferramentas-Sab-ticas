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

## Etapa B (29/11/2026) — estágios 4 e 5

### Estágio 4 — Modelos conceituais (em 5 passos)
1. Escolher a definição-raiz (uma perspectiva do Estágio 3 = um modelo).
2. Listar as atividades (cada uma com um verbo) e marcar, em botões
   numerados, de quais outras ela "depende".
3. Subsistema de monitoramento e controle: três atividades já prontas
   (M1 definir critérios 3E, M2 monitorar, M3 agir para corrigir),
   editáveis, mostrando os 3E do Estágio 3.
4. Diagrama desenhado sozinho: bolhas em camadas (cada atividade fica
   abaixo das que ela depende), setas longas em curva pela lateral,
   caixa do subsistema operacional e caixa de monitoramento.
5. Observações (opcional).
Avisos didáticos: menos de 5 ou mais de 9 atividades (regra "7 ± 2"),
atividade sem texto, sem dependências, atividade solta, dependência
circular.

### Estágio 5 — Comparação (em 3 passos)
1. Escolher a perspectiva (mostra a definição-raiz e o diagrama).
2. Um cartão por atividade do modelo (e um para o monitoramento):
   existe no mundo real? (sim / em parte / não / não sei), como é feita,
   quem faz (papel), como é avaliada, comentários e ideias de mudança.
   As respostas ficam presas à atividade, não à sua posição: editar o
   texto no Estágio 4 não apaga a comparação.
3. Resumo: contagem das respostas e lista de "candidatas a mudança"
   (atividades que não existem ou existem em parte), que alimentará o
   Estágio 6.

### Decisões
- Um modelo por definição-raiz (padrão de Checkland).
- Monitoramento e controle criado automaticamente, editável.
- Relatório: capítulos 5 (modelos, com figura e tabela por perspectiva)
  e 6 (comparação, com tabela por perspectiva); autoria indicada
  (Checkland 1981; Checkland e Scholes 1990; Miller 1956 para "7 ± 2").
