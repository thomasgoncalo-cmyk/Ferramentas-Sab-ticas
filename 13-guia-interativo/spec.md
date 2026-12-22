# Spec: 13 · Guia Planejamento Interativo (desenhar o ideal e planejar de trás para frente)

**Status:** aprovada pelo professor em 22/12/2026. Versão 1.0 construída no mesmo dia.
**Pasta:** `/13-guia-interativo/`

---

## 1. O que é

É uma ferramenta no navegador que ajuda um grupo a **desenhar como a organização deveria ser** e, a partir desse desenho, **planejar de trás para frente** até chegar ao que se faz na segunda-feira. O método é o **Planejamento Interativo** (*Interactive Planning*), de Russell Ackoff, e o seu coração é o **desenho idealizado** (*idealized design*).

A ideia cabe em quatro passos:

1. **Ver o desastre:** para onde a organização vai se ninguém mudar nada.
2. **Começar do zero:** imaginar que ela foi destruída ontem à noite, com o mundo em volta intacto, e desenhar a que o grupo colocaria no lugar **hoje**.
3. **Medir a distância** entre o desenho e a realidade.
4. **Fechar a distância**, do fim para o começo: ações, recursos, prazos e acompanhamento.

| Peça | O que é | Exemplo (seção 7.9) |
|---|---|---|
| **Desastre anunciado** (*mess* e cenário de referência) | O futuro que já está dentro do presente | "Em 5 anos, o leite não paga a fábrica" |
| **Qualidade desejada** (*especificação*) | O que queremos que o novo sistema tenha | "O produtor sabe antes quanto vai receber" |
| **Peça do desenho** (*design*) | Como o novo sistema faz isso acontecer | "Preço por qualidade, divulgado no mês anterior" |
| **Lacuna** (*gap*) | A distância entre hoje e o desenho | "Hoje o preço só sai depois da entrega" |
| **Meio** (*means*) | O que se faz para fechar a lacuna | "Contratar a análise do leite" |

**Um ponto que costuma surpreender:** Ackoff não pede o futuro ideal daqui a dez anos. Pede o que o grupo queria ter **agora**, se pudesse ter qualquer coisa. O futuro entra depois, como o tempo necessário para chegar perto. A ferramenta explica isso logo na abertura da etapa 3.

**A ferramenta não diz se o desenho é bom.** Ela organiza o raciocínio, faz as contas de prazo e de recursos e mostra o que ficou solto. Quem decide é o grupo.

**A ferramenta serve para qualquer sistema que alguém possa redesenhar**: empresa, setor, curso, cooperativa, hospital, órgão público, associação ou serviço. O estudo começa sempre **em branco**. O caso da seção 7.9 é só um exemplo, que aparece quando o usuário clica em **Carregar exemplo**.

## 2. Para quem

- **Equipes e gestores** que já consertaram muitos problemas soltos e sentem que o conjunto continua ruim.
- **Organizações que vão se reinventar**, ou nascer do zero.
- **Estudantes de graduação e pós** que estão aprendendo PO soft e planejamento.
- **Pesquisadores** que precisam documentar a aplicação do método num artigo, dissertação ou tese.
- Serve para um grupo ou para uma pessoa sozinha, mas Ackoff insiste na participação: quem planeja aprende mais do que quem recebe o plano pronto.
- Pensada para o **usuário mais leigo**: quem nunca leu Ackoff deve conseguir usar a ferramenta sem ler os livros antes.

## 3. Por que

Planos comuns partem do presente e tiram defeitos, um a um. Ackoff avisa que **livrar-se do que não se quer não garante chegar ao que se quer**. O problema prático é que o método gera muitas listas ligadas entre si, e em papel as ligações se perdem. A ferramenta:

- projeta os números de hoje e **mostra quando a situação aperta**, se nada mudar;
- lembra as **regras do desenho idealizado** na hora de desenhar;
- liga tudo: ameaça, qualidade, peça do desenho, lacuna, meio, recurso e responsável;
- **calcula de trás para frente** até quando cada ação precisa começar;
- compara os **recursos** necessários com os disponíveis, período a período;
- guarda **o que se esperava** de cada ação, para comparar depois com o que aconteceu;
- produz um **relatório organizado e bem documentado**, em PDF e em Word.

### 3.1 Qual a diferença para os outros guias?

**Em uma frase:** o Planejamento Interativo pergunta *"se pudéssemos começar de novo hoje, o que faríamos, e como chegar lá?"*.

| Guia | Pergunta central | Escolha este quando |
|---|---|---|
| **Planejamento Interativo** | O que colocaríamos no lugar, e que passos nos levam até lá? | O grupo pode redesenhar o sistema e quer sair com um plano completo |
| **SSM** | Que visões existem sobre esta situação, e que mudanças todos aceitam? | As pessoas ainda enxergam a situação de modos muito diferentes |
| **Robustness** | Que primeiro passo deixa mais portas abertas? | O futuro é muito incerto e é cedo para fixar um destino |
| **Análise Morfológica** | Que formas isto pode ter? | Falta conhecer as opções antes de desenhar |
| **VFT** | O que valorizamos, e que alternativas isso sugere? | Há uma decisão a tomar, e não um sistema inteiro a refazer |

**O par mais fácil de confundir é com o SSM.** Os dois comparam um modelo com a realidade. No SSM, os modelos servem para **provocar a conversa**, e há um para cada visão. Aqui, o desenho é **um só, construído pelo grupo**, e é o destino de verdade.

Esta comparação foi feita para a suíte. Fica no Início, em bloco fechado, com link para cada guia.

## 4. Princípio central: navegação livre

Ackoff diz que as fases dependem umas das outras, costumam andar ao mesmo tempo e **nunca terminam**. O plano é como uma foto de um filme. Por isso:

- As 7 etapas ficam em **abas sempre visíveis**, e dá para entrar em qualquer uma a qualquer momento.
- **Não há etapa bloqueada.** O relatório sai mesmo com etapas vazias.
- Cada aba mostra um **status** (vazio / em andamento / preenchido), só como informação.
- Mudar um texto **não desfaz** as ligações entre as peças.
- Mudar um prazo ou uma duração **refaz as contas na hora**.
- Apagar algo que já tem ligações gera **aviso** com a lista do que fica solto, e só acontece com confirmação.
- O Início traz um aviso curto: *"O desenho nunca fica pronto. Volte a ele sempre que o grupo aprender algo novo."*

## 5. Amigável para leigos

1. **Cada etapa tem um nome comum e uma pergunta-guia.** O nome técnico aparece menor, ao lado:

   | Na tela | Nome do método | Pergunta-guia |
   |---|---|---|
   | 1 · O que temos hoje? | Análise do sistema (*systems analysis*) | "Como isto funciona, e quem é afetado?" |
   | 2 · E se nada mudar? | Formulação da bagunça (*formulating the mess*) | "Como vamos nos destruir, se continuarmos assim?" |
   | 3 · E se começássemos do zero? | Desenho idealizado (*idealized design*) | "O que colocaríamos no lugar, hoje?" |
   | 4 · O que falta? | Lacunas, no planejamento dos fins (*ends planning*) | "Qual a distância entre o desenho e a realidade?" |
   | 5 · Como chegar lá? | Planejamento dos meios (*means planning*) | "O que precisa estar pronto antes disto?" |
   | 6 · Com que recursos? | Planejamento dos recursos (*resource planning*) | "Do que precisamos, o que temos, e o que fazer com a diferença?" |
   | 7 · Quem faz, e como saber se deu certo? | Implementação e controle (*design of implementation and controls*) | "Quem faz o quê, até quando, e o que esperamos que aconteça?" |

2. **Passos numerados dentro de cada etapa**, com **perguntas em português comum**, o termo técnico num selo pequeno, **"Como fazer, na prática"** com um exemplo curto e **"Saiba mais"** recolhido.
3. **Códigos simples** em todas as telas: A (ameaça), Q (qualidade desejada), D (peça do desenho), L (lacuna) e M (meio). O texto aparece sempre ao lado do código.
4. **As contas aparecem em palavras**: "Para o queijo sair no mês 30, os tanques precisam começar até o fim do mês 4".
5. **Avisos que explicam o que fazer** (ex.: "Nenhuma ação fecha a lacuna L3. Crie um meio na etapa 5 ou explique por que ela vai esperar.").
6. **Glossário** acessível em todas as etapas e também no relatório.
7. **Tela inicial enxuta** (padrão de todas as ferramentas): só boas-vindas curtas, título do estudo e botão **"Começar pela etapa 1 →"**. Sem frase de efeito no cabeçalho.
8. **"O que é esta etapa?" e "Explicação mais detalhada"** (padrão de todas as ferramentas): caixa curta no alto e, abaixo dela, o link fechado com **Para que serve**, **Como fazer**, **um ponto próprio da etapa** e **Cuidado**. Conteúdo previsto:

   | Etapa | Ponto próprio | Cuidado (erro mais comum) |
   |---|---|---|
   | 1 · O que temos hoje | O sistema é visto **como um todo**, com as partes que se afetam. | Fazer uma lista de problemas soltos. A bagunça é o conjunto deles, e não a soma. |
   | 2 · E se nada mudar | A projeção **não é uma previsão**. Ela supõe que nada muda, justamente para mostrar por que é preciso mudar. | Suavizar o cenário, ou já escrever a solução nele. |
   | 3 · Começar do zero | O desenho vale para **hoje**, e tem duas restrições e uma exigência: usar só tecnologia que já existe, conseguir sobreviver no mundo atual e ser capaz de aprender e mudar. | Rejeitar uma ideia porque "aqui nunca vão deixar". Poder ser implantada agora **não** é exigência do desenho. |
   | 4 · O que falta | A lacuna se mede entre o desenho e **o rumo atual**, e não só a foto de hoje. | Cortar o desenho para a lacuna parecer menor. |
   | 5 · Como chegar lá | Pensar **do fim para o começo** reduz as opções a examinar e derruba obstáculos que só existiam na cabeça do grupo. | Ficar com o primeiro meio que aparece, sem inventar outros. |
   | 6 · Com que recursos | Recurso não é só dinheiro. Ackoff inclui pessoas, instalações, materiais e serviços, e também **informação e conhecimento**. | Olhar só o total. O dinheiro pode bastar na soma e faltar no primeiro ano. |
   | 7 · Quem faz, e como saber | Há **dois controles**: se a ação foi feita e se ela **deu o resultado esperado**. | Conferir só o cronograma. Uma ação feita no prazo pode não ter servido para nada. |

9. **Nenhum travessão nos textos** (padrão de todas as ferramentas). Em células vazias de tabelas, usar "-".

## 6. Autoria e texto-base do método

- **Faixa de autoria** (dentro do bloco fechado "O que é o Planejamento Interativo?" do Início): *"Planejamento Interativo, método proposto por Russell L. Ackoff (1981). O desenho idealizado foi detalhado por Ackoff, Magidson e Addison (2006)."*
- **Bloco "Autores e textos originais do método"** no Início, fechado até o usuário clicar, com uma frase sobre o que cada obra trouxe:
  - **O livro do método:** ACKOFF, R. L. *Creating the corporate future*: plan or be planned for. New York: John Wiley & Sons, 1981.
  - **O resumo escrito pelo autor, de graça:** ACKOFF, R. L. *A brief guide to interactive planning and idealized design*. 31 maio 2001. Disponível em: https://www.ida.liu.se/~steho/und/htdd01/AckoffGuidetoIdealizedRedesign.pdf.
  - **O livro do desenho idealizado:** ACKOFF, R. L.; MAGIDSON, J.; ADDISON, H. J. *Idealized design*: creating an organization's future. Upper Saddle River: Wharton School Publishing, 2006.
  - **O artigo sobre o desenho idealizado:** ACKOFF, R. L. Idealized design: creative corporate visioning. *Omega*, v. 21, n. 4, p. 401-410, 1993.
  - **A crítica à PO tradicional:** ACKOFF, R. L. The future of operational research is past. *Journal of the Operational Research Society*, v. 30, p. 93-104, 1979. DOI: 10.1057/jors.1979.22.
  - **A proposta para a PO:** ACKOFF, R. L. Resurrecting the future of operational research. *Journal of the Operational Research Society*, v. 30, p. 189-199, 1979.
  - **A versão madura:** ACKOFF, R. L. *Re-creating the corporation*: a design of organizations for the 21st century. New York: Oxford University Press, 1999.
  - **Uma avaliação independente:** HAFTOR, D. M. An evaluation of R. L. Ackoff's interactive planning: a case-based approach. *Systemic Practice and Action Research*, v. 24, n. 4, p. 355-377, 2011. DOI: 10.1007/s11213-010-9188-y.
  - **A crítica clássica:** JACKSON, M. C. The nature of soft systems thinking: the work of Churchman, Ackoff and Checkland. *Journal of Applied Systems Analysis*, v. 9, n. 1, p. 17-29, 1982.
  - **Em português, de graça:** ARÊAS, D. B. *Métodos de estruturação de problemas e a extensão universitária*. 2011. Tese (Doutorado em Engenharia de Produção), COPPE, Universidade Federal do Rio de Janeiro, Rio de Janeiro, 2011.
- **Links clicáveis:** pelo DOI ou pelo endereço quando existem; nas outras, busca no Google Acadêmico. Só abrem ao clicar.
- **No relatório:** a linha "Proposto por" em cada capítulo, e referências em ABNT com link.
- **Em que esta spec se apoia (22/12/2026):** textos abertos, consultados por leitura assistida, e não página a página:
  - Ackoff (2001), a fonte principal: as fases, os quatro trabalhos da etapa 2, as regras do desenho, os tipos de meio e de recurso, os dois controles e o modo de decidir em grupo;
  - a amostra gratuita do livro de 2006: a história da Bell Labs, o motivo de pensar de trás para frente e a exigência de o desenho impedir o desastre;
  - Ackoff (1993): a versão com e a versão sem restrições, e o desenho em versões sucessivas, com comentários de fora;
  - Arêas (2011): os três princípios em português (participativo, contínuo e holístico) e a tradução "bagunça";
  - o verbete da Wikipédia em inglês, só como pista para as críticas de Haftor, Jackson e outros.
- **O que não foi lido:** o livro de 1981, os livros completos de 1999 e 2006 e os textos de Haftor (2011) e Jackson (1982). Para conferir a spec, o mais útil é o **livro de 1981, capítulos sobre a formulação da bagunça e o planejamento dos meios**.
- **Tradução dos termos:** não apareceu uma tradução consagrada para todos. A ferramenta mostra o termo em inglês ao lado: *mess* (bagunça), *idealized design* (desenho idealizado), *gap* (lacuna).
- **Um ponto em que as fontes variam:** a exigência de aprender e mudar aparece como exigência à parte (2001) ou como terceira restrição (1993). A ferramenta segue o texto de 2001.
- **Limites do método, ditos na tela e no relatório:** não resolve conflitos de poder; nem todos os afetados conseguem participar; quem fala melhor pode pesar mais; chefes e subordinados na mesma sala podem inibir a conversa. Ackoff respondia que nunca encontrou um conflito de poder que não pudesse ser tratado.

## 7. O que a ferramenta faz

### 7.0 Início
- **Aberto:** só o cartão de boas-vindas: "Bem-vindo ao Guia Planejamento Interativo", uma frase ("Um passo a passo para desenhar a organização que vocês gostariam de ter hoje e planejar de trás para frente, método de Russell Ackoff."), o campo **Título do estudo** e o botão **"Começar pela etapa 1 →"**.
- **Fechados, abrem com um clique:** "O que é o Planejamento Interativo?" (explicação curta, figura do caminho e faixa de autoria, com a história da Bell Labs em três frases), "Como usar", **"Qual a diferença para os outros guias?"** (seção 3.1), "Autores e textos originais do método" e "Glossário".
- Botões: **Carregar exemplo**, **Resetar**, **Salvar arquivo**, **Abrir arquivo**, **Apagar dados deste navegador**, e o link **"← Todos os guias"**.
- Nome do autor opcional e fora da guarda automática, como nas outras ferramentas.

### 7.1 O que temos hoje? (Análise do sistema)
1. **O que vamos replanejar?**: o sistema, em uma frase, e o que fica de fora.
2. **De que ele faz parte?**: o sistema maior (ex.: município, universidade, mercado).
3. **Como funciona hoje?**: de 3 a 10 passos, na ordem, que viram um **fluxo desenhado** pela ferramenta.
4. **Quem é afetado?** (*stakeholders*): até 12, por papel, com o que cada um espera e **como participa** (desenha junto, comenta as versões ou ainda não foi ouvido).
5. **Que números importam?**: até 6 medidas, com valor de hoje e unidade. Alimentam as etapas 2 e 4.

### 7.2 E se nada mudar? (Formulação da bagunça)
1. **O que nos trava?** (*obstruction analysis*): até 10 obstáculos, cada um marcado como regra ou costume, conflito, ou diferença entre o que se diz e o que se faz.
2. **Para onde vão os números?** (*reference projections*): para cada medida, o usuário diz como ela muda por ano (soma ou subtrai um valor, ou muda em %) e, se quiser, um **limite de perigo**. A ferramenta desenha as linhas, de 3 a 10 anos, e diz em que ano o limite é cruzado.
3. **Aviso fixo ao lado do gráfico:** "Isto não é uma previsão. É o que aconteceria se ninguém mudasse nada."
4. **Que ameaças isso traz?**: de 1 a 8 ameaças (A1, A2...), ligadas às medidas e aos obstáculos.
5. **Como nos destruiríamos?** (*reference scenario*): um texto curto, com começo sugerido a partir das ameaças.

### 7.3 E se começássemos do zero? (Desenho idealizado)
1. **Abertura:** "Ontem à noite, tudo isto foi destruído. O mundo em volta continua igual. O que vocês colocariam no lugar, hoje?"
2. **Para que existiria?** (*missão*): um texto, com quatro perguntas de conferência: é só nossa? dá para saber se avançamos? importa para todos os afetados? anima?
3. **Que qualidades teria?** (*especificações*): de 3 a 20 (Q1, Q2...). Primeiro só listar, sem julgar. Dá para **colar várias linhas**.
4. **Como seria, na prática?** (*design*): até 25 peças (D1, D2...), por área: produtos e serviços, mercado ou público, organização, gestão, pessoas, instalações e relações externas. Cada peça diz que qualidades realiza.
5. **As três conferências:**
   - por peça: **a tecnologia já existe hoje?** e **funcionaria no mundo de hoje, com as leis de hoje?** (sim, não, a verificar);
   - para o conjunto: **como este desenho aprende e se corrige?**
   - "Aqui não vão deixar" **não reprova** uma peça. A tela explica por quê.
6. **O desenho impede o desastre?**: tabela de ameaças por peças. Ameaça sem peça gera aviso.
7. **E se pudéssemos mudar também o que está em volta?** (*versão sem restrições*, opcional e recolhida): o que mudaria no sistema maior. Ackoff recomenda fazer esta depois da outra.
8. **Versões:** botão "Guardar esta versão", com data e resumo dos comentários recebidos. Até 5, para mostrar como o desenho amadureceu.
9. **Quando o grupo não concorda:** "Saiba mais" com o caminho de Ackoff: concordar em **tentar**, e não em achar perfeito; testar as opções; em último caso, ouvir a posição de cada um antes de o responsável decidir.

### 7.4 O que falta? (Lacunas)
1. **Uma linha por lacuna** (L1, L2...), ligada a uma ou mais peças do desenho, com três colunas: **hoje**, **se nada mudar** (vem da etapa 2 quando há medida) e **no desenho**.
2. **Até quando queremos fechar?**: prazo em meses, até 120. É o ponto de partida da conta de trás para frente.
3. **Fechar por inteiro ou chegar perto?**: se for só chegar perto, dizer até onde.
4. **Situação de cada peça:** já existe, tem lacuna, ou ficou sem análise (aviso).
5. **O quadro do caminho**, figura que se monta sozinha: o desastre de um lado, o desenho do outro, e as lacunas no meio.

### 7.5 Como chegar lá? (Planejamento dos meios)
1. **Que meios poderiam fechar cada lacuna?**: até 30 (M1, M2...). A tela pede **pelo menos dois por lacuna** antes de escolher. É um convite, e não uma trava.
2. **Que tipo de meio é?**: ação, prática, projeto, programa ou política, com uma frase explicando cada um.
3. **Escolhido, em estudo ou descartado**, com o motivo. Só os escolhidos entram nas contas.
4. **O que precisa estar pronto antes?**: que meios vêm antes deste, e **quantos meses** ele leva.
5. **A conta de trás para frente:** a ferramenta parte do prazo das lacunas e calcula **até quando cada meio precisa começar**. Mostra também o mais cedo possível, a **folga** e **quem manda no prazo** ("os tanques precisam começar até o fim do mês 4, por causa da queijaria").
6. **Quando escolhemos começar?**: o grupo fixa o mês dentro da janela. Fora dela, a tela avisa o que atrasa.
7. **Quando não cabe:** se um meio precisaria ter começado antes de hoje, a tela diz quantos meses faltam e as saídas: encurtar, fazer em paralelo, trocar o meio ou adiar a lacuna.
8. **A escada de volta**, a figura principal do guia: do desenho, à direita, até hoje, à esquerda, com os meios em barras no tempo e as ligações entre eles.
9. Ligações em círculo (M1 antes de M2 e M2 antes de M1) são recusadas, com explicação.

### 7.6 Com que recursos? (Planejamento dos recursos)
1. **Em que períodos vamos olhar?**: de 1 a 6 períodos de mesmo tamanho (6 ou 12 meses).
2. **Do que cada meio precisa?**: dinheiro, pessoas, instalações e equipamentos, materiais e serviços, e **informação e conhecimento**. Os quatro primeiros aceitam quantidade por período. O último é descrito em texto.
3. **O que teremos?**: por tipo e período.
4. **O que falta e o que sobra:** quadro com a diferença, período a período, e no total.
5. **O que fazer com a diferença?**: para a falta, conseguir mais, gastar menos, trocar o meio ou adiar. Para a sobra, usar, guardar ou ceder. Cada ajuste muda a conta e fica registrado.
6. **Sinal:** meio que gasta em período em que ainda não começou ou já terminou. É um lembrete, porque pode haver gasto antes ou depois.

### 7.7 Quem faz, e como saber se deu certo? (Implementação e controle)
1. **Quem faz o quê, onde e até quando?**: responsável por papel. As datas vêm da etapa 5.
2. **O que esperamos que aconteça?**: por meio, o efeito esperado, como será medido e **em que estamos apostando** (a suposição por trás).
3. **Quando vamos conferir?** e **o que faremos se não der certo?**
4. **Diário do plano:** registros com data: o que aconteceu, se foi feito, se deu o efeito esperado, por que não, e o que muda. É o que mantém o plano vivo depois da primeira versão.
5. **Quem ainda precisa opinar?**: puxa da etapa 1 quem comenta ou não foi ouvido.
6. **Quando o desenho será revisto?**: data da próxima revisão.

### 7.8 Relatório em PDF e em Word
- Dois botões: **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"** (ver `PADROES.md`), com o gerador de `_comum/gerador-word.js`.
- Capa, sumário, um capítulo por etapa (com "Proposto por"), pendências, limites do método, glossário e referências em ABNT com link.
- **Figuras** (imagem PNG no Word): o fluxo de hoje, as projeções, o quadro do caminho e a escada de volta.
- **Tabelas de verdade**: afetados, obstáculos, projeções, ameaças por peças, desenho por área, lacunas, meios (inclusive os descartados, com o motivo), prazos, recursos, ajustes, responsáveis e controles.
- **Página "O plano em uma folha"**: missão, lacunas e meios em ordem de início.
- Usa os **nomes técnicos** do método, com o glossário no final. O que estiver vazio aparece como pendência.

### 7.9 Exemplo fictício (proposta, o professor escolhe)
O exemplo só serve para mostrar a ferramenta preenchida. Ele entra com **Carregar exemplo** e sai com **Resetar**.

**Cooperativa de Laticínios Serra Mansa (fictícia): como ela seria, se pudéssemos refazê-la hoje?**

- **Hoje:** 120 famílias entregam 9.000 litros de leite por dia. Três caminhões passam em todas as propriedades. A cooperativa vende o leite cru para uma indústria de fora.
- **O que trava:** o preço só é conhecido depois da entrega (costume); o conselho tem 9 vagas e nenhum jovem (regra); diz-se que qualidade é prioridade, mas todos recebem o mesmo por litro (diferença entre o que se diz e o que se faz).

**Se nada mudar, em 5 anos:**

| Medida | Como muda | Hoje | Em 5 anos | Limite de perigo |
|---|---|---|---|---|
| Famílias produtoras | 9 a menos por ano | 120 | 75 | - |
| Leite por dia (litros) | 6% a menos por ano | 9.000 | 6.605 | 7.000, cruzado no ano 5 |
| Custo da coleta (R$ por litro) | 8% a mais por ano | 0,30 | 0,44 | 0,42, cruzado no ano 5 |

**Ameaças:** A1, as famílias saem e o leite não paga a fábrica. A2, a coleta consome o ganho. A3, um só comprador decide o preço.

**O desenho:**

| Qualidade desejada | Peça do desenho | Impede |
|---|---|---|
| Q1 · O produtor sabe antes quanto vai receber | D1 · Preço por qualidade, divulgado no mês anterior | A1 |
| Q2 · Nenhum litro roda mais do que o necessário | D2 · Quatro tanques comunitários e rota de coleta planejada | A2 |
| Q3 · A cooperativa vive de produtos próprios | D3 · Queijo e iogurte com marca da região | A3 |
| Q4 · Ninguém resolve problema de produção sozinho | D4 · Visita técnica mensal a cada propriedade | A1 |
| Q5 · Os jovens querem ficar | D5 · Três das nove vagas do conselho para jovens | A1 |
| Q6 · Toda decisão grande é revista com os números na mesa | D6 · Reunião trimestral que compara o esperado e o acontecido | Aprendizado |

**As lacunas:**

| Lacuna | Hoje | Se nada mudar | No desenho | Prazo |
|---|---|---|---|---|
| L1 · Preço | Conhecido depois da entrega | Igual | Conhecido no mês anterior | 6 meses |
| L2 · Coleta | R$ 0,30 por litro | R$ 0,44 | R$ 0,20 | 18 meses |
| L3 · Produto próprio | 0% do leite | 0% | 30% do leite | 30 meses |
| L4 · Apoio técnico | Nenhuma visita | Igual | 120 visitas por mês | 12 meses |
| L5 · Jovens no conselho | 0 de 9 vagas | 0 de 9 | 3 de 9 vagas | 12 meses |
| L6 · Revisão das decisões | Não existe | Igual | 4 reuniões por ano | 6 meses |

**Os meios, de trás para frente** (em meses a partir de hoje; "começar até 4" quer dizer até o fim do mês 4):

| Meio | Tipo | Fecha | Vem depois de | Leva | Mais cedo | Começar até | Folga | Escolhido |
|---|---|---|---|---|---|---|---|---|
| M1 · Contratar a análise do leite | Ação | L1 | - | 3 | 0 | 1 | 1 | 0 |
| M2 · Publicar a tabela de preço por qualidade | Política | L1 | M1 | 2 | 3 | 4 | 1 | 3 |
| M3 · Estudar rotas e locais dos tanques | Projeto | L2 | - | 3 | 0 | 1 | 1 | 0 |
| M4 · Comprar e instalar quatro tanques | Projeto | L2 | M3 | 8 | 3 | 4 | 1 | 3 |
| M5 · Adotar a nova rota | Prática | L2 | M4 | 2 | 11 | 16 | 5 | 12 |
| M6 · Contratar dois técnicos e iniciar visitas | Programa | L4 | - | 4 | 0 | 8 | 8 | 8 |
| M7 · Reservar três vagas do conselho para jovens | Política | L5 | - | 3 | 0 | 9 | 9 | 3 |
| M8 · Iniciar a reunião trimestral | Prática | L6 | - | 1 | 0 | 5 | 5 | 0 |
| M9 · Reformar a queijaria e obter as licenças | Projeto | L3 | M2 e M4 | 12 | 11 | 12 | 1 | 12 |
| M10 · Lançar a marca | Programa | L3 | M9 | 6 | 23 | 24 | 1 | 24 |

**O dinheiro** (R$ mil por ano):

| | Ano 1 | Ano 2 | Ano 3 | Total |
|---|---|---|---|---|
| Análise do leite (M1 e M2) | 15 | 15 | 15 | 45 |
| Estudo das rotas (M3) | 20 | 0 | 0 | 20 |
| Tanques (M4) | 240 | 0 | 0 | 240 |
| Nova rota (M5) | 0 | 10 | 0 | 10 |
| Técnicos (M6) | 48 | 144 | 144 | 336 |
| Queijaria (M9) | 0 | 300 | 0 | 300 |
| Marca (M10) | 0 | 0 | 60 | 60 |
| **Precisa** | **323** | **469** | **219** | **1.011** |
| **Tem** | **200** | **250** | **300** | **750** |
| **Diferença** | **-123** | **-219** | **81** | **-261** |

- **Ajustes do grupo:** no ano 1, dois dos quatro tanques cedidos pela prefeitura (120 a menos) e o estudo das rotas feito com uma universidade (15 a menos). No ano 2, empréstimo de 220, com parcela de 80 no ano 3. O saldo passa a ser de **12, 1 e 1**. As parcelas seguintes caem depois do período do plano, e isso aparece como pendência.
- **Uma aposta a vigiar:** M2 supõe que pagar por qualidade faz as famílias ficarem. Medida: famílias que saem por ano. Se em 12 meses a saída continuar perto de 9, o grupo revê o preço e a visita técnica.
- **O que o exemplo mostra:** só pela coleta, a compra dos tanques poderia começar até o mês 8. Mas a queijaria também depende deles, e o limite cai para o mês 4. **Quem manda no prazo dos tanques é o queijo, e não a rota.** Se a instalação levasse 10 meses em vez de 8, o plano já nasceria um mês atrasado. Isso só aparece quando se planeja do fim para o começo.
- Contas conferidas por programa (`conferencia-exemplo.py`). Só nomes e dados inventados.

**Outras duas opções de exemplo:**
- **Restaurante universitário:** como ele seria, sem filas e sem desperdício? Fica mais perto do dia a dia dos alunos, mas a suíte já tem três exemplos em universidade.
- **Mercado público de uma cidade média:** como refazer o prédio, as bancas e a gestão? Bom para mostrar muitos afetados com interesses diferentes.

## 8. Critérios de aceite

1. As 7 etapas abrem a qualquer momento, sem bloqueio, inclusive com o estudo vazio. Um estudo novo começa em branco.
2. É possível cadastrar, editar, reordenar e apagar itens em todas as listas. Mudar um texto ou a ordem não desfaz ligações.
3. As projeções batem com uma conta independente, por valor fixo e por porcentagem, e o ano em que o limite é cruzado está certo, para limites de máximo e de mínimo.
4. O aviso "isto não é uma previsão" aparece junto do gráfico, na tela e no relatório.
5. A abertura da etapa 3 diz que o desenho é para **hoje**. As duas restrições e a exigência aparecem com esses nomes.
6. Dizer que uma peça "não seria aceita aqui" não a reprova nem a esconde.
7. Ameaça sem peça que a impeça, qualidade sem peça, peça sem lacuna analisada e lacuna sem meio escolhido geram aviso, e só nesses casos.
8. "Mais cedo", "começar até" e folga batem com uma conta independente, em planos sorteados com ligações variadas.
9. A tela diz corretamente **quem manda no prazo** de cada meio.
10. Um meio que precisaria ter começado antes de hoje aparece como "não cabe", com quantos meses faltam e as saídas possíveis.
11. Ligações em círculo são recusadas, com explicação.
12. Meios em estudo ou descartados não entram nas contas, mas aparecem no relatório com o motivo.
13. O quadro de recursos bate com a soma por tipo e período, antes e depois dos ajustes.
14. Cada registro do diário separa "foi feito?" de "deu o efeito esperado?".
15. Guardar uma versão do desenho não muda a versão em uso, e as versões guardadas podem ser lidas depois.
16. Os números do exemplo batem com a seção 7.9.
17. **A diferença para os outros guias** está no Início, em bloco fechado, com links que funcionam.
18. Apagar um item com ligações gera aviso, com a lista do que fica solto, e confirmação.
19. O PDF e o Word saem com o estudo completo ou incompleto e listam as pendências. O Word abre no Word, no LibreOffice e no Google Docs, com tabelas de verdade e figuras legíveis.
20. A escada de volta continua legível com 30 meios, na tela e em folha A4.
21. A guarda é automática no navegador, e dá para salvar e abrir o estudo em arquivo (`.interativo.json`).
22. É um único arquivo HTML, que funciona sem internet e em navegadores a partir de 2017.
23. Nenhum dado sai do navegador: sem rastreadores, sem bibliotecas externas que enviem dados.
24. Toda a interface está em português. As situações se distinguem por palavra ou sinal, e não só por cor.
25. **Para leigos:** cada etapa tem nome comum e pergunta-guia; cada passo tem selo com o termo técnico, "Como fazer, na prática" e "Saiba mais" recolhido; os avisos dizem o que fazer.
26. **Autoria:** a faixa e o bloco "Autores e textos originais" aparecem no Início, fechados; o relatório traz "Proposto por" e as referências completas.
27. **Tela inicial enxuta**, **explicação em cada etapa** e link **"← Todos os guias"**, conforme o `PADROES.md` (conferido por teste).
28. **Sem travessões:** o arquivo não contém os caracteres de travessão nem de meia-risca (conferido por teste).
29. O guia entra na tela inicial da suíte, com imagem (a escada de volta) e relatório de exemplo. Com ele, a tela lista os **13 guias** da versão 1.

## 9. Desenvolvimento por etapas

| Etapa | Conteúdo |
|---|---|
| **A** | Estrutura (abas livres, guarda automática, arquivo), Início, etapas 1 a 3, com fluxo, projeções e desenho. |
| **B** | Etapas 4 e 5: lacunas, meios, conta de trás para frente, quadro do caminho e escada de volta. |
| **C** | Etapas 6 e 7, relatório completo em PDF e Word, exemplo, tela inicial da suíte e revisão final. O `/registro` para o INPI fica para o final do projeto. |

**O que se aproveita dos outros guias:** a casca (abas, guarda, arquivo, relatório) e o gerador de Word. **O que é novo:** as projeções, a conta de prazos e a escada de volta, que é a parte mais trabalhosa.

## 10. O que é da ferramenta, e não do método

Fica escrito na tela ("Saiba mais") e no relatório:
- a divisão em **7 etapas**. Ackoff (2001) descreve seis fases: formular a bagunça, planejar os fins, os meios, os recursos, a implementação e os controles. Aqui, a primeira e a segunda viraram duas etapas cada, e as duas últimas ficaram juntas;
- a **conta de prazos**. Ackoff propõe pensar do fim para o começo, mas não dá uma fórmula. A ferramenta usa a conta de datas mais cedo e mais tarde do **método do caminho crítico** (CPM), da gestão de projetos;
- os três tipos de obstáculo e o "limite de perigo" nas projeções;
- o crescimento por valor fixo ou por porcentagem, que é uma simplificação;
- a tabela de ameaças por peças. A exigência de impedir o desastre é do método, e a forma de conferir é da ferramenta;
- o convite a pensar em dois meios por lacuna;
- os limites de quantidade, os códigos e as versões guardadas;
- a comparação com os outros guias.

## 11. Fora desta versão (anotado para a v2)

- Várias unidades da mesma organização, cada uma com o seu desenho, que depois se encaixam. Ackoff trabalha assim em organizações grandes.
- Vários grupos desenhando em separado, com comparação dos desenhos.
- Calendário com datas, feriados e envio para agenda.
- Juros, inflação e saldo que passa de um ano para outro.
- Mandar o fluxo ou as medidas para o Guia Enlace Causal com um botão.

## 12. Privacidade (LGPD)

- Nada é coletado, enviado ou armazenado fora do navegador do usuário.
- A guarda automática fica só no navegador da pessoa e pode ser apagada com um botão.
- Afetados, participantes e responsáveis são registrados por papel ("Gerente da coleta"), não por nome.
- O exemplo e os testes usam apenas dados fictícios.

## 13. Decisões do professor

- **21/12/2026:** pedido do professor: implementar seis guias novos para fechar a versão 1 da suíte. O Planejamento Interativo é o sexto e último. Pasta `13-guia-interativo/`. Padrões do `PADROES.md` aplicados desde o início.
- **22/12/2026:** spec aprovada, com o exemplo da cooperativa de leite.

**Ajustes feitos na construção:** cada meio tem também o mês em que o grupo escolhe começar; se ficar vazio, começa assim que o que vem antes terminar. Um gasto num período em que o meio ainda não começou, ou já terminou, gera um lembrete, que o grupo pode confirmar com "É assim mesmo". O cenário da etapa 2 tem um botão que monta um começo com o que já foi escrito. Um quadro do caminho alto demais para a folha sai em mais de uma figura. Os valores em reais aparecem com o R$ na frente do número.
