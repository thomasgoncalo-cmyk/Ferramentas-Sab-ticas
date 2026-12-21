# Spec: 06 · Guia SODA (mapas cognitivos)

**Status:** implementada na versão 1.0 (21/12/2026) · spec aprovada pelo professor
**Pasta:** `/06-guia-soda/`

---

## 1. O que é

É uma ferramenta no navegador que conduz uma pessoa ou um grupo pela **SODA** (*Strategic Options Development and Analysis*, em português "desenvolvimento e análise de opções estratégicas"), método criado por Colin Eden e desenvolvido com Fran Ackermann.

A ideia central é que, num problema complicado, cada pessoa enxerga uma parte e usa palavras próprias. A SODA registra essas ideias **com as palavras de quem falou** e as liga por setas que querem dizer **"pode levar a"**. O desenho que resulta é o **mapa cognitivo**: embaixo ficam as ações possíveis, em cima ficam os objetivos, e no meio, as questões que ligam umas aos outros. Depois, os mapas de várias pessoas são juntados num **mapa do grupo**, que é analisado: que ideias são mais centrais, que ações ajudam mais objetivos, onde há círculos que se alimentam sozinhos.

O resultado final não é "a resposta certa" calculada. É um **entendimento comum do problema** e um **acordo sobre o que fazer**, com o caminho de cada ação até os objetivos à vista de todos.

**A ferramenta serve para qualquer problema**: de empresa, órgão público, cooperativa, escola, comunidade ou pesquisa. O estudo começa sempre **em branco**, e o usuário escreve as próprias ideias. O caso da seção 7.9 é só um exemplo, que aparece quando o usuário clica em **Carregar exemplo**.

## 2. Para quem

- **Facilitadores, gestores e analistas** que precisam entender um problema confuso junto com um grupo, antes de decidir.
- **Estudantes de graduação e pós** que estão aprendendo métodos de estruturação de problemas (PO soft).
- **Pesquisadores** que fazem entrevistas e precisam transformar as falas em mapas e documentar a análise num artigo, dissertação ou tese.
- Pensada para o **usuário mais leigo**: quem nunca leu Eden e Ackermann deve conseguir usar a ferramenta sem ler os livros antes.

## 3. Por que

Mapas cognitivos costumam ser feitos com papel, post-its ou em programas de desenho comuns, que não sabem o que as setas significam. Achar à mão as ideias centrais e os círculos num mapa de 50 ideias é demorado e sujeito a erro. A ferramenta:

- ajuda a escrever cada ideia no **formato do método** (frase curta, com ação e com o contraste);
- faz as **perguntas "por que isso importa?" e "como chegar a isso?"**, que constroem o mapa;
- **desenha o mapa sozinha** e deixa o usuário arrumar;
- **junta as visões** de várias pessoas, sem perder quem disse o quê;
- **faz as contas da análise** e explica cada resultado em português comum;
- produz um **relatório organizado e bem documentado**, em PDF e em Word.

**Diferença para o Guia VFT:** o VFT parte dos valores e organiza **objetivos**. A SODA parte da **fala das pessoas** e mapeia tudo o que aparece: queixas, fatos, ações, consequências e objetivos. Os dois combinam: os objetivos que surgem aqui podem começar um estudo no Guia VFT.

## 4. Princípio central: navegação livre

O mapa cresce em idas e vindas: ao ligar duas ideias, surge uma terceira; ao analisar, percebe-se que faltava uma seta. Por isso, como nos Guias SCA, VFT e Drama Theory:

- As 7 etapas ficam em **abas sempre visíveis**, e dá para entrar em qualquer uma a qualquer momento.
- **Não há etapa bloqueada.** O relatório sai mesmo com etapas vazias.
- Cada aba mostra um **status** (vazio / em andamento / preenchido), só como informação.
- Os botões "← anterior / Próximo →" são sugestão, não obrigação.
- O Início traz um aviso curto: *"Volte ao mapa sempre que surgir uma ideia nova. Isso faz parte do método."*
- Apagar uma ideia que tem ligações, papel ou ação no acordo gera **aviso**, e só acontece com confirmação.

## 5. Amigável para leigos

1. **Cada etapa tem um nome comum e uma pergunta-guia.** O nome técnico aparece menor, ao lado:

   | Na tela | Nome do método | Pergunta-guia |
   |---|---|---|
   | 1 · Qual é a questão? | Questão (*issue*) e participantes | "Que situação nos preocupa, e quem tem algo a dizer sobre ela?" |
   | 2 · Que ideias aparecem? | Conceitos e polos (*concepts* e *poles*) | "O que cada um diz sobre a situação, e em vez de quê?" |
   | 3 · O que leva a quê? | Ligações e escada de perguntas (*laddering*) | "Por que isso importa? E como chegar a isso?" |
   | 4 · Como as visões se juntam? | Mapa do grupo (*merged map*) | "Onde as pessoas falam da mesma coisa, e o que ainda está solto?" |
   | 5 · Qual é o papel de cada ideia? | Objetivos, questões estratégicas e opções (*goals*, *strategic issues*, *options*) | "Isto é o que queremos, o que precisa ser resolvido ou o que podemos fazer?" |
   | 6 · O que o mapa mostra? | Análise do mapa | "Que ideias pesam mais, e que ações ajudam mais objetivos?" |
   | 7 · O que vamos fazer? | Acordo sobre a ação | "Que ações o grupo apoia, quem faz e qual é o primeiro passo?" |

2. **Passos numerados dentro de cada etapa**, cada um num bloco próprio.
3. **Perguntas em português comum**, com o termo técnico num selo pequeno.
4. **"Como fazer, na prática"** em cada passo, com um exemplo curto do caso fictício.
5. **"Saiba mais" recolhido** com a explicação técnica de cada passo.
6. **Não poluir a tela:** cada recurso aparece só quando faz sentido (ex.: o filtro por participante só aparece quando há mais de um; o bloco de círculos só aparece quando existe algum).
7. **Avisos que explicam o que fazer** (ex.: "Esta frase tem 22 palavras. Será que há duas ideias aqui? Separe em duas e ligue uma à outra.").
8. **Glossário** acessível em todas as etapas e também no relatório.
9. **Termos explicados na primeira vez que aparecem**: SODA, mapa cognitivo, conceito, polo, opção potente.
10. **Tela inicial enxuta** (padrão de todas as ferramentas): só boas-vindas curtas, título do estudo e botão **"Começar pela etapa 1 →"**. Sem frase de efeito no cabeçalho.
11. **"O que é esta etapa?" e "Explicação mais detalhada"** (padrão de todas as ferramentas): caixa curta no alto e, abaixo dela, o link fechado com **Para que serve**, **Como fazer**, **um ponto próprio da etapa** e **Cuidado**, com base em Eden e Ackermann. Conteúdo previsto:

    | Etapa | Ponto próprio | Cuidado (erro mais comum) |
    |---|---|---|
    | 1 · Questão | O método aceita que cada pessoa veja um **problema diferente** na mesma situação. A questão escrita aqui é só o ponto de partida da conversa. | Já escrever a solução como se fosse a questão ("precisamos de um sistema novo"), o que fecha a conversa antes de começar. |
    | 2 · Ideias | Uma ideia tem **dois polos**: o que se diz e o contraste, separados por reticências que se leem "em vez de" ("marcar por telefone ... madrugar na fila"). O contraste mostra o sentido que a pessoa dá à frase. Vem da teoria dos construtos pessoais, de Kelly (1955). | Trocar as palavras da pessoa por palavras "melhores". O mapa deixa de ser dela, e ela deixa de se reconhecer nele. |
    | 3 · Ligações | A seta vai do **meio para o fim** e se lê "pode levar a". Perguntar "por que isso importa?" sobe no mapa; perguntar "como chegar a isso?" desce. Uma **seta com sinal de menos** liga ao polo contrário. | Inverter a seta, ou usá-la para mostrar ordem no tempo. A pergunta é sempre: qual é o meio e qual é o resultado? |
    | 4 · Mapa do grupo | Juntar não é votar. As ideias parecidas viram uma só **apenas quando querem dizer o mesmo**, e o mapa guarda de quem veio cada uma. | Apagar a ideia solta sem perguntar. O fato de ela estar isolada pode ser uma informação importante. |
    | 5 · Papéis | Os **objetivos** são bons por si só e ficam no alto. As **questões estratégicas** têm efeito longo, custam caro, são difíceis de desfazer ou pedem várias ações juntas. As **opções** são ações possíveis e ficam embaixo. | Aceitar que toda ideia do topo é um objetivo. Pode ser só uma linha de raciocínio que ficou pela metade: pergunte mais uma vez "por que isso importa?". |
    | 6 · Análise | Os números **não decidem**. Eles apontam para onde olhar, e uma medida deve ser comparada com as outras. Uma ideia com poucas setas pode ser central por ser a **ponte** entre duas partes do mapa. | Confundir "muito ligada" com "muito importante". Uma ideia pode ter muitas setas só porque se falou mais dela. |
    | 7 · Acordo | O mapa é um apoio para **negociar**: as pessoas discutem a ideia no mapa, e não quem a disse. O melhor acordo é aquele que o grupo está disposto a cumprir. | Escolher a ação com o maior número e pular a conversa. Sem apoio de quem vai agir, a ação não acontece. |

12. **Nenhum travessão nos textos** (padrão de todas as ferramentas). Em células vazias de tabelas, usar "-".

## 6. Autoria e texto-base do método

- **Faixa de autoria** (dentro do bloco fechado "O que é a SODA?" do Início): *"Método proposto por Colin Eden e desenvolvido com Fran Ackermann, a partir da teoria dos construtos pessoais de George Kelly (1955)."*
- **Bloco "Autores e textos originais do método"** no Início, fechado até o usuário clicar, com uma frase sobre o que cada obra trouxe:
  - **Texto-base:** ACKERMANN, F.; EDEN, C. Strategic options development and analysis. In: REYNOLDS, M.; HOLWELL, S. (ed.). *Systems approaches to making change*: a practical guide. 2. ed. London: Springer, 2020. p. 139-199. DOI: 10.1007/978-1-4471-7472-1_4. O método inteiro, explicado pelos autores. (1. ed.: 2010, p. 135-190, DOI: 10.1007/978-1-84882-809-4_4.)
  - **Princípios:** EDEN, C.; ACKERMANN, F. SODA: the principles. In: ROSENHEAD, J.; MINGERS, J. (ed.). *Rational analysis for a problematic world revisited*. 2. ed. Chichester: Wiley, 2001. p. 21-41.
  - **Prática com grupos:** ACKERMANN, F.; EDEN, C. SODA: journey making and mapping in practice. No mesmo livro, p. 43-60.
  - **O mapa cognitivo:** EDEN, C. Cognitive mapping. *European Journal of Operational Research*, v. 36, n. 1, p. 1-13, 1988. DOI: 10.1016/0377-2217(88)90002-1.
  - **Como fazer o mapa:** ACKERMANN, F.; EDEN, C.; CROPPER, S. Getting started with cognitive mapping. Tutorial da *7th Young OR Conference*, University of Warwick, 1992, p. 65-82. As 12 orientações práticas (disponível de graça na internet).
  - **Como analisar (1):** EDEN, C.; ACKERMANN, F.; CROPPER, S. The analysis of cause maps. *Journal of Management Studies*, v. 29, n. 3, p. 309-324, 1992. DOI: 10.1111/j.1467-6486.1992.tb00667.x.
  - **Como analisar (2):** EDEN, C. Analyzing cognitive maps to help structure issues or problems. *European Journal of Operational Research*, v. 159, n. 3, p. 673-686, 2004. DOI: 10.1016/S0377-2217(03)00431-4.
  - **Para estratégia:** ACKERMANN, F.; EDEN, C. *Making strategy*: mapping out strategic success. 2. ed. London: SAGE, 2011.
  - **Base psicológica:** KELLY, G. A. *The psychology of personal constructs*. New York: Norton, 1955.
- **Links clicáveis:** pelo DOI quando existe; nas outras, busca no Google Acadêmico. Só abrem ao clicar.
- **No relatório:** a linha "Proposto por" em cada capítulo, e referências em ABNT com link.
- **O que já foi conferido (21/12/2026):** ano, páginas e DOI dos dois artigos do EJOR, do artigo do JMS e das duas edições do capítulo da Springer; as 12 orientações de 1992, no texto dos autores; e o **artigo completo de Eden (2004)**, enviado pelo professor, que é a base da etapa 6. **O que falta conferir na implementação:** o texto completo do capítulo da Springer, que é pago e não foi lido para esta spec.

## 7. O que a ferramenta faz

### 7.0 Início
- **Aberto:** só o cartão de boas-vindas: "Bem-vindo ao Guia SODA", uma frase ("Um passo a passo para entender um problema com mapas cognitivos, método de Colin Eden e Fran Ackermann."), o campo **Título do estudo** e o botão **"Começar pela etapa 1 →"**.
- **Fechados, abrem com um clique:** "O que é a SODA?" (explicação curta, figura de um mapa pequeno com objetivos, questões e opções, e faixa de autoria), "Como usar", "Autores e textos originais do método" e "Glossário".
- Botões: **Carregar exemplo**, **Resetar**, **Salvar arquivo**, **Abrir arquivo**, **Apagar dados deste navegador**.
- Nome do autor opcional e fora da guarda automática, como nas outras ferramentas.

### 7.1 Qual é a questão? (Questão e participantes)
1. **Que situação nos preocupa?**: uma ou duas frases. Aviso quando a frase parece uma solução.
2. **Quem participa?** (*participantes*): de 1 a 8, por papel e não por nome de pessoa (LGPD). Quem trabalha sozinho deixa só um.
3. **Como as ideias foram colhidas?**: entrevistas, reunião do grupo, documentos ou reflexão própria. Entra no relatório como parte do método, o que ajuda quem escreve artigo.

### 7.2 Que ideias aparecem? (Conceitos e polos)
1. **Escolher quem está falando** e anotar as ideias, uma por linha. Dá para **colar várias linhas** de uma vez.
2. **Em vez de quê?** (*polo de contraste*): campo opcional em cada ideia. No mapa, aparece como "marcar por telefone ... madrugar na fila".
3. **Conferir as frases**: avisos simples, que o usuário pode ignorar: frase longa (mais de 12 palavras); duas ideias numa frase só; começo com "precisa", "deve" ou "tem que" (sugere começar pelo verbo da ação).
4. Cada ideia recebe um **número fixo**, que aparece no mapa, nas tabelas e no relatório.
5. Aviso a partir de 100 ideias (sugere trabalhar por temas); limite de 200. Segundo Eden (2004), uma entrevista de uma hora rende de 30 a 120 ideias. Mapas de grupo muito grandes, que passam de 800, ficam fora desta versão.

### 7.3 O que leva a quê? (Ligações)
1. **Escada de perguntas**: a ferramenta mostra uma ideia por vez e pergunta "Por que isso importa? A que isso pode levar?" (sobe) e "Como chegar a isso? O que pode levar a isso?" (desce). O usuário escolhe uma ideia da lista ou escreve uma nova, e a ligação é criada.
2. **Sentido da ligação**: "leva a isto" (seta comum) ou "leva ao contrário disto" (*ligação negativa*, seta com sinal de menos). A ferramenta mostra a frase pronta para conferir: *"Marcar mais pacientes por turno pode levar a equipe esgotada (em vez de equipe descansada e motivada)."*
3. **Inverter a seta** com um botão, para corrigir o erro mais comum.
4. **O mapa**, desenhado sozinho enquanto o usuário responde: objetivos no alto, ações embaixo, setas para cima. Dá para **arrastar** as caixas, aproximar e afastar, e voltar ao desenho automático com o botão **"Arrumar sozinho"**. Clicar numa ideia destaca o que está ligado a ela, e o botão **"Ver tudo o que leva a isto"** mostra a cadeia inteira abaixo dela (*agrupamento hierárquico*).
5. **Aviso de atalho**: se já existe o caminho A, B, C e o usuário liga A direto a C, a ferramenta pergunta se essa seta diz algo novo. Setas que só resumem um caminho deixam o mapa mais confuso do que a situação é. O usuário pode manter.
6. Tudo o que se faz no desenho também se faz por listas e botões, para quem não consegue arrastar.

### 7.4 Como as visões se juntam? (Mapa do grupo)
1. **Ver o mapa de cada um**: filtro por participante ("Todos", "Pacientes", ...). As ideias trazem a marca de quem as disse.
2. **Juntar ideias iguais**: o usuário marca duas ideias, escolhe a frase que fica, e as ligações das duas passam para ela. A outra frase e os seus donos ficam guardados. Dá para desfazer.
3. **Ligar as visões**: a ferramenta mostra as ideias soltas e os pedaços do mapa sem ligação com o resto (*ilhas*), com a pergunta "Isto se liga a alguma coisa? Ou está solto por algum motivo?".
4. **Temas** (*agrupamentos*): o usuário cria até 8 temas, com nome e cor, e coloca as ideias neles. A cor vem acompanhada do nome, para quem não distingue cores.
5. Com um só participante, a etapa mostra só os passos 3 e 4.

### 7.5 Qual é o papel de cada ideia? (Objetivos, questões e opções)
1. **Papel de cada ideia**: objetivo, questão estratégica, opção ou só ideia de apoio (o padrão).
2. **Sugestões da ferramenta**, para o usuário aceitar ou recusar: ideia do topo, sem seta saindo (*cabeça*), pode ser objetivo; ideia da base, sem seta chegando (*cauda*), pode ser opção; ideia com muitas ligações pode ser questão estratégica.
3. **Perguntas de conferência**: para o objetivo, "isto é bom por si só?"; para a questão, "tem efeito longo, custa caro, é difícil de desfazer ou pede várias ações?"; para a opção, "alguém do grupo pode fazer isto?".
4. **Objetivo a evitar** (*objetivo negativo*): um objetivo pode ser algo que se quer alcançar ou algo que se quer **evitar a todo custo** ("fechar o posto"). O usuário marca qual é o caso, e a etapa 6 leva isso em conta.
5. O mapa passa a mostrar cada papel com **forma e rótulo próprios**, e não só com cor.

### 7.6 O que o mapa mostra? (Análise)
Cada resultado aparece num cartão com três partes: **o que a ferramenta achou**, **o que isso quer dizer** e um campo **"o que o grupo acha disso?"**. Os cartões seguem esta ordem, e **os círculos vêm primeiro**: um círculo criado por engano (uma seta invertida) estraga o resultado de todas as outras contas, como alerta Eden (2004).

| Na tela | Nome do método | Como a ferramenta calcula |
|---|---|---|
| **Círculos** | Laços (*feedback loops*) | Encontra os caminhos que voltam ao ponto de partida e pergunta primeiro: "Este círculo existe mesmo, ou alguma seta está invertida?". Número par de setas negativas (ou nenhuma): o círculo **se reforça**, e o grupo diz se ele é *virtuoso* (bom) ou *vicioso* (ruim). Número ímpar: o círculo **se controla**. Sugere o que fazer: fortalecer o virtuoso, ou quebrar uma seta do vicioso com uma mudança. |
| **Ideias mais ligadas** | Análise de domínio (*domain*) | Conta as setas que chegam e as que saem de cada ideia. |
| **Ideias mais centrais** | Domínio ampliado com pesos (*weighted extended domain*), ou centralidade | Conta também as ideias mais longe, com peso cada vez menor: as vizinhas valem 1, as que estão a dois passos valem 1/2, a três passos 1/3, a quatro passos 1/4, e assim por diante. Vale o caminho mais curto, sem olhar o sentido da seta. Ex.: 3 vizinhas, 4 a dois passos e 3 a três passos dão 3 + 2 + 1 = 6. |
| **Opções que ajudam mais objetivos** | Opções potentes (*potent options*) | Segue as setas a partir de cada opção e conta quantos objetivos diferentes ela alcança. Mostra o caminho e avisa quando ele chega ao **lado contrário** de um objetivo. |
| **Objetivos sem ação** | Objetivos sem apoio | Lista os objetivos que nenhuma opção alcança. |
| **Dilemas** | Dilemas (*dilemmas*) | Aponta a opção que tem consequências boas e ruins: ajuda um objetivo e atrapalha outro, ou ajuda e atrapalha o mesmo objetivo por caminhos diferentes. Levar a um **objetivo a evitar** conta como consequência ruim. |

- As listas mostram as 5 primeiras ideias, com os empates, e um botão "ver todas".
- As contas usam só o que está no mapa, na hora, e se refazem a cada mudança.
- **Base das contas:** Eden (2004), seções 4.3 (opções potentes e dilemas), 4.4 (círculos) e 4.5 (domínio e centralidade). Os pesos 1, 1/2, 1/3 "e assim por diante" são o exemplo dado pelo autor para a ideia de peso menor com a distância. O artigo não diz se a distância considera o sentido da seta; a ferramenta não considera, porque o domínio já soma as setas que chegam e as que saem. O relatório escreve a regra usada, para que qualquer pesquisador possa refazer.
- **Retrato do mapa**: no alto da etapa, uma linha com o número de ideias, de ligações, de cabeças e de caudas. É só descritivo, porque o autor avisa que esses números dependem muito de quem fez a entrevista.
- "Objetivos sem ação" é uma leitura direta do mapa, criada para a ferramenta. O relatório diz isso, para não atribuí-la aos autores.

### 7.7 O que vamos fazer? (Acordo)
1. **Escolher as ações**: lista das opções, com os objetivos que cada uma alcança e os dilemas ao lado. O usuário marca as que entram em discussão.
2. **Quem apoia?**: para cada ação, cada participante marca **apoia**, **apoia com ressalva** ou **não apoia**, com um campo para dizer por quê. **Não há soma nem nota final.** É uma versão simples das votações com adesivos coloridos que os autores usam nas reuniões para mostrar preferências e vetos.
3. **Combinado**: para as ações escolhidas, primeiro passo, responsável (por papel) e prazo.
4. **O que o grupo aprendeu**: campo livre, com a pergunta "O que vocês veem agora que não viam antes?".

### 7.8 Relatório em PDF e em Word
- Dois botões: **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"** (ver `PADROES.md`, item 4), com o gerador de `_comum/gerador-word.js`.
- Capa, sumário, um capítulo por etapa (com "Proposto por"), pendências, glossário e referências em ABNT com link.
- **O mapa como figura** (imagem PNG no Word). Quando ele tem mais de 40 ideias, sai o mapa geral e também **um mapa por tema**, para a letra continuar legível na folha A4.
- **Tabelas de verdade**: ideias (número, frase, contraste, quem disse, papel, tema), ligações, resultados da análise e acordo.
- Usa os **nomes técnicos** do método, com o glossário no final, e mostra **o estado atual** do estudo. O que estiver vazio aparece como pendência.

### 7.9 Exemplo fictício
O exemplo só serve para mostrar a ferramenta preenchida. Ele entra com **Carregar exemplo** e sai com **Resetar**.

**Posto de Saúde Jardim das Acácias, na cidade fictícia de Monte Claro do Vale: filas de madrugada, meses de espera e, mesmo assim, muita gente que falta à consulta.**
- **Participantes:** Pacientes, Equipe do posto e Secretaria de Saúde.
- **Tamanho:** cerca de 25 ideias, 3 temas (marcação e faltas, trabalho da equipe, cuidado com os pacientes), 3 objetivos, 4 questões estratégicas e 6 opções.
- **Objetivos:** "atender no tempo certo ... esperar meses por uma consulta", "cuidar primeiro de quem mais precisa ... atender quem chega primeiro" e "ter uma equipe descansada e motivada ... equipe esgotada".
- **Opções (exemplos):** "lembrar o paciente por mensagem na véspera", "marcar por telefone ... madrugar na fila", "chamar a lista de espera quando alguém desmarca" e "marcar mais pacientes por turno".
- **Um círculo que se reforça, para o mal:** a espera longa pode levar a mais faltas (a pessoa esquece ou já resolveu de outro jeito), que podem levar a horários perdidos, que podem levar a uma espera ainda mais longa.
- **Um dilema:** marcar mais pacientes por turno pode encurtar a espera (ajuda a atender no tempo certo), mas também pode esgotar a equipe (atrapalha o terceiro objetivo).
- **Uma ideia repetida para juntar:** "muita gente falta à consulta" (Equipe do posto) e "as pessoas marcam e não aparecem" (Secretaria de Saúde).
- Só nomes e dados inventados.

## 8. Critérios de aceite

1. As 7 etapas abrem a qualquer momento, sem bloqueio, inclusive com o estudo vazio. Um estudo novo começa em branco.
2. É possível cadastrar, editar e apagar ideias, colar várias linhas de uma vez, e cada ideia guarda número, contraste e quem a disse.
3. A escada de perguntas cria ligações para cima e para baixo, inclusive com ideia nova.
4. Cada ligação pode ser comum ou negativa, pode ser invertida e aparece como frase para conferir. A ferramenta não aceita ligar uma ideia a ela mesma nem repetir uma ligação.
5. O mapa se desenha sozinho, com as setas para cima sempre que não houver círculo. As caixas podem ser arrastadas, a posição fica guardada, e "Arrumar sozinho" refaz o desenho.
6. O filtro por participante mostra só as ideias daquela pessoa.
7. Juntar duas ideias mantém as ligações, as duas frases e os donos, e pode ser desfeito.
8. As ideias soltas e as ilhas são apontadas.
9. Cada ideia pode ter papel e tema, e as sugestões de papel podem ser recusadas.
10. Domínio, centralidade, opções potentes, círculos e dilemas dão o resultado certo em mapas pequenos conferidos à mão, inclusive com setas negativas, com círculos e com objetivo a evitar.
11. Um mapa de 200 ideias continua respondendo sem travar. Se houver círculos demais, a ferramenta mostra os 20 mais curtos e avisa que há outros.
12. O acordo registra o apoio de cada participante por ação, sem soma nem nota.
13. Apagar algo usado em outra etapa gera aviso e confirmação.
14. O PDF e o Word saem com o estudo completo ou incompleto e listam as pendências. O Word abre no Word, no LibreOffice e no Google Docs, com tabelas de verdade e o mapa como imagem legível.
15. A guarda é automática no navegador, e dá para salvar e abrir o estudo em arquivo (`.soda.json`).
16. É um único arquivo HTML, que funciona sem internet e em navegadores a partir de 2017.
17. Nenhum dado sai do navegador: sem rastreadores, sem bibliotecas externas que enviem dados.
18. O exemplo preenche as 7 etapas e mostra pelo menos um círculo, um dilema e uma ideia juntada.
19. Toda a interface está em português.
20. **Para leigos:** cada etapa tem nome comum e pergunta-guia; cada passo tem selo com o termo técnico, "Como fazer, na prática" e "Saiba mais" recolhido; os avisos dizem o que fazer.
21. **Autoria:** a faixa e o bloco "Autores e textos originais" aparecem no Início, fechados; o relatório traz "Proposto por" e as referências completas.
22. **Tela inicial enxuta** e **explicação em cada etapa**, conforme o `PADROES.md` (conferido por teste).
23. **Sem travessões:** o arquivo não contém os caracteres de travessão nem de meia-risca (conferido por teste).

## 9. Desenvolvimento por etapas

| Etapa | Conteúdo |
|---|---|
| **A** | Estrutura (abas livres, guarda automática, arquivo), Início, etapas 1, 2 e 3, com o mapa desenhado sozinho e o relatório dessas partes. Ao final, já dá para fazer um mapa cognitivo completo de uma pessoa. |
| **B** | Etapas 4 e 5: juntar visões, ilhas, temas e papéis. |
| **C** | Etapas 6 e 7: análise e acordo, relatório completo em PDF e Word, exemplo completo e revisão final. O `/registro` para o INPI fica para o final do projeto. |

A parte mais trabalhosa é o **desenho do mapa**: com muitas ideias, as setas se cruzam. Por isso existem o arrastar, o destaque ao clicar e os mapas por tema.

## 10. Fora desta versão (anotado para a v2)

- Agrupamento automático das ideias em temas (Eden, 2004, seção 4.1, usa o coeficiente de Jaccard). Na v1, quem agrupa é o usuário.
- Simplificar o mapa automaticamente e analisar a sua forma (Eden, 2004, seções 4.6 e 4.7).
- Vários computadores no mesmo mapa ao mesmo tempo (os autores usam um programa próprio para isso nas reuniões).
- Transformar o texto de uma entrevista em mapa de forma automática.
- Importar arquivos do *Decision Explorer*.
- Levar os objetivos direto para o Guia VFT.
- Números de força nas setas ou simulação (isso é outro método, os mapas cognitivos *fuzzy*).

## 11. Privacidade (LGPD)

- Nada é coletado, enviado ou armazenado fora do navegador do usuário.
- A guarda automática fica só no navegador da pessoa e pode ser apagada com um botão.
- Participantes e responsáveis são registrados por papel ("Equipe do posto"), não por nome. O README e a etapa 2 lembram de **não colar trechos de entrevista que identifiquem alguém**, porque aqui se registra a fala das pessoas.
- O exemplo e os testes usam apenas dados fictícios.

## 12. Decisões do professor

- **21/12/2026:** pedido do professor: "Quero sim a Spec do soda". Pasta `06-guia-soda/` (próximo número livre). Padrões do `PADROES.md` aplicados desde o início.
- **21/12/2026:** exemplo fictício escolhido pelo professor: **filas e faltas no posto de saúde** ✔ (em vez do desperdício na central de alimentos ou dos atrasos de uma transportadora).
- **21/12/2026:** o professor enviou o artigo de Eden (2004). A etapa 6 foi conferida e ajustada: círculos primeiro, centralidade sem parar no terceiro passo, dilemas atribuídos ao autor, objetivo a evitar e limite de 200 ideias (era 100).
- **21/12/2026:** spec aprovada pelo professor: "Aprovado. Pode construir" ✔. Valem as propostas que já estavam nela: até 8 participantes, até 200 ideias, temas criados pelo usuário e acordo sem soma.
