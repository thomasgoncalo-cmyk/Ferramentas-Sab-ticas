# Guia VFT: Pensamento Focado em Valores

Ferramenta que guia uma pessoa ou um grupo pelo Pensamento Focado em
Valores (*Value-Focused Thinking*, VFT), de Ralph L. Keeney, e gera um
relatório organizado e bem documentado, pronto para salvar em PDF ou
baixar em Word (.docx).

A ideia do método é pensar **primeiro no que importa** (os valores) e só
depois nas alternativas, que são **criadas a partir dos valores**. O
resultado é um mapa claro do que se quer (objetivos fundamentais, objetivos
meios e medidas), alternativas melhores do que as iniciais e novas
oportunidades de decisão.

Versão: 1.3 (25/12/2026): telas ajustadas ao celular.
A 1.2 é de 21/12/2026: botão "Todos os guias", para voltar à tela inicial. A 1.1 é de 21/12/2026.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pela
   etapa 1**. Para ver antes um estudo fictício já preenchido (a evasão no
   curso de Engenharia de Produção da Faculdade Serra Azul), use **Carregar
   exemplo** no alto da página. O que é o VFT, como usar, autores e
   glossário ficam em blocos fechados que abrem com um clique.
3. As 7 etapas ficam no menu à esquerda e **podem ser abertas a qualquer
   momento**. A bolinha indica a situação: cinza (vazio), amarela (em
   andamento), verde (preenchido).
   - **Etapa 1: Qual é a decisão?** Problema ou oportunidade de decisão, a
     decisão escrita de forma ampla (contexto de decisão), quem decide,
     quem é afetado e os objetivos estratégicos.
   - **Etapa 2: O que importa para nós?** A lista livre de valores, as
     **dez perguntas de Keeney** para lembrar mais valores e a passagem de
     cada valor para um objetivo ("verbo + o quê"), com aviso quando a frase
     parece uma alternativa ou um limite.
   - **Etapa 3: É um fim ou um meio?** O **teste do por quê** separa os
     objetivos fundamentais dos objetivos meios; o teste do como acrescenta
     meios. A ferramenta não deixa ligar objetivos em círculo.
   - **Etapa 4: Como os objetivos se ligam?** Objetivo geral, hierarquia de
     objetivos fundamentais e rede meios-fins, **desenhadas pela
     ferramenta**, e a lista das nove propriedades de um bom conjunto de
     objetivos.
   - **Etapa 5: Como saber se estamos indo bem?** Uma medida (atributo)
     para cada objetivo da ponta: natural, construída (com níveis
     descritos) ou indireta, com o pior e o melhor nível plausível.
   - **Etapa 6: Que alternativas os valores sugerem?** As alternativas que
     já estavam na mesa, ideias a partir de cada objetivo, combinação de
     ideias, a lista final (2 a 7) e as **oportunidades de decisão**.
   - **Etapa 7: Como as alternativas se saem?** A **tabela de
     consequências** em palavras (de muito ruim a muito bom, sem pesos nem
     soma), com os objetivos da ponta e os de cima da hierarquia (estes com
     uma avaliação geral), como melhorar cada alternativa e a conclusão do
     grupo.
4. Na página **Relatório**, preencha autor (opcional), instituição e versão,
   confira a prévia e clique em **Imprimir / Salvar em PDF** ou em
   **Baixar em Word (.docx)**.

Cada etapa começa com a caixa **O que é esta etapa?** e, logo abaixo, o link
**Explicação mais detalhada** (fechado), com para que serve, como fazer, um
ponto próprio da etapa e o erro mais comum, com base em Keeney. Cada passo
tem **Como fazer, na prática** (exemplo da Serra Azul) e **Saiba mais**. O
arquivo `relatorio-exemplo.pdf` mostra o relatório gerado com o exemplo.

## Guardar o trabalho
- **Automático**: o estudo é guardado sozinho no próprio navegador
  (armazenamento local), só naquele computador. Ao reabrir a página, ele volta.
- **Salvar arquivo**: baixa um arquivo `.vft.json` com todo o estudo.
  **Abrir arquivo** recupera o estudo.
- **Apagar dados deste navegador**: remove a cópia automática.

## Privacidade
- A ferramenta **não coleta e não envia** nenhum dado. A página não faz
  nenhuma conexão com a internet; os links das referências só abrem quando
  você clica.
- O estudo fica guardado **apenas no navegador do seu computador**.
- O **nome do autor** é opcional e **nunca** entra na guarda automática.
- Não há rastreadores, analytics, cookies ou bibliotecas externas.
- Decisores e afetados são registrados **por papel ou setor** ("Coordenação
  do curso"), nunca pelo nome de pessoas (LGPD).
- O exemplo e os testes usam somente dados fictícios.

## Ficha técnica
- Linguagem: HTML, CSS e JavaScript (arquivo único, sem dependências).
  O relatório em Word usa o gerador de `_comum/gerador-word.js`.
- Testes (com navegador automatizado):
  - `testes/teste_vft.py`: 92 verificações dos critérios de aceite da spec
    (etapas livres, dez perguntas, teste do por quê com bloqueio de
    círculos, figuras, medidas, alternativas, tabela de consequências,
    avisos, arquivo, relatório em PDF e Word, tela inicial enxuta,
    explicações por etapa, ausência de travessões e de conexões externas).
  - `testes/teste_ponta_a_ponta.py`: preenche do zero, pela tela, um caso
    fictício novo (cooperativa de castanha de caju), passa pelas 7 etapas e
    gera o PDF e o Word (18 verificações).

## Referências
- KEENEY, R. L. *Value-focused thinking: a path to creative
  decisionmaking*. Cambridge, MA: Harvard University Press, 1992.
  **(livro de referência do método)**
- KEENEY, R. L.; RAIFFA, H. *Decisions with multiple objectives:
  preferences and value tradeoffs*. New York: Wiley, 1976.
- KEENEY, R. L. Creativity in decision making with value-focused thinking.
  *Sloan Management Review*, v. 35, n. 4, p. 33-41, 1994.
- KEENEY, R. L. Value-focused thinking: identifying decision opportunities
  and creating alternatives. *European Journal of Operational Research*,
  v. 92, n. 3, p. 537-549, 1996. DOI: 10.1016/0377-2217(96)00004-5.
- KEENEY, R. L.; GREGORY, R. S. Selecting attributes to measure the
  achievement of objectives. *Operations Research*, v. 53, n. 1, p. 1-11,
  2005. DOI: 10.1287/opre.1040.0158.
- BOND, S. D.; CARLSON, K. A.; KEENEY, R. L. Generating objectives: can
  decision makers articulate what they want? *Management Science*, v. 54,
  n. 1, p. 56-70, 2008. DOI: 10.1287/mnsc.1070.0754.
