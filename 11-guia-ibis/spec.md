# Spec: 11 · Guia IBIS (mapa de questões e mapeamento de diálogo)

**Status:** aprovada pelo professor em 22/12/2026. Versão 1.0 construída no mesmo dia.
**Pasta:** `/11-guia-ibis/`

---

## 1. O que é

É uma ferramenta no navegador que organiza uma discussão difícil num **mapa de perguntas, respostas e argumentos**. O método é o **IBIS** (*Issue-Based Information System*, sistema de informação baseado em questões), criado por Werner Kunz e Horst Rittel em 1970. Jeff Conklin levou o IBIS para dentro das reuniões, com o mapa desenhado à vista de todos, e chamou isso de **mapeamento de diálogo** (*Dialogue Mapping*).

A ideia central é que muita discussão anda em círculos porque cada pessoa responde a uma pergunta diferente, sem perceber. O IBIS separa tudo o que se diz em três peças:

| Peça | O que é | Exemplo |
|---|---|---|
| **Pergunta** (*questão*) | O que precisa ser respondido. Termina com "?". | "Como reduzir a fila do caixa?" |
| **Resposta** (*posição ou ideia*) | Uma resposta possível, escrita sem defender nem atacar. | "Abrir mais um caixa no almoço" |
| **Argumento** (*pró ou contra*) | A razão a favor (+) ou contra (-) uma resposta. | "+ A fila só é grande das 12h às 13h" |

E há uma regra de encaixe simples: a resposta se liga a **uma pergunta**, o argumento se liga a **uma resposta**, e uma pergunta nova pode nascer **de qualquer peça**.

O resultado é um **mapa da discussão**, que se lê da esquerda para a direita, com as **decisões marcadas**, os motivos de cada uma e a lista do que **ainda está em aberto**.

**A ferramenta não decide, não dá nota e não conta votos.** Dez argumentos fracos não valem mais que um forte. Quem escolhe é o grupo, e o mapa guarda o porquê.

**A ferramenta serve para qualquer discussão**: de empresa, órgão público, escola, associação, equipe de projeto ou pesquisa. O estudo começa sempre **em branco**. O caso da seção 7.9 é só um exemplo, que aparece quando o usuário clica em **Carregar exemplo**.

## 2. Para quem

- **Quem conduz reuniões** em que o assunto volta sempre ao mesmo ponto.
- **Gestores e equipes de projeto** que precisam lembrar, meses depois, por que decidiram daquele jeito.
- **Estudantes de graduação e pós** que estão aprendendo PO soft e estruturação de problemas.
- **Pesquisadores** que querem organizar um debate a partir de entrevistas, atas ou textos.
- Serve para um grupo reunido ou para **uma pessoa sozinha**. No segundo caso, o nome certo é **mapeamento de questões** (*Issue Mapping*), porque o mapeamento de diálogo só existe com um grupo conversando. O relatório usa o nome certo em cada caso.
- Pensada para o **usuário mais leigo**: quem nunca leu Rittel ou Conklin deve conseguir usar a ferramenta sem ler os livros antes.

## 3. Por que

Atas registram o que foi decidido, mas costumam perder as alternativas e as razões. Programas de mapa mental aceitam qualquer ligação e não ajudam a separar pergunta, resposta e argumento. A ferramenta:

- **só aceita ligações que fazem sentido** no método, e explica o porquê quando uma não serve;
- ajuda a **escrever boas perguntas**, abertas e sem solução escondida;
- tem um **modo reunião**, para anotar enquanto as pessoas falam;
- **desenha o mapa sozinha**;
- mostra os **buracos da conversa**: pergunta sem resposta, resposta só com elogios, dúvida que ninguém foi conferir;
- registra a decisão com o **motivo** e com as **objeções que ficaram**;
- produz um **relatório organizado e bem documentado**, em PDF e em Word.

**Diferença para os guias parecidos:**

| Guia | O que organiza | Quando escolher |
|---|---|---|
| **IBIS** | A **conversa**: perguntas, respostas e razões | A discussão anda em círculos, ou ninguém lembra por que se decidiu |
| **SODA** | O **modo de pensar** das pessoas: ideias que levam a objetivos | É preciso entender como cada um vê o problema |
| **SAST** | O que **cada lado supõe** | Já existem dois ou mais planos opostos |
| **VFT** | Os **valores** e objetivos | É preciso saber o que se quer antes de buscar opções |

## 4. Princípio central: navegação livre

Uma conversa de verdade não segue etapas. Alguém dá a resposta antes de a pergunta existir, e outra pessoa muda de assunto no meio.

- As 7 etapas ficam em **abas sempre visíveis**, e dá para entrar em qualquer uma a qualquer momento.
- **Não há etapa bloqueada.** O relatório sai mesmo com etapas vazias.
- O botão **"Modo reunião"** aparece em todas as etapas. Quem prefere pode fazer o mapa inteiro por ele.
- As etapas 2, 3, 4 e 5 mexem no **mesmo mapa**. O que se escreve em uma aparece nas outras.
- Cada aba mostra um **status** (vazio / em andamento / preenchido), só como informação.
- Os botões "← anterior / Próximo →" são sugestão, não obrigação.
- O Início traz um aviso curto: *"Se uma resposta surgir antes da pergunta, anote a resposta e descubra depois que pergunta ela responde."*
- Apagar uma peça que tem outras ligadas a ela gera **aviso** com a lista do que sai junto, e só acontece com confirmação. Dá para mover as outras antes.

## 5. Amigável para leigos

1. **Cada etapa tem um nome comum e uma pergunta-guia.** O nome técnico aparece menor, ao lado:

   | Na tela | Nome do método | Pergunta-guia |
   |---|---|---|
   | 1 · O que está em discussão? | Questão-raiz (*root question*) | "Que pergunta, se fosse respondida, resolveria esta conversa?" |
   | 2 · Que outras perguntas existem? | Tipos de questão (*question types*) | "O que precisamos saber, combinar ou entender antes?" |
   | 3 · Que respostas estão na mesa? | Posições ou ideias (*positions, ideas*) | "Que respostas são possíveis, inclusive as que não nos agradam?" |
   | 4 · O que há a favor e contra? | Argumentos (*pros and cons*) | "Por que sim? Por que não?" |
   | 5 · O mapa mostra a conversa toda? | Validação do mapa (*validation*) | "Todos se reconhecem neste mapa? O que está faltando?" |
   | 6 · O que já dá para decidir? | Decisão (*decision*) | "Que resposta o grupo se compromete a fazer dar certo?" |
   | 7 · O que fica em aberto? | Questões abertas e próximos passos | "Quem vai buscar a resposta, e até quando?" |

2. **Passos numerados dentro de cada etapa**, com **perguntas em português comum**, o termo técnico num selo pequeno, **"Como fazer, na prática"** com um exemplo curto e **"Saiba mais"** recolhido.
3. **As palavras "deôntica", "instrumental" e "criterial"** ficam no selo, no "Saiba mais" e no glossário. Na tela, os tipos têm nome comum (seção 7.2).
4. **As peças nunca se distinguem só pela cor**: a pergunta leva "?", a resposta leva uma lâmpada e a letra R, e os argumentos levam "+" ou "-".
5. **Não poluir a tela:** ramos do mapa abrem e fecham com um clique.
6. **Avisos que explicam o que fazer** (ex.: "Esta pergunta só aceita sim ou não. Tente começar por 'o que', 'como' ou 'quem', e deixe a solução como uma das respostas.").
7. **Glossário** acessível em todas as etapas e também no relatório.
8. **Termos explicados na primeira vez que aparecem**: questão-raiz, posição, argumento, critério, mapeador.
9. **Tela inicial enxuta** (padrão de todas as ferramentas): só boas-vindas curtas, título do estudo e botão **"Começar pela etapa 1 →"**. Sem frase de efeito no cabeçalho.
10. **"O que é esta etapa?" e "Explicação mais detalhada"** (padrão de todas as ferramentas): caixa curta no alto e, abaixo dela, o link fechado com **Para que serve**, **Como fazer**, **um ponto próprio da etapa** e **Cuidado**. Conteúdo previsto:

    | Etapa | Ponto próprio | Cuidado (erro mais comum) |
    |---|---|---|
    | 1 · Em discussão | O mapa **sempre começa por uma pergunta**, nunca por um argumento. Um assunto ("o orçamento") ainda não é uma pergunta. | Pôr a solução dentro da pergunta ("Como convencer todos a mudar de sistema?"). Pergunte pelo problema e ponha a solução como resposta. |
    | 2 · Outras perguntas | Perguntas de tipos diferentes pedem conversas diferentes. Uma pergunta **de fato** se resolve **indo conferir**, e não debatendo. | Juntar duas perguntas numa só, com "e" ou "ou". Separe. |
    | 3 · Respostas | A resposta é **neutra**. Não importa quem falou: o mapa guarda a ideia, e não o nome. Assim ela pode ser discutida sem virar briga. | Trazer a justificativa junto ("um 0800, porque é mais simpático"). O que vem depois do "porque" é um argumento. |
    | 4 · A favor e contra | Aqui, e só aqui, cabe a **opinião**. Se alguém duvida de um argumento, a dúvida vira uma **pergunta** ligada a ele. | Marcar como "contra" uma frase só porque tem "não". "Não exige treinamento" é a favor. |
    | 5 · O mapa | Quem anota **escuta, supõe o que a pessoa quis dizer, escreve e confere com ela**. Um mapa que o grupo não conferiu não é do grupo. | Transcrever tudo palavra por palavra, ou cuidar mais do desenho que da conversa. |
    | 6 · Decidir | A decisão é **uma das respostas do mapa, marcada pelo grupo**. Para Conklin, a melhor decisão é a que tem o compromisso mais amplo e mais profundo em fazê-la dar certo. | Contar prós e contras como se fossem votos. O IBIS não é uma máquina de decidir. |
    | 7 · Em aberto | O método não tem regra de parada. O grupo para quando a conversa já basta para agir, e o mapa pode ser reaberto. | Fechar a reunião sem dizer quem vai conferir as perguntas de fato. A mesma dúvida volta na reunião seguinte. |

11. **Nenhum travessão nos textos** (padrão de todas as ferramentas). Em células vazias de tabelas, usar "-".

## 6. Autoria e texto-base do método

- **Faixa de autoria** (dentro do bloco fechado "O que é o IBIS?" do Início): *"IBIS, método proposto por Werner Kunz e Horst Rittel (1970). O uso em reuniões, chamado mapeamento de diálogo, é de Jeff Conklin (2006)."*
- **Bloco "Autores e textos originais do método"** no Início, fechado até o usuário clicar, com uma frase sobre o que cada obra trouxe:
  - **A origem, de graça:** KUNZ, W.; RITTEL, H. W. J. *Issues as elements of information systems*. Berkeley: Institute of Urban and Regional Development, University of California, 1970. (Working Paper, 131). Disponível em: https://escholarship.org/uc/item/5cj786v8.
  - **O uso em projetos, de graça:** NOBLE, D.; RITTEL, H. W. J. *Issue-based information systems for design*. Berkeley: Institute of Urban and Regional Development, University of California, 1988. Disponível em: https://escholarship.org/uc/item/4qt7f1vm.
  - **Os problemas para os quais ele foi pensado:** RITTEL, H. W. J.; WEBBER, M. M. Dilemmas in a general theory of planning. *Policy Sciences*, v. 4, p. 155-169, 1973. DOI: 10.1007/BF01405730.
  - **A primeira versão com mapa na tela do computador:** CONKLIN, J.; BEGEMAN, M. L. gIBIS: a hypertext tool for exploratory policy discussion. *ACM Transactions on Information Systems*, v. 6, n. 4, p. 303-331, 1988. DOI: 10.1145/58566.59297.
  - **O livro de referência do mapeamento de diálogo:** CONKLIN, J. *Dialogue mapping*: building shared understanding of wicked problems. Chichester: Wiley, 2006. (Cap. 4, o IBIS; cap. 5, o ciclo de escuta; cap. 6, os tipos de questão; cap. 8, os limites; cap. 9, as decisões.)
  - **O capítulo sobre o IBIS, de graça:** CONKLIN, J. *IBIS*: a tool for all reasons. CogNexus Institute. Disponível em: http://www.cognexus.org/IBIS-A_Tool_for_All_Reasons.pdf.
  - **Dez anos de uso numa empresa:** CONKLIN, J. Dialog mapping: reflections on an industrial strength case study. In: KIRSCHNER, P. A.; BUCKINGHAM SHUM, S. J.; CARR, C. S. (ed.). *Visualizing argumentation*. London: Springer, 2003. p. 117-136. DOI: 10.1007/978-1-4471-0037-9_6.
  - **As dificuldades do método:** ISENMANN, S.; REUTER, W. D. IBIS: a convincing concept... but a lousy instrument? In: *Proceedings of the 2nd Conference on Designing Interactive Systems*. New York: ACM, 1997. DOI: 10.1145/263552.263602.
  - **Quinze anos depois:** BUCKINGHAM SHUM, S. J. et al. Hypermedia support for argumentation-based rationale: 15 years on from gIBIS and QOC. In: *Rationale management in software engineering*. Berlin: Springer, 2006. p. 111-132. DOI: 10.1007/978-3-540-30998-7_5.
  - **Uso em projetos e organizações:** CULMSEE, P.; AWATI, K. *The heretic's guide to best practices*. Bloomington: iUniverse, 2013. caps. 7 e 8.
  - **Em português, de graça:** NASCIMENTO, M. S. Estratégias e ferramentas visuais para solução de problemas wicked. *Educação Gráfica*, v. 20, n. 2, p. 96-114, 2016. E FUMAGALLI, L. C. *Um mecanismo de recuperação de design rationale em documentos na web*. 2005. Dissertação (Mestrado), ICMC, Universidade de São Paulo, São Carlos, 2005.
- **Links clicáveis:** pelo DOI ou pelo endereço quando existem; nas outras, busca no Google Acadêmico. Só abrem ao clicar.
- **No relatório:** a linha "Proposto por" em cada capítulo, e referências em ABNT com link.
- **Em que esta spec se apoia (22/12/2026):** textos abertos, consultados por leitura assistida, e não página a página:
  - o capítulo de Conklin sobre o IBIS: as três peças, as regras de encaixe, a resposta neutra, a decisão como resposta marcada e os erros comuns;
  - o guia de campo do IBIS (CogNexus, 2010): como escrever perguntas abertas e simples, sem solução escondida, e o mapa em forma de texto recuado;
  - Conklin e Begeman (1988, a versão apresentada em congresso): as ligações permitidas, a falta de regra de parada e as dificuldades de quem usou;
  - Conklin (2003), sobre o caso da empresa de energia: o que fez o uso pegar ou não pegar;
  - outros textos de Conklin no site do CogNexus Institute: a condução da reunião, a conferência com quem falou e a diferença entre mapear questões e mapear diálogo;
  - a resenha do livro de 2006 feita por Kailash Awati: os sete tipos de questão, o ciclo de escuta, a pergunta maior por trás da raiz e os limites;
  - um resumo do artigo de Isenmann e Reuter (1997);
  - Fumagalli (2005): os termos em português (questão, posição, argumento).
- **O que não foi lido:** o livro de Conklin (2006), que é pago. O texto de **Kunz e Rittel (1970)** e o de Noble e Rittel (1988) são gratuitos, mas são imagens digitalizadas, e daqui só se conseguiu ver a ficha e citações feitas por outros autores. **O mais útil para conferir a spec é o de 1970**, que qualquer pessoa pode baixar pelo link, e depois os **capítulos 6 e 9 de Conklin (2006)**.
- **Um ponto em que as fontes não concordam:** os tipos de questão. A resenha do livro de 2006 lista sete, incluindo "partes interessadas". Uma apresentação do CogNexus Group (2013) também lista sete, mas troca esse tipo por "explicativa" (por que é assim?). O capítulo de 2003 fala em cerca de cinco. A ferramenta segue os sete do livro e trata o "por que é assim?" como pergunta de contexto.
- **Críticas ao método, ditas na tela e no relatório:** exige treino de quem anota; pode deixar a reunião mais lenta; quebrar a fala em pedaços faz perder o fio da história; não diz quando a discussão terminou nem qual resposta é melhor. Não é indicado quando a decisão já foi tomada por alguém de cima ou quando o conflito é pessoal.

## 7. O que a ferramenta faz

### 7.0 Início
- **Aberto:** só o cartão de boas-vindas: "Bem-vindo ao Guia IBIS", uma frase ("Um passo a passo para organizar uma discussão em perguntas, respostas e argumentos, método de Werner Kunz e Horst Rittel, levado às reuniões por Jeff Conklin."), o campo **Título do estudo** e o botão **"Começar pela etapa 1 →"**.
- **Fechados, abrem com um clique:** "O que é o IBIS?" (explicação curta, figura com as três peças e os encaixes, e faixa de autoria), "Como usar" (numa reunião, sozinho ou a partir de uma ata), "Autores e textos originais do método" e "Glossário".
- Botões: **Carregar exemplo**, **Resetar**, **Salvar arquivo**, **Abrir arquivo**, **Apagar dados deste navegador**, e o link **"← Todos os guias"**.
- Nome do autor opcional e fora da guarda automática, como nas outras ferramentas.

### 7.1 O que está em discussão? (Questão-raiz)
1. **Qual é o assunto?**: uma ou duas frases, do jeito que as pessoas falam.
2. **Transformar em pergunta** (*questão-raiz*): a ferramenta oferece começos prontos ("O que devemos fazer sobre...?", "Como podemos...?") e confere a pergunta (ver "Conferência das perguntas", na seção 7.2).
3. **Abrir uma pergunta fechada**: se o grupo chegou com "Devemos proibir X?" ou "A ou B?", um botão ajuda a escrever a pergunta aberta e leva as soluções para a lista de respostas.
4. **Há uma pergunta maior por trás desta?** (*movimento para a esquerda*): se houver, ela vira a nova raiz, e a antiga passa a ser filha dela. Pode ser feito a qualquer momento, sem perder nada.
5. **Quem participa e como o estudo está sendo feito?**: até 8 participantes, por papel, e se é uma reunião, entrevistas, documentos ou uma pessoa sozinha.
6. **Este método serve para o caso?**: duas perguntas de sim ou não ("A decisão ainda está em aberto?" e "As pessoas aceitam conversar?"). Se alguma resposta for não, a ferramenta explica o limite e sugere outro guia (o Drama Theory, quando há confronto; o CSH, quando o problema é de poder), mas não bloqueia.

### 7.2 Que outras perguntas existem? (Tipos de questão)
1. **Sete tipos de pergunta**, cada um com um cartão, um exemplo e um botão para acrescentar:

   | Na tela | Nome técnico | Serve para | Começo sugerido |
   |---|---|---|---|
   | **O que fazer?** | Deôntica | Escolher um rumo | "O que devemos fazer sobre...?" |
   | **Como fazer?** | Instrumental | Pôr uma resposta em prática | "Como vamos...?" |
   | **O que é importante?** | De critério | Dizer o que uma boa resposta precisa ter | "O que uma boa solução precisa garantir?" |
   | **O que isto quer dizer?** | Conceitual | Combinar o sentido de uma palavra | "O que entendemos por...?" |
   | **O que é verdade?** | De fato | Descobrir um dado | "Quanto...?", "Quantos...?", "O que aconteceu...?" |
   | **Como chegamos aqui?** | De contexto | Entender de onde veio o assunto | "Por que isto apareceu agora?" |
   | **Quem?** | De partes interessadas | Lembrar quem é afetado e quem decide | "Quem precisa ser ouvido?" |

2. **De onde ela nasce?**: cada pergunta é ligada à raiz ou a qualquer outra peça do mapa (pergunta, resposta ou argumento).
3. **Conferência das perguntas**, com avisos que o usuário pode ignorar:
   - não termina com "?";
   - só aceita sim ou não (começa com "devemos", "vale a pena", "é possível", "será que"...);
   - junta duas perguntas ou oferece opções (" ou ", " e como", " e quem");
   - pede vantagens e desvantagens, que já têm lugar nos argumentos;
   - tem mais de 20 palavras.
4. **A pergunta tem uma solução escondida?**: lembrete no "Saiba mais", com exemplo. A ferramenta não tenta adivinhar isso.

### 7.3 Que respostas estão na mesa? (Posições ou ideias)
1. **Uma pergunta por vez**, com as respostas dela embaixo. Dá para **colar várias linhas** de uma vez.
2. **"E se nenhuma destas servir?"**: convite para buscar mais uma resposta quando há menos de duas.
3. **Separar a justificativa**: se o texto tem "porque", "pois" ou "já que", um botão oferece dividir em resposta e argumento. O usuário confere antes.
4. **Resposta em forma de pergunta** ("E se a gente fizesse X?"): a ferramenta sugere escrever só "Fazer X".
5. **Esta resposta responde mesmo a esta pergunta?**: botão para mover a resposta para outra pergunta ou criar uma pergunta nova para ela.
6. As respostas **não registram quem falou**. A tela explica o motivo.

### 7.4 O que há a favor e contra? (Argumentos)
1. **Uma resposta por vez**, em duas colunas: **a favor (+)** e **contra (-)**.
2. **"Alguém discorda deste argumento?"**: cria uma pergunta ligada a ele (ex.: "Com que segurança dá para provar isso?").
3. **De onde vem isto?** (opcional): é um dado, uma experiência ou uma opinião, com espaço para a fonte. Entra no relatório.
4. **O lado que falta**: se só há argumentos de um lado, a pergunta aparece: "Quem é contra diria o quê?" (ou "quem é a favor").
5. A ferramenta **não soma** os argumentos nem compara as quantidades.

### 7.5 O mapa mostra a conversa toda? (Mapa e validação)
1. **O mapa**, desenhado sozinho, da esquerda para a direita: a raiz à esquerda, depois as respostas e os argumentos, com as setas apontando para a peça a que cada um responde. Dá para aproximar, afastar, abrir e fechar ramos, e clicar numa peça para editar, mover ou acrescentar algo.
2. **O mapa em texto**: a mesma conversa em linhas recuadas, com "?", "+" e "-". Serve para quem usa leitor de tela, para o celular e para copiar.
3. **Modo reunião** (tela cheia, para projetar): o mapa ocupa a tela e, embaixo, fica uma linha para anotar. Quem anota escreve, escolhe o tipo (pergunta, resposta, a favor, contra) e clica na peça a que aquilo se liga. Há atalhos de teclado, mostrados na tela.
4. **Notas sem lugar**: o que alguém disse e ainda não se sabe onde encaixar. Ficam numa lista ao lado e podem virar uma peça depois. Também recebem os comentários que mudam de assunto ou contestam a conversa inteira.
5. **Conferir com o grupo** (*validação*): a ferramenta lê ramo por ramo, em frases ("Para a pergunta..., temos três respostas. A primeira é... A favor dela...") e pergunta: **está certo**, **falta algo** ou **ainda não conferimos**.
6. **O que a conversa ainda não mostrou**: sinais, cada um com a regra escrita na tela e um botão que leva ao ponto:

   | Sinal | Regra |
   |---|---|
   | **C1 · Pergunta sem resposta** | Pergunta em aberto e sem nenhuma resposta |
   | **C2 · Só uma resposta** | Pergunta "o que fazer" ou "como fazer" com uma só resposta |
   | **C3 · Resposta sem argumento** | Resposta a "o que fazer" ou "como fazer" sem nenhum argumento |
   | **C4 · Só um lado** | Resposta a "o que fazer" ou "como fazer" só com argumentos a favor, ou só contra |
   | **C5 · Escolha com dúvida** | Resposta escolhida que tem, no ramo dela, uma pergunta ainda em aberto |
   | **C6 · Sem critério** | O mapa não tem nenhuma pergunta "o que é importante?" |
   | **C7 · Sem "quem"** | O mapa não tem nenhuma pergunta "quem?" |
   | **C8 · Nota sem lugar** | Há notas que ainda não entraram no mapa |

   Um sinal é um lembrete, e não um erro. O usuário pode dispensar cada um, com ou sem motivo.

### 7.6 O que já dá para decidir? (Decisão)
1. **Uma pergunta por vez**, com as respostas, os argumentos, os sinais do ramo e, ao lado, as respostas da pergunta "o que é importante?", para lembrar os critérios.
2. **Situação da pergunta**: **em aberto**, **respondida**, **adiada** ou **deixou de importar**.
3. **Situação de cada resposta**: **em jogo**, **escolhida** ou **descartada**. Uma pergunta pode ter mais de uma resposta escolhida.
4. **Registro da decisão**, para as perguntas "o que fazer" e "como fazer": por que esta resposta, **que objeções ficam** (a ferramenta já traz os argumentos contrários), quem decide (por papel) e **o que nos faria rever**.
5. **O grupo está pronto para decidir?**: quatro perguntas antes de marcar: Todos se reconhecem no mapa? Apareceu mais de uma resposta de verdade? As dúvidas que pesam foram conferidas? As pessoas se comprometem a fazer dar certo? São lembretes e não bloqueiam.
6. Uma resposta escolhida aparece **marcada no mapa** com borda dupla e a palavra "escolhida".
7. **Não há nota, votação nem ordem automática das respostas.**

### 7.7 O que fica em aberto? (Próximos passos)
1. **Lista montada sozinha** com as perguntas em aberto e as adiadas.
2. Para cada uma: **como vamos responder** (conferir um dado, ouvir alguém, testar em pequeno, conversar de novo), quem cuida (por papel) e até quando.
3. **O que fazer com as escolhas**: para cada resposta escolhida, o primeiro passo, o responsável e o prazo.
4. **Quando voltamos ao mapa?**: data ou situação que pede reabrir a conversa.
5. **Conferência final**, uma pergunta: "Quem não esteve na reunião entenderia, só pelo mapa, por que decidimos assim?"

### 7.8 Relatório em PDF e em Word
- Dois botões: **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"** (ver `PADROES.md`), com o gerador de `_comum/gerador-word.js`.
- Capa, sumário, um capítulo por etapa (com "Proposto por"), pendências, limites do método, glossário e referências em ABNT com link.
- **Figuras** (imagem PNG no Word): uma **visão geral** com as perguntas e respostas, e **uma figura por ramo**, com os argumentos, para a letra ficar legível na folha A4.
- **O mapa inteiro em texto recuado**, para citar em anexo.
- **Tabelas de verdade**: perguntas (com tipo e situação), respostas com argumentos a favor e contra, decisões com motivo e objeções, próximos passos.
- **As regras dos sinais C1 a C8 escritas por extenso**, para que qualquer pesquisador possa refazer.
- Usa os **nomes técnicos** do método, com o glossário no final. O que estiver vazio aparece como pendência.

### 7.9 Exemplo fictício (proposta, o professor escolhe)
O exemplo só serve para mostrar a ferramenta preenchida. Ele entra com **Carregar exemplo** e sai com **Resetar**.

**Curso de Engenharia de Produção da Universidade Vale do Sereno (fictícia): o que fazer sobre o uso de inteligência artificial nos trabalhos dos alunos?**

A reunião começou com a pergunta fechada "Proibimos ou liberamos?". A ferramenta ajuda a abri-la.

| Código | Peça | Liga-se a | Texto |
|---|---|---|---|
| P1 | Pergunta: o que fazer | raiz | O que o curso deve fazer sobre o uso de IA nos trabalhos dos alunos? |
| P2 | Pergunta: contexto | P1 | Por que este assunto apareceu agora? |
| R1 | Resposta | P2 | Uma turma entregou trabalhos quase iguais no semestre passado |
| P3 | Pergunta: significado | P1 | O que entendemos por "usar IA" num trabalho? |
| R2 | Resposta | P3 | Entregar texto, conta ou figura feitos por ela |
| R3 | Resposta | P3 | Qualquer consulta, até para corrigir o português |
| P4 | Pergunta: critério | P1 | O que uma boa regra precisa garantir? |
| R4 | Resposta | P4 | Que o aluno aprenda a matéria |
| R5 | Resposta | P4 | Que a regra seja a mesma para todos |
| R6 | Resposta | P4 | Que o professor consiga cumprir |
| P5 | Pergunta: quem | P1 | Quem precisa ser ouvido antes da regra? |
| R7 | Resposta | P5 | Os representantes dos alunos |
| R8 | Resposta | P5 | As empresas que recebem estagiários |
| P6 | Pergunta: fato | P1 | Quantos alunos já usam IA nos trabalhos? |
| R9 | Resposta | P1 | Proibir |
| A1 | A favor | R9 | É simples de explicar |
| A2 | Contra | R9 | Não há como provar quem usou |
| P7 | Pergunta: fato | A2 | Com que segurança um programa aponta um texto feito por IA? |
| R10 | Resposta | P1 | Permitir, com declaração de uso |
| A3 | A favor | R10 | Prepara o aluno para o que vai encontrar no trabalho |
| A4 | Contra | R10 | Quem usa mal pode não declarar |
| P8 | Pergunta: como fazer | R10 | Como será a declaração? |
| R11 | Resposta | P8 | Um parágrafo no fim do trabalho |
| A5 | A favor | R11 | Não cria formulário novo |
| A6 | Contra | R11 | Cada aluno escreve de um jeito |
| R12 | Resposta | P8 | Um quadro padrão, igual em todas as disciplinas |
| A7 | A favor | R12 | Facilita comparar |
| R13 | Resposta | P1 | Cada professor decide na sua disciplina |
| A8 | A favor | R13 | Respeita as diferenças entre as disciplinas |
| A9 | Contra | R13 | O aluno fica com uma regra em cada sala |
| R14 | Resposta | P1 | Mudar a avaliação, com mais defesa oral e trabalho em sala |
| A10 | A favor | R14 | Mostra o que o aluno sabe de fato |
| A11 | Contra | R14 | Toma muito tempo em turmas grandes |
| P9 | Pergunta: como fazer | A11 | Como fazer defesa oral numa turma de 60 alunos? |
| R15 | Resposta | P9 | Sortear alguns trabalhos para a defesa |

- **Nota sem lugar:** "E o uso de IA pelos professores, para corrigir?"
- **Situação das perguntas:** respondidas P1, P2, P3, P4, P5 e P8; em aberto P6, P7 e P9.
- **Escolhas:** em P1, R10 e R14 juntas; em P3, R2; em P8, R12. Em P2, P4 e P5, todas as respostas. Descartadas: R9, R13, R3 e R11.
- **Motivo da decisão em P1:** atende aos três critérios melhor que proibir, porque a proibição não pode ser conferida. **Objeção que fica:** quem usa mal pode não declarar. **O que nos faria rever:** o primeiro semestre mostrar que quase ninguém declara.
- **Sinais que aparecem:** C1 em P6 e P7; C2 em P9; C3 em R15; C4 em R12; C5 em R14; C8, pela nota sem lugar. C6 e C7 não aparecem. São 35 peças: 9 perguntas, 15 respostas e 11 argumentos. Encaixes e sinais conferidos por programa.
- **Próximos passos:** questionário anônimo com os alunos (P6); buscar estudos sobre os programas que apontam texto de IA (P7); testar o sorteio em uma disciplina (P9).
- **O que o exemplo mostra:** a pergunta "proibir ou liberar?" escondia outras. Quando o grupo combinou o que é "usar IA" e o que a regra precisa garantir, duas respostas que pareciam concorrentes passaram a andar juntas.
- Só nomes e dados inventados. O exemplo não defende uma posição sobre o assunto.

**Outras duas opções de exemplo:** o que fazer com o prédio da antiga estação de trem de uma cidade pequena, ou como organizar o trabalho a distância numa empresa depois que parte da equipe pediu para voltar ao escritório.

## 8. Critérios de aceite

1. As 7 etapas abrem a qualquer momento, sem bloqueio, inclusive com o estudo vazio. Um estudo novo começa em branco.
2. É possível cadastrar, editar, mover, colar em lote e apagar peças. Mudar um texto não apaga ligações nem situações.
3. **Regras de encaixe:** resposta só se liga a pergunta; argumento só se liga a resposta; pergunta se liga a qualquer peça. A ferramenta não aceita outra ligação, nem mover uma peça para dentro do próprio ramo, e explica o motivo.
4. O mapa tem sempre uma só raiz. Criar uma pergunta maior por trás dela mantém o mapa inteiro.
5. Abrir uma pergunta fechada cria a pergunta aberta e leva as soluções para as respostas, depois da conferência do usuário.
6. Os avisos de escrita aparecem nos casos previstos (seções 7.2 e 7.3) e podem ser ignorados.
7. Separar a justificativa cria a resposta e o argumento, sem perder texto.
8. O que é escrito nas etapas 2, 3 e 4 e no modo reunião aparece no mesmo mapa, na hora.
9. No modo reunião, dá para anotar uma peça e ligá-la só com o teclado.
10. O mapa se desenha sozinho com até 150 peças, sem sobreposição e sem travar. Ramos abrem e fecham, e a escolha fica guardada.
11. O mapa em texto traz as mesmas peças, na mesma ordem.
12. Os sinais C1 a C8 aparecem quando a regra manda e só então. Os do exemplo batem com a seção 7.9. Um sinal dispensado não volta, a menos que a peça mude de situação.
13. Uma pergunta aceita mais de uma resposta escolhida. A escolha aparece no mapa, na etapa 7 e no relatório.
14. Não aparece nota, soma de argumentos, votação nem ordem automática em lugar nenhum.
15. A ferramenta não pede nem guarda quem disse cada coisa.
16. A lista do que fica em aberto se atualiza sozinha, sem apagar o que o usuário escreveu.
17. Apagar uma peça com outras ligadas a ela gera aviso, com a lista do que sai junto, e confirmação.
18. O PDF e o Word saem com o estudo completo ou incompleto e listam as pendências. O Word abre no Word, no LibreOffice e no Google Docs, com tabelas de verdade e figuras legíveis.
19. A guarda é automática no navegador, e dá para salvar e abrir o estudo em arquivo (`.ibis.json`).
20. É um único arquivo HTML, que funciona sem internet e em navegadores a partir de 2017.
21. Nenhum dado sai do navegador: sem rastreadores, sem bibliotecas externas que enviem dados.
22. Toda a interface está em português. As peças e as situações se distinguem por sinal, letra ou palavra, e não só por cor.
23. **Para leigos:** cada etapa tem nome comum e pergunta-guia; cada passo tem selo com o termo técnico, "Como fazer, na prática" e "Saiba mais" recolhido; os avisos dizem o que fazer.
24. **Autoria:** a faixa e o bloco "Autores e textos originais" aparecem no Início, fechados; o relatório traz "Proposto por" e as referências completas.
25. **Tela inicial enxuta**, **explicação em cada etapa** e link **"← Todos os guias"**, conforme o `PADROES.md` (conferido por teste).
26. **Sem travessões:** o arquivo não contém os caracteres de travessão nem de meia-risca (conferido por teste).
27. O guia entra na tela inicial da suíte, com imagem e relatório de exemplo.

## 9. Desenvolvimento por etapas

| Etapa | Conteúdo |
|---|---|
| **A** | Estrutura (abas livres, guarda automática, arquivo), Início, etapas 1 a 4, com as regras de encaixe e os avisos de escrita. |
| **B** | Etapa 5: mapa desenhado sozinho, mapa em texto, modo reunião, validação e sinais. |
| **C** | Etapas 6 e 7, relatório completo em PDF e Word, exemplo, tela inicial da suíte e revisão final. O `/registro` para o INPI fica para o final do projeto. |

**O que se aproveita dos outros guias:** a estrutura das abas, a guarda, o relatório e o destaque ao clicar. **O que é novo:** o desenho em árvore deitada e o modo reunião, que são a parte mais trabalhosa.

## 10. O que é da ferramenta, e não do método

Fica escrito na tela ("Saiba mais") e no relatório:
- a divisão em **7 etapas**. O IBIS e o mapeamento de diálogo seguem a conversa, sem etapas fixas;
- os **sinais C1 a C8** e as regras deles;
- as **quatro perguntas antes de decidir**. Conklin tem uma lista própria no livro, que não foi lida;
- as situações das perguntas e das respostas (o método original fala só em resolver a questão ou marcar a resposta escolhida);
- a origem do argumento (dado, experiência ou opinião), o registro de objeções e o "o que nos faria rever";
- os avisos automáticos de escrita e os limites de quantidade.

## 11. Fora desta versão (anotado para a v2)

- **Várias pessoas no mesmo mapa ao mesmo tempo**, cada uma no seu computador. Pede servidor.
- A mesma peça em dois lugares do mapa, e ligações extras entre ramos ("veja também"). As outras ligações do IBIS original, como generalizar e substituir, também ficam para depois.
- Vários mapas ligados entre si num mesmo estudo.
- Quadro de respostas por critérios. É assunto para uma ferramenta de MCDA.
- Mandar as respostas para o Guia SCA ou para o Guia VFT.
- Abrir arquivos de programas como o Compendium.

## 12. Privacidade (LGPD)

- Nada é coletado, enviado ou armazenado fora do navegador do usuário.
- A guarda automática fica só no navegador da pessoa e pode ser apagada com um botão.
- Participantes e responsáveis são registrados por papel ("Coordenador do curso"), não por nome. O mapa não guarda quem disse o quê.
- O exemplo e os testes usam apenas dados fictícios.

## 13. Decisões do professor

- **21/12/2026:** pedido do professor: implementar seis guias novos para fechar a versão 1 da suíte. O IBIS é o quarto. Pasta `11-guia-ibis/`. Padrões do `PADROES.md` aplicados desde o início.
- **22/12/2026:** spec aprovada, com o exemplo do uso de IA nos trabalhos dos alunos.

**Ajustes feitos na construção:** o que está no ramo de uma pergunta que deixou de importar não gera sinal. No mapa, cada peça fica no alto da sua faixa, para a pergunta de partida aparecer logo ao abrir. No relatório, o mapa vira uma visão geral (perguntas e respostas) e uma figura por ramo com argumentos.
