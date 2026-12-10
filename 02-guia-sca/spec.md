# Spec: 02 · Guia da Escolha Estratégica (SCA)

**Status:** implementada na versão 1.0 (10/12/2026) · spec de 29/11/2026
(pontos em aberto decididos às 11h53; revisão para leigos e texto-base às 12h04)
**Pasta:** `/02-guia-sca/`

---

## 1. O que é

É uma ferramenta no navegador que conduz um grupo pela **Abordagem da Escolha Estratégica** (*Strategic Choice Approach*, SCA), de John Friend e Allen Hickling. A SCA é um método de PO soft para **decidir em situações com várias decisões interligadas e muita incerteza**, nas quais não dá para resolver tudo de uma vez.

O resultado final não é "a solução ótima". É um **pacote de compromissos**: o que decidir agora, o que investigar antes e o que deixar para depois.

## 2. Para quem

- **Facilitadores e analistas** que conduzem oficinas de decisão em grupo (gestão pública, cadeias produtivas, sustentabilidade, planejamento).
- **Estudantes de graduação e pós** que estão aprendendo métodos de estruturação de problemas.
- **Pesquisadores** que precisam documentar a aplicação do método num artigo ou relatório.
- Pensada para o **usuário mais leigo**: quem nunca ouviu falar da SCA deve conseguir usá-la sem ler o livro antes.

## 3. Por que

A SCA costuma ser feita em flip-chart, e o registro se perde depois da oficina. A parte que exige mais trabalho, que é listar as combinações viáveis de opções, é feita à mão e sujeita a erro. A ferramenta:

- gera os esquemas viáveis automaticamente;
- desenha o grafo de decisão;
- produz um relatório organizado e bem documentado, com os autores do método citados.

## 4. Princípio central: navegação livre

A SCA é **cíclica**: o grupo vai e volta entre os modos. Por isso:

- Os 4 modos (Moldar, Desenhar, Comparar, Escolher) ficam em **abas sempre visíveis**, e dá para entrar em qualquer uma a qualquer momento.
- **Não há etapa bloqueada.** O pacote de compromissos pode ser montado mesmo com o resto incompleto.
- Cada aba mostra um **status** (vazio / em andamento / preenchido), só como informação.
- Os botões "← anterior / Próximo →" existem como sugestão, mas não obrigam nada.
- O Início traz um aviso curto: *"A SCA não é um passo a passo. Volte a qualquer modo quando o grupo descobrir algo novo."*
- Quando algo muda num modo e afeta outro (por exemplo, uma área de decisão apagada que tinha opções), a ferramenta **avisa**, mas não apaga nada sem confirmação.

## 5. Amigável para leigos

As lições aprendidas no Guia SSM valem desde o começo:

1. **Cada modo tem um nome comum e uma pergunta-guia.** O nome técnico aparece menor, ao lado:

   | Na tela | Nome do método | Pergunta-guia |
   |---|---|---|
   | 1 · Quais decisões temos? | Moldar (*Shaping*) | "O que precisamos decidir, e o que está ligado a quê?" |
   | 2 · Quais caminhos são possíveis? | Desenhar (*Designing*) | "Que combinações de escolhas fazem sentido juntas?" |
   | 3 · Qual caminho parece melhor? | Comparar (*Comparing*) | "Como os caminhos se saem, e o que ainda não sabemos?" |
   | 4 · O que fazemos agora? | Escolher (*Choosing*) | "O que decidimos já, o que investigamos e o que fica para depois?" |

2. **Passos numerados dentro de cada modo**, cada um num bloco próprio, com espaço entre os campos.
3. **Perguntas em português comum.** O termo técnico vai num selo pequeno (ex.: a pergunta "Quais perguntas o grupo precisa responder?" leva o selo *área de decisão*).
4. **"Como fazer, na prática"** em cada passo: um exemplo curto tirado do caso de Vila Serena.
5. **"Saiba mais" recolhido** com a explicação técnica e o **erro comum** de cada passo (ex.: escrever uma área de decisão como solução ("construir ecoponto no centro") em vez de pergunta ("onde instalar o ecoponto?")).
6. **Não poluir a tela:** cada recurso aparece só quando faz sentido (ex.: a tabela de incompatibilidades só aparece quando há opções em pelo menos duas áreas ligadas; a sugestão de foco só aparece quando há 3 ou mais áreas).
7. **Mensagens de aviso explicam o que fazer**, e não só o que está errado (ex.: "Nenhum caminho viável. Experimente marcar algum par como 'duvidoso' em vez de 'incompatível', ou acrescente uma opção.").
8. **Glossário** acessível em todos os modos e também no relatório.
9. **Siglas explicadas na primeira vez que aparecem**: UE, UV, UR e AIDA.
10. **Tela inicial enxuta** (padrão de todas as ferramentas, desde 10/12/2026): só boas-vindas curtas, título do estudo e botão **"Começar pelo modo 1 →"**. Sem frase de efeito no cabeçalho. O exemplo de Vila Serena fica no botão **Carregar exemplo** do alto da página.
11. **"O que é esta etapa?" e "Explicação mais detalhada"** (padrão de todas as ferramentas): cada modo abre com uma caixa curta "O que é esta etapa?" (uma ou duas frases). Logo abaixo dela, um link **"Explicação mais detalhada"**, fechado por padrão, com quatro pontos: **Para que serve**, **Como fazer**, **um ponto próprio do modo** e **Cuidado** (o erro mais comum), com base em Friend e Hickling. Conteúdo previsto:

    | Modo | Ponto próprio | Cuidado (erro mais comum) |
    |---|---|---|
    | 1 · Moldar | Urgência, importância e ligações ajudam a escolher um foco pequeno (2 a 4 áreas); o método avança aos poucos, não resolve tudo de uma vez. | Escrever uma área de decisão como solução, em vez de pergunta; ou querer colocar todas as decisões no foco. |
    | 2 · Desenhar | Dentro de cada área, as opções se excluem: escolhe-se uma só. A AIDA monta os caminhos combinando uma opção de cada área. | Marcar como "não combina" o que é só indesejável (isso é assunto do modo 3); ou listar opções que podem acontecer juntas. |
    | 3 · Comparar | Os três tipos de incerteza (UE, UV, UR) e o que fazer com cada um. | Procurar uma nota final ou somar pontos; ou ignorar o que ainda não se sabe. |
    | 4 · Escolher | O pacote de compromissos mistura decidir agora, investigar, adiar e prever contingências: é um passo à frente, não um plano final. | Tentar decidir tudo agora, ou adiar tudo por medo da incerteza. |

12. **Nenhum travessão nos textos** (padrão de todas as ferramentas): usar vírgula, ponto, parênteses ou dois-pontos (nos títulos, como "Modo 1: Quais decisões temos?"). Em células vazias de tabelas, usar "-".

## 6. Autoria e texto-base do método

O usuário deve saber, desde a primeira tela, **quem propôs o método e onde está o texto original**:

- **Faixa de autoria** (dentro do bloco fechado "O que é a SCA?" do Início): *"Método proposto por John Friend e Neil Jessop (1969) e desenvolvido por John Friend e Allen Hickling (1987). A técnica central, AIDA, vem do artigo de John Luckman (1967)."*
- **Bloco "Autores e textos originais do método"** no Início, fechado até o usuário clicar, com uma frase sobre o que cada obra trouxe:
  - **Artigo original (base):** LUCKMAN, J. An approach to the management of design. *Operational Research Quarterly*, v. 18, n. 4, p. 345-358, 1967. DOI: 10.1057/jors.1967.68. Aqui nasce a AIDA (Análise de Áreas de Decisão Interligadas): áreas de decisão, opções, incompatibilidades e esquemas viáveis.
  - **Livro fundador:** FRIEND, J. K.; JESSOP, W. N. *Local government and strategic choice*. London: Tavistock, 1969. Apresenta a escolha estratégica e os três tipos de incerteza (UE, UV, UR).
  - **Livro de referência:** FRIEND, J.; HICKLING, A. *Planning under pressure: the strategic choice approach*. Oxford: Pergamon, 1987 (3. ed. Elsevier, 2005). Apresenta os 4 modos e o pacote de compromissos.
  - **Síntese:** FRIEND, J. The strategic choice approach. In: ROSENHEAD, J.; MINGERS, J. (ed.). *Rational analysis for a problematic world revisited*. Chichester: Wiley, 2001.
- **Links clicáveis:** o artigo de Luckman abre pelo DOI. As obras sem versão digital oficial abrem uma busca no Google Acadêmico. Os links só abrem ao clicar, sem nenhuma conexão automática.
- **No relatório:** a linha "Proposto por" em cada capítulo, e referências em ABNT com link.
- As referências serão **conferidas** (ano, páginas, DOI) durante a implementação.

## 7. O que a ferramenta faz

### 7.0 Início
- **Aberto:** só o cartão de boas-vindas: "Bem-vindo ao Guia SCA", uma frase ("Um passo a passo para aplicar a Escolha Estratégica, método de John Friend e colaboradores."), o campo **Título do estudo** e o botão **"Começar pelo modo 1 →"**.
- **Fechados, abrem com um clique:** "O que é a SCA?" (explicação curta, figura dos 4 modos em ciclo e faixa de autoria), "Como usar", "Autores e textos originais do método" e "Glossário".
- Botões: **Carregar exemplo**, **Resetar**, **Salvar arquivo**, **Abrir arquivo**, **Apagar dados deste navegador**.
- Título do estudo e nome do autor (o nome é opcional e fica fora da guarda automática, como no SSM).

### 7.1 Quais decisões temos? (Moldar)
1. **Perguntas a responder** (*área de decisão*): cada uma tem um rótulo curto (ex.: LOCAL), a pergunta completa (ex.: "Onde instalar o ecoponto?") e três marcações opcionais: *é urgente?*, *é importante?* e *depende só de nós?*
2. **O que está ligado a quê** (*ligações*): para cada pergunta, botões para marcar com quais outras ela se relaciona, ou seja, quando escolher uma interfere na escolha da outra.
3. **Mapa das decisões** (*grafo de decisão*), desenhado automaticamente: círculos para as perguntas e linhas para as ligações. As urgentes e importantes ganham destaque.
4. **Por onde começar** (*foco do problema*): o grupo escolhe de 2 a 4 perguntas para trabalhar agora, como recomendam os autores. A ferramenta sugere um foco (urgentes, importantes, mais ligadas) e avisa se ele tiver mais de 4 perguntas ou perguntas desligadas entre si.

### 7.2 Quais caminhos são possíveis? (Desenhar, a AIDA)
1. **Respostas possíveis** (*opções*) para cada pergunta do foco, de 2 a 5 por pergunta.
2. **O que não combina** (*incompatibilidades*): uma tabela com os pares de respostas de perguntas ligadas, em que cada par é marcado como *combina*, *não combina* ou *talvez*.
3. **Caminhos possíveis** (*esquemas viáveis*), gerados automaticamente: todas as combinações (uma resposta por pergunta) sem nenhum par que "não combina". Os caminhos com um par "talvez" aparecem marcados com "?".
4. Contagem: *"X combinações no total → Y possíveis (Z com dúvida)"*.
5. Se não sobrar nenhum caminho possível, um aviso explica o que fazer.

### 7.3 Qual caminho parece melhor? (Comparar)
1. **O que importa para o grupo** (*áreas de comparação*), como custo, impacto social e prazo.
2. **Caminhos finalistas** (*lista curta*): de 2 a 5.
3. **Avaliação**: para cada critério, cada finalista recebe uma nota numa escala verbal de **5 pontos** (muito ruim / ruim / regular / bom / muito bom), com espaço para comentário, sem pesos nem soma.
4. **Frente a frente**: para dois caminhos, qual é melhor em cada critério e com que confiança (certeza / alguma dúvida / muita dúvida).
5. **O que ainda não sabemos** (*incertezas*), em três tipos explicados em português comum:
   - **UE: "falta informação"** (sobre o ambiente: fatos, dados, previsões) → sugestão: pesquisar ou levantar dados;
   - **UV: "falta clareza sobre prioridades"** (sobre valores: objetivos, política) → sugestão: consultar quem decide ou os afetados;
   - **UR: "depende de outras decisões"** (de outros setores, ou futuras) → sugestão: conversar e coordenar com os outros decisores.
   Cada incerteza tem descrição, pergunta relacionada e importância (alta / média / baixa).

### 7.4 O que fazemos agora? (Escolher)
1. **Pacote de compromissos**: uma tabela com uma linha por pergunta e quatro colunas, no formato de Friend e Hickling:
   - **Decidir agora** (*ações*);
   - **Investigar antes** (*explorações*): pode puxar as incertezas do modo 3 com um botão;
   - **Deixar para depois** (*decisões adiadas*): com a data para revisitar;
   - **Se algo der errado** (*planos de contingência*).
2. Cada item tem responsável **por papel**, não por nome (LGPD), e prazo.
3. **Resumo**: quantas perguntas têm decisão agora, quantas ficaram para depois e quantas incertezas altas seguem sem investigação.

### 7.5 Relatório em PDF e em Word
- Dois botões: **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"**, como no SSM e no CSH (ver `PADROES.md`, item 4). O Word usa o gerador de `_comum/gerador-word.js`: títulos com Título 1 e Título 2, tabelas de verdade, figuras como imagens e legendas com o estilo Legenda.
- Capa, sumário, um capítulo por modo, figuras e tabelas numeradas, pendências, glossário e referências em ABNT (com "Proposto por" em cada capítulo).
- Usa os **nomes técnicos** do método (área de decisão, esquema viável, UE/UV/UR), como no relatório do SSM, com o glossário no final.
- Mostra **o estado atual** do estudo. O que estiver vazio aparece como pendência, sem impedir a geração.

### 7.6 Exemplo fictício
**Município fictício de Vila Serena: implantação de coleta seletiva.**
- Perguntas: LOCAL do ecoponto, MODELO de coleta (porta a porta / pontos de entrega), PARCERIA (cooperativa fictícia / empresa / prefeitura sozinha), PRAZO, FINANCIAMENTO.
- Foco em 3 perguntas, com incompatibilidades, cerca de 6 caminhos possíveis, 3 critérios, incertezas dos 3 tipos e pacote de compromissos completo.
- Só nomes e dados inventados.

## 8. Critérios de aceite

1. Os 4 modos abrem a qualquer momento, sem bloqueio, inclusive com o estudo vazio.
2. É possível cadastrar, editar e apagar perguntas (áreas de decisão), e ligá-las entre si.
3. O mapa das decisões se redesenha a cada mudança e destaca as perguntas urgentes e importantes.
4. A ferramenta sugere um foco e avisa quando ele tem mais de 4 perguntas ou perguntas desligadas.
5. Os caminhos possíveis são exatamente as combinações sem par incompatível (conferido por testes automáticos, inclusive no caso de zero viáveis).
6. Pares "talvez" geram caminhos marcados com "?", sem excluí-los.
7. A comparação usa escala verbal de 5 pontos, sem soma nem pesos, e permite o frente a frente.
8. Cada incerteza tem tipo UE/UV/UR e uma sugestão de investigação coerente com o tipo.
9. O pacote de compromissos tem as 4 colunas e aceita as incertezas.
10. Apagar algo usado em outro modo gera aviso e confirmação.
11. O PDF e o Word saem com o estudo completo ou incompleto e listam as pendências. O Word abre no Word, no LibreOffice e no Google Docs, com tabelas de verdade e figuras como imagens.
12. A guarda é automática no navegador, e dá para salvar e abrir o estudo em arquivo.
13. É um único arquivo HTML, que funciona sem internet e em navegadores a partir de 2017 (como no SSM).
14. Nenhum dado sai do navegador: sem rastreadores, sem bibliotecas externas que enviem dados.
15. O exemplo preenche os 4 modos.
16. Toda a interface está em português.
17. **Para leigos:** cada modo tem nome comum e pergunta-guia; cada passo tem pergunta em português comum, selo com o termo técnico, "Como fazer, na prática" e "Saiba mais" recolhido; as siglas são explicadas na primeira aparição; os avisos dizem o que fazer.
18. **Autoria:** a faixa e o bloco "Autores e textos originais" aparecem no Início (fechados, abrem com um clique), com o artigo de Luckman (1967) indicado como texto-base da AIDA e acessível pelo DOI; o relatório traz "Proposto por" e as referências completas.

19. **Tela inicial enxuta:** o Início mostra aberto só boas-vindas, título do estudo e "Começar"; os demais blocos ficam fechados (conferido por teste).
20. **Explicação por etapa:** cada um dos 4 modos tem "O que é esta etapa?" e o link "Explicação mais detalhada", fechado, com Para que serve, Como fazer, ponto próprio e Cuidado (conferido por teste).
21. **Sem travessões:** o arquivo não contém os caracteres "—" nem "–" (conferido por teste).

## 9. Desenvolvimento por etapas

| Etapa | Conteúdo |
|---|---|
| **A** | Estrutura (abas livres, guarda automática, arquivo), Início (com autoria e texto-base), modos 1 e 2 (com geração automática dos caminhos), glossário e relatório dessas partes. Ao final da Etapa A, a AIDA já pode ser usada sozinha. |
| **B** | Modo 3: critérios, finalistas, avaliação, frente a frente e incertezas. |
| **C** | Modo 4 (pacote de compromissos), relatório completo, revisão final e `/registro` para o INPI. |

## 10. Fora desta versão (anotado para a v2)

- Mapa das decisões arrastável à mão (na v1 ele é automático).
- Pesos numéricos ou soma de notas na comparação.
- Árvore de esquemas, como desenhada no livro (na v1 é uma tabela).
- Análise de robustez (quais decisões de agora mantêm mais caminhos abertos).
- Histórico de ciclos ("versão 1, 2, 3 do foco").
- Uso simultâneo por várias pessoas.

## 11. Privacidade (LGPD)

- Nada é coletado, enviado ou armazenado fora do navegador do usuário.
- A guarda automática fica só no navegador da pessoa e pode ser apagada com um botão.
- Responsáveis são registrados por papel ("Secretaria de Meio Ambiente"), não por nome. O README traz essa orientação.
- O exemplo e os testes usam apenas dados fictícios.

## 12. Decisões do professor

- **11h53:** exemplo de Vila Serena (coleta seletiva) ✔; foco com no máximo 4 áreas, como recomendam os autores ✔; escala de comparação de 5 pontos ✔.
- **12h04:** a ferramenta deve ser amigável para leigos e indicar o artigo original (base) → seções 5 e 6 e critérios 17 e 18 acrescentados.
- **10/12/2026:** os padrões aplicados ao Guia SSM (2.2) e ao Guia CSH (1.1) passam a valer para todas as ferramentas: tela inicial enxuta, "O que é esta etapa?" com "Explicação mais detalhada" e nenhum travessão → itens 10 a 12 da seção 5, seções 6 e 7.0 e critérios 19 a 21.
