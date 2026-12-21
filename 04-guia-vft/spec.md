# Spec: 04 · Guia do Pensamento Focado em Valores (VFT)

**Status:** implementada na versão 1.1 (21/12/2026) · spec de 10/12/2026, revista em 21/12/2026
**Pasta:** `/04-guia-vft/`

---

## 1. O que é

É uma ferramenta no navegador que conduz uma pessoa ou um grupo pelo **Pensamento Focado em Valores** (*Value-Focused Thinking*, VFT), de Ralph L. Keeney (1992).

A ideia central de Keeney é simples e vira a ordem habitual de cabeça para baixo. Normalmente olhamos primeiro para as alternativas que já estão na mesa e só depois perguntamos o que queremos (o autor chama isso de *pensamento focado em alternativas*). No VFT, **primeiro se pergunta o que importa** (os valores), e só depois, **a partir dos valores**, se criam e se avaliam as alternativas. Os valores também ajudam a **enxergar oportunidades de decisão** que ninguém tinha percebido.

O resultado final não é "a escolha ótima". É um **mapa claro do que se quer** (objetivos fundamentais organizados, objetivos meios ligados a eles e uma forma de medir cada um) e um **conjunto de alternativas melhores** do que as que existiam no começo.

## 2. Para quem

- **Facilitadores, analistas e gestores** que precisam estruturar uma decisão antes de escolher (gestão pública, cooperativas, empresas, sustentabilidade, planejamento).
- **Estudantes de graduação e pós** que estão aprendendo métodos de estruturação de problemas e apoio multicritério à decisão.
- **Pesquisadores** que precisam documentar a aplicação do método num artigo, dissertação ou tese.
- Pensada para o **usuário mais leigo**: quem nunca leu Keeney deve conseguir usar a ferramenta sem ler o livro antes.

## 3. Por que

O VFT costuma ser feito em entrevistas, post-its e quadro branco. As listas de valores se perdem, a separação entre "fim" e "meio" fica confusa, e a ligação entre objetivos, medidas e alternativas não é registrada. A ferramenta:

- guia o grupo com as **perguntas que Keeney propõe** para fazer os valores aparecerem;
- ajuda a **separar fins de meios** com a pergunta "Por que isso é importante?";
- **desenha** a hierarquia de objetivos fundamentais e a rede de objetivos meios;
- **sugere alternativas** a partir de cada objetivo, e não o contrário;
- produz um **relatório organizado e bem documentado**, em PDF e em Word, com os autores do método citados.

## 4. Princípio central: navegação livre

O VFT é **iterativo**: ao criar alternativas, o grupo costuma descobrir um valor esquecido; ao definir uma medida, percebe que um objetivo estava mal escrito. Por isso, como no Guia SCA:

- As 7 etapas ficam em **abas sempre visíveis**, e dá para entrar em qualquer uma a qualquer momento.
- **Não há etapa bloqueada.** O relatório sai mesmo com etapas vazias.
- Cada aba mostra um **status** (vazio / em andamento / preenchido), só como informação.
- Os botões "← anterior / Próximo →" existem como sugestão, mas não obrigam nada.
- O Início traz um aviso curto: *"Volte a qualquer etapa quando o grupo descobrir algo novo. Isso faz parte do método."*
- Quando algo muda numa etapa e afeta outra (por exemplo, apagar um objetivo que tem medida ou que gerou alternativas), a ferramenta **avisa** e só apaga com confirmação.

## 5. Amigável para leigos

As lições do Guia SSM, do Guia CSH e do Guia SCA valem desde o começo:

1. **Cada etapa tem um nome comum e uma pergunta-guia.** O nome técnico aparece menor, ao lado:

   | Na tela | Nome do método | Pergunta-guia |
   |---|---|---|
   | 1 · Qual é a decisão? | Contexto de decisão (*decision context*) | "O que vamos decidir, quem decide e por que agora?" |
   | 2 · O que importa para nós? | Identificar valores (*identifying values*) | "O que queremos alcançar, evitar ou proteger?" |
   | 3 · É um fim ou um meio? | Objetivos fundamentais e objetivos meios | "Isso importa por si só, ou só porque ajuda a alcançar outra coisa?" |
   | 4 · Como os objetivos se ligam? | Hierarquia de objetivos fundamentais e rede meios-fins | "O que cada objetivo quer dizer, e o que ajuda a alcançá-lo?" |
   | 5 · Como saber se estamos indo bem? | Atributos (*attributes*) | "Que medida mostra o quanto cada objetivo foi alcançado?" |
   | 6 · Que alternativas os valores sugerem? | Criar alternativas (*creating alternatives*) | "O que poderíamos fazer para ir melhor em cada objetivo?" |
   | 7 · Como as alternativas se saem? | Consequências (*consequence table*) | "Como cada alternativa se sai em cada objetivo fundamental?" |

2. **Passos numerados dentro de cada etapa**, cada um num bloco próprio, com espaço entre os campos.
3. **Perguntas em português comum.** O termo técnico vai num selo pequeno (ex.: a pergunta "Isso importa por si só?" leva o selo *objetivo fundamental*).
4. **"Como fazer, na prática"** em cada passo: um exemplo curto tirado do caso fictício (seção 7.8).
5. **"Saiba mais" recolhido** com a explicação técnica e o erro comum de cada passo.
6. **Não poluir a tela:** cada recurso aparece só quando faz sentido (ex.: a rede meios-fins só aparece quando há pelo menos um objetivo meio; a tabela de consequências só aparece quando há alternativas e objetivos fundamentais).
7. **Mensagens de aviso explicam o que fazer**, e não só o que está errado (ex.: "Este objetivo parece uma alternativa ('comprar um ônibus'). Pergunte: por que isso é importante? A resposta costuma ser o objetivo.").
8. **Glossário** acessível em todas as etapas e também no relatório.
9. **Siglas explicadas na primeira vez que aparecem**: VFT e "teste do por quê" (*WITI test*, de *Why Is That Important?*).
10. **Tela inicial enxuta** (padrão de todas as ferramentas): só boas-vindas curtas, título do estudo e botão **"Começar pela etapa 1 →"**. Sem frase de efeito no cabeçalho. O exemplo fica no botão **Carregar exemplo** do alto da página.
11. **"O que é esta etapa?" e "Explicação mais detalhada"** (padrão de todas as ferramentas): cada etapa abre com uma caixa curta "O que é esta etapa?" (uma ou duas frases). Logo abaixo, o link **"Explicação mais detalhada"**, fechado por padrão, com quatro pontos: **Para que serve**, **Como fazer**, **um ponto próprio da etapa** e **Cuidado** (o erro mais comum), com base em Keeney. Conteúdo previsto:

    | Etapa | Ponto próprio | Cuidado (erro mais comum) |
    |---|---|---|
    | 1 · Contexto | Diferença entre **problema de decisão** (algo aconteceu e é preciso reagir) e **oportunidade de decisão** (o grupo escolhe agir porque os valores pedem). Os **objetivos estratégicos** da organização servem de pano de fundo. | Definir o contexto estreito demais ("qual ônibus comprar?") e fechar a porta para alternativas melhores; ou largo demais, sem dono nem prazo. |
    | 2 · Valores | As dez perguntas de Keeney para fazer os valores aparecerem (lista de desejos, alternativas, problemas, consequências, metas e limites, outros pontos de vista, objetivos estratégicos, objetivos genéricos, estruturar, quantificar). Cada valor vira um **objetivo** no formato "verbo + o quê" (ex.: "reduzir o custo do transporte"). | Parar cedo demais: estudos com o próprio Keeney mostram que as pessoas, sozinhas, esquecem quase metade dos objetivos que depois reconhecem como importantes (Bond, Carlson e Keeney, 2008). |
    | 3 · Fins e meios | O **teste do por quê**: perguntar "Por que isso é importante?" sobe de um meio para um fim; quando a resposta é "porque sim, isso importa por si só", chegou-se a um objetivo fundamental. Perguntar "Como alcançar isso?" desce para os meios. | Tratar meios como fins (ex.: "aumentar o número de monitorias" no lugar de "aumentar o aprendizado"), o que leva a avaliar as alternativas pelo que elas fazem, e não pelo que elas causam. |
    | 4 · Hierarquia e rede | A **hierarquia** (só fins) responde "o que você quer dizer com isso?" e detalha cada objetivo; a **rede meios-fins** responde "como alcançar isso?" e pode ter setas cruzadas. As duas são figuras diferentes. As propriedades de um bom conjunto de fundamentais: essencial, controlável, completo, mensurável, operacional, decomponível, sem repetição, conciso e compreensível. | Misturar meios dentro da hierarquia de fins, ou contar o mesmo valor duas vezes (ex.: "reduzir custo" e "reduzir gasto com combustível" como fins separados). |
    | 5 · Atributos | Três tipos de medida: **natural** (já existe, como "reais por ano"), **construída** (uma escala descrita em níveis, como "nível de satisfação de 1 a 5, cada nível explicado") e **indireta** (*proxy*, mede algo ligado, como "número de reclamações" para "satisfação"). Uma boa medida é clara, abrangente, direta, operacional e compreensível (Keeney e Gregory, 2005). | Escolher a medida pelo que é fácil de contar, e não pelo que mostra o objetivo; ou usar uma medida indireta sem dizer que é indireta. |
    | 6 · Alternativas | Criar alternativas **a partir de cada objetivo** ("o que faríamos se só este objetivo importasse?"), a partir dos meios e a partir dos objetivos estratégicos. Alternativas boas em objetivos diferentes podem ser **combinadas** numa alternativa nova. | Ficar só com as alternativas que já estavam na mesa no começo, ou descartar ideias cedo demais, antes de ver como se saem. |
    | 7 · Consequências | Uma tabela de consequências (alternativas nas colunas, objetivos fundamentais nas linhas) mostra onde cada alternativa é forte ou fraca e ajuda a **melhorar** alternativas, não só a escolher. | Somar notas de objetivos diferentes como se valessem o mesmo, ou avaliar por objetivos meios. |

12. **Nenhum travessão nos textos** (padrão de todas as ferramentas): usar vírgula, ponto, parênteses ou dois-pontos (nos títulos, como "Etapa 3: É um fim ou um meio?"). Em células vazias de tabelas, usar "-".

## 6. Autoria e texto-base do método

O usuário deve saber, desde a primeira tela, **quem propôs o método e onde está o texto original**:

- **Faixa de autoria** (dentro do bloco fechado "O que é o VFT?" do Início): *"Método proposto por Ralph L. Keeney no livro Value-Focused Thinking: a path to creative decisionmaking (1992), a partir da teoria da decisão com múltiplos objetivos de Keeney e Raiffa (1976)."*
- **Bloco "Autores e textos originais do método"** no Início, fechado até o usuário clicar, com uma frase sobre o que cada obra trouxe:
  - **Livro de referência (base):** KEENEY, R. L. *Value-focused thinking: a path to creative decisionmaking*. Cambridge, MA: Harvard University Press, 1992. Apresenta o método inteiro: identificar valores, fins e meios, hierarquia e rede de objetivos, atributos, criar alternativas e oportunidades de decisão.
  - **Base teórica:** KEENEY, R. L.; RAIFFA, H. *Decisions with multiple objectives: preferences and value tradeoffs*. New York: Wiley, 1976. A teoria de decisão com vários objetivos de onde o VFT parte.
  - **Artigo-síntese:** KEENEY, R. L. Value-focused thinking: identifying decision opportunities and creating alternatives. *European Journal of Operational Research*, v. 92, n. 3, p. 537-549, 1996. Resume o método e mostra como achar oportunidades de decisão e criar alternativas.
  - **Para gestores:** KEENEY, R. L. Creativity in decision making with value-focused thinking. *Sloan Management Review*, v. 35, n. 4, p. 33-41, 1994. Versão curta e prática das ideias do livro.
  - **Atributos:** KEENEY, R. L.; GREGORY, R. S. Selecting attributes to measure the achievement of objectives. *Operations Research*, v. 53, n. 1, p. 1-11, 2005. DOI: 10.1287/opre.1040.0158. Tipos de atributo e propriedades de uma boa medida.
  - **Por que é preciso guiar:** BOND, S. D.; CARLSON, K. A.; KEENEY, R. L. Generating objectives: can decision makers articulate what they want? *Management Science*, v. 54, n. 1, p. 56-70, 2008. Mostra que, sem ajuda, as pessoas esquecem boa parte dos próprios objetivos.
- **Links clicáveis:** os artigos abrem pelo DOI. As obras sem versão digital oficial abrem uma busca no Google Acadêmico. Os links só abrem ao clicar, sem nenhuma conexão automática.
- **No relatório:** a linha "Proposto por" em cada capítulo, e referências em ABNT com link.
- As referências serão **conferidas** (ano, páginas, DOI) durante a implementação.

## 7. O que a ferramenta faz

### 7.0 Início
- **Aberto:** só o cartão de boas-vindas: "Bem-vindo ao Guia VFT", uma frase ("Um passo a passo para aplicar o Pensamento Focado em Valores, método de Ralph Keeney."), o campo **Título do estudo** e o botão **"Começar pela etapa 1 →"**.
- **Fechados, abrem com um clique:** "O que é o VFT?" (explicação curta, figura "valores primeiro, alternativas depois" e faixa de autoria), "Como usar", "Autores e textos originais do método" e "Glossário".
- Botões: **Carregar exemplo**, **Resetar**, **Salvar arquivo**, **Abrir arquivo**, **Apagar dados deste navegador**.
- Título do estudo e nome do autor (o nome é opcional e fica fora da guarda automática, como nas outras ferramentas).

### 7.1 Qual é a decisão? (Contexto de decisão)
1. **Que tipo de situação é esta?** (*problema ou oportunidade de decisão*): duas opções com explicação curta. "Algo aconteceu e precisamos reagir" (problema) ou "queremos melhorar algo por iniciativa própria" (oportunidade).
2. **O que vamos decidir?** (*contexto de decisão*): uma frase. Logo abaixo, a pergunta "Dá para pensar mais largo?", com um exemplo: em vez de "qual ônibus comprar?", "como melhorar o transporte dos estudantes?".
3. **Quem decide e quem é afetado?** (*decisores e partes interessadas*): lista por papel, não por nome (LGPD).
4. **Objetivos estratégicos** (opcional): os grandes objetivos da organização que servem de pano de fundo (ex.: missão, plano estratégico). Eles reaparecem na etapa 6 como fonte de alternativas e de novas oportunidades.

### 7.2 O que importa para nós? (Identificar valores)
1. **Lista de valores** (*lista de desejos*): campo livre para escrever tudo o que importa, sem julgar.
2. **Perguntas para lembrar mais valores**: as dez perguntas de Keeney, uma por vez, num carrossel simples ("Próxima pergunta"), cada uma com exemplo. Cada resposta entra na lista com uma etiqueta da pergunta que a gerou. Ex.: "Se você pudesse ter tudo o que quisesse, o que teria?"; "O que há de errado hoje?"; "Que consequências boas e ruins você vê?"; "O que diria um estudante? E a direção?".
3. **Transformar valores em objetivos**: cada valor vira uma frase "verbo + o quê" (ex.: "evasão" vira "reduzir a evasão"). A ferramenta sugere verbos (aumentar, reduzir, melhorar, garantir, evitar) e avisa quando a frase parece uma alternativa (começa com "comprar", "contratar", "construir", "criar") ou uma restrição.
4. Contagem: *"X valores anotados → Y objetivos escritos"*.

### 7.3 É um fim ou um meio? (Objetivos fundamentais e meios)
1. **Teste do por quê**: para cada objetivo, a pergunta "Por que isso é importante?" com duas respostas:
   - "Porque ajuda a alcançar outro objetivo" → vira **objetivo meio**, e o usuário escolhe (ou escreve) o objetivo que ele ajuda;
   - "Porque importa por si só" → vira **objetivo fundamental**.
2. **Teste do como** (opcional): para cada fundamental, "Como alcançar isso?". As respostas podem virar novos objetivos meios.
3. Resumo em duas colunas: fundamentais e meios.
4. Aviso quando não há nenhum fundamental, ou quando há mais de 10 (sugere agrupar na etapa 4).

### 7.4 Como os objetivos se ligam? (Hierarquia e rede)
1. **Hierarquia de objetivos fundamentais**: o usuário escolhe o **objetivo geral** (o topo) e coloca os fundamentais embaixo dele, podendo detalhar cada um em subobjetivos ("o que você quer dizer com isso?"). Edição sem arrastar: em cada fim, uma lista para escolher qual objetivo ele detalha, e um campo "Detalhar" para criar subobjetivos.
2. **Figura da hierarquia**, desenhada automaticamente (árvore em SVG).
3. **Rede meios-fins**, desenhada automaticamente a partir das ligações da etapa 3: caixas para os meios, setas para os fins que eles ajudam. Um meio pode apontar para mais de um fim.
4. **Lista de conferência** das propriedades de Keeney (essencial, controlável, completo, mensurável, operacional, decomponível, sem repetição, conciso, compreensível), com caixas para marcar e uma frase explicando cada uma. Só informativa.

### 7.5 Como saber se estamos indo bem? (Atributos)
Para cada objetivo fundamental "da ponta" da hierarquia (os que não têm subobjetivos):
1. **Medida** (*atributo*): nome e unidade.
2. **Tipo**: natural, construída ou indireta, com explicação curta e exemplo.
3. Para medida **construída**: tabela de níveis (de 3 a 5), cada um com uma descrição.
4. **Pior e melhor nível plausível** (ex.: evasão de 40% a 10%) e o sentido ("quanto menos, melhor").
5. Aviso quando a medida é indireta, lembrando de dizer isso no relatório.

### 7.6 Que alternativas os valores sugerem? (Criar alternativas)
1. **Alternativas que já estavam na mesa**: lista inicial, registrada à parte.
2. **Ideias a partir de cada objetivo**: para cada fundamental, a pergunta "O que faríamos se só este objetivo importasse?"; para cada meio, "Como alcançar este meio?"; para cada objetivo estratégico, "Que outras decisões isso pede?" (as respostas a esta última vão para a lista de **oportunidades de decisão**).
3. **Combinar ideias**: o usuário marca ideias de objetivos diferentes e junta numa alternativa nova, com nome.
4. **Lista final de alternativas** (de 2 a 7), cada uma com uma frase e a indicação de onde veio (já na mesa / criada a partir de valores / combinada).
5. **Oportunidades de decisão**: lista das novas decisões que surgiram, com uma frase cada. No relatório viram um capítulo próprio.

### 7.7 Como as alternativas se saem? (Consequências)
1. **Tabela de consequências**: todos os objetivos fundamentais nas linhas, na ordem da hierarquia, e alternativas nas colunas. Os objetivos que têm subobjetivos recebem uma avaliação geral, marcada como "resume" os de baixo. Em cada célula, a consequência esperada na medida da etapa 5 (número, nível ou frase curta).
2. **Leitura em palavras**: cada célula também recebe uma marcação verbal de 5 pontos (muito ruim / ruim / regular / bom / muito bom), com cor suave, **sem pesos nem soma** (decisão do professor, seção 12).
3. **Como melhorar**: para cada alternativa, um campo "O que tornaria esta alternativa melhor nos pontos fracos?", que pode gerar uma alternativa nova na etapa 6.
4. **O que o grupo aprendeu**: campo livre com a conclusão (ex.: alternativa preferida, empates, o que ainda falta saber).

### 7.8 Relatório em PDF e em Word
- Dois botões: **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"**, como no SSM, no CSH e no SCA (ver `PADROES.md`, item 4). O Word usa o gerador de `_comum/gerador-word.js`: títulos com Título 1 e Título 2, tabelas de verdade, figuras (hierarquia e rede) como imagens PNG e legendas com o estilo Legenda.
- Capa, sumário, um capítulo por etapa, um capítulo "Oportunidades de decisão", figuras e tabelas numeradas, pendências, glossário e referências em ABNT (com "Proposto por" em cada capítulo).
- Usa os **nomes técnicos** do método (objetivo fundamental, objetivo meio, atributo, tabela de consequências), com o glossário no final.
- Mostra **o estado atual** do estudo. O que estiver vazio aparece como pendência, sem impedir a geração.

### 7.9 Exemplo fictício
**Faculdade fictícia Serra Azul: o que fazer com a evasão no curso de Engenharia de Produção.**
- Contexto alargado: de "contratar mais monitores?" para "como ajudar mais estudantes a concluir o curso com boa formação?".
- Cerca de 15 valores, 5 objetivos fundamentais (formação de qualidade, conclusão do curso, bem-estar dos estudantes, custo para a instituição, reputação do curso), 6 objetivos meios, medidas dos três tipos, 2 alternativas iniciais e 4 criadas a partir dos valores, uma tabela de consequências completa e 2 oportunidades de decisão.
- Só nomes e dados inventados.

## 8. Critérios de aceite

1. As 7 etapas abrem a qualquer momento, sem bloqueio, inclusive com o estudo vazio.
2. É possível cadastrar, editar e apagar valores e objetivos, e cada valor guarda a pergunta que o gerou.
3. As dez perguntas de Keeney aparecem na etapa 2, cada uma com exemplo.
4. O teste do por quê classifica cada objetivo como fundamental ou meio, e todo meio fica ligado a pelo menos um fim (ou aparece como pendência).
5. A hierarquia e a rede meios-fins se redesenham a cada mudança e são figuras separadas.
6. Cada objetivo fundamental da ponta pode ter uma medida dos três tipos, e a medida construída aceita de 3 a 5 níveis descritos.
7. As alternativas guardam a origem (já na mesa / criada a partir de valores / combinada), e as oportunidades de decisão ficam numa lista própria.
8. A tabela de consequências usa só objetivos fundamentais (os da ponta e os de cima, com a avaliação geral marcada), com escala verbal de 5 pontos, sem soma nem pesos.
9. Apagar algo usado em outra etapa gera aviso e confirmação.
10. O PDF e o Word saem com o estudo completo ou incompleto e listam as pendências. O Word abre no Word, no LibreOffice e no Google Docs, com tabelas de verdade e figuras como imagens.
11. A guarda é automática no navegador, e dá para salvar e abrir o estudo em arquivo (`.vft.json`).
12. É um único arquivo HTML, que funciona sem internet e em navegadores a partir de 2017.
13. Nenhum dado sai do navegador: sem rastreadores, sem bibliotecas externas que enviem dados.
14. O exemplo preenche as 7 etapas.
15. Toda a interface está em português.
16. **Para leigos:** cada etapa tem nome comum e pergunta-guia; cada passo tem pergunta em português comum, selo com o termo técnico, "Como fazer, na prática" e "Saiba mais" recolhido; as siglas são explicadas na primeira aparição; os avisos dizem o que fazer.
17. **Autoria:** a faixa e o bloco "Autores e textos originais" aparecem no Início (fechados, abrem com um clique), com o livro de Keeney (1992) indicado como texto-base; o relatório traz "Proposto por" e as referências completas.
18. **Tela inicial enxuta:** o Início mostra aberto só boas-vindas, título do estudo e "Começar"; os demais blocos ficam fechados (conferido por teste).
19. **Explicação por etapa:** cada uma das 7 etapas tem "O que é esta etapa?" e o link "Explicação mais detalhada", fechado, com Para que serve, Como fazer, ponto próprio e Cuidado (conferido por teste).
20. **Sem travessões:** o arquivo não contém os caracteres "—" nem "–" (conferido por teste).

## 9. Desenvolvimento por etapas

| Etapa | Conteúdo |
|---|---|
| **A** | Estrutura (abas livres, guarda automática, arquivo), Início (com autoria e texto-base), etapas 1, 2 e 3, glossário e relatório dessas partes. Ao final da Etapa A, já dá para levantar valores e separar fins e meios. |
| **B** | Etapas 4 e 5: hierarquia, rede meios-fins (figuras) e atributos. |
| **C** | Etapas 6 e 7 (alternativas, oportunidades de decisão e consequências), relatório completo em PDF e Word, revisão final. O `/registro` para o INPI fica para o final do projeto. |

## 10. Fora desta versão (anotado para a v2)

- Avaliação multiatributo com números: funções de valor e pesos por "troca" (*swing weights*), com nota final por alternativa (ver seção 12).
- Arrastar caixas à mão na hierarquia e na rede (na v1 o desenho é automático).
- Entrevistas separadas por participante, com junção das listas de valores.
- Análise de sensibilidade.
- Uso simultâneo por várias pessoas.

## 11. Privacidade (LGPD)

- Nada é coletado, enviado ou armazenado fora do navegador do usuário.
- A guarda automática fica só no navegador da pessoa e pode ser apagada com um botão.
- Decisores e partes interessadas são registrados por papel ("Coordenação do curso"), não por nome. O README traz essa orientação.
- O exemplo e os testes usam apenas dados fictícios.

## 12. Decisões do professor

- **10/12/2026:** pedido do professor: "fazer o do VFT nesses mesmos moldes", começando pela spec. Pasta `04-guia-vft/` (próximo número livre). Padrões do `PADROES.md` aplicados desde o início.
- **10/12/2026, 18h47:** etapa 7 **sem pesos na v1** ✔. Tabela de consequências em palavras (muito ruim a muito bom), sem soma, como no modo 3 do SCA. A avaliação multiatributo com pesos fica para a v2.
- **10/12/2026, 18h55:** spec aprovada pelo professor, com o exemplo da Faculdade Serra Azul (evasão) ✔. Pedido: construir a versão 1.0.
- **21/12/2026:** revisão das escolhas de implementação da versão 1.0. Ficam como estão: a lista para dizer qual objetivo cada fim detalha (etapa 4) e desfazer, com aviso, as ligações de um meio que vira fim (etapa 3). Muda: a tabela de consequências passa a ter **também os objetivos de cima** da hierarquia, com uma avaliação geral (versão 1.1).
