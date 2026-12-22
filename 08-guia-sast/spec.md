# Spec: 08 · Guia SAST (Levantamento e Teste de Pressupostos Estratégicos)

**Status:** aprovada pelo professor e implementada na versão 1.0 (21/12/2026)
**Pasta:** `/08-guia-sast/`

---

## 1. O que é

É uma ferramenta no navegador que conduz grupos com opiniões opostas pelo **SAST** (*Strategic Assumption Surfacing and Testing*, em português "Levantamento e Teste de Pressupostos Estratégicos"), método de Richard O. Mason e Ian I. Mitroff, apresentado no livro de 1981 e nascido de trabalhos de 1969 e 1979.

A ideia central é que, quando duas pessoas defendem planos opostos, a briga quase nunca está no plano. Está no que cada uma **supõe sem dizer**: que o cliente vai aceitar, que o fornecedor vai entregar, que a lei não vai mudar. Essas suposições são os **pressupostos**. O método faz cada grupo colocar os seus na mesa, dizer quais são importantes e quais são duvidosos, e debater sobre eles, em vez de debater sobre quem tem razão.

O resultado não é um vencedor. É uma **lista de pressupostos que todos aceitam**, da qual pode nascer uma estratégia nova, e uma **lista do que ainda precisa ser descoberto** antes de decidir.

**A ferramenta serve para qualquer decisão em que existam visões opostas**: em empresa, órgão público, cooperativa, hospital, escola ou comunidade. O estudo começa sempre **em branco**. O caso da seção 7.9 é só um exemplo, que aparece quando o usuário clica em **Carregar exemplo**.

## 2. Para quem

- **Gestores e facilitadores** com um grupo dividido entre dois ou mais caminhos.
- **Estudantes de graduação e pós** que estão aprendendo métodos de estruturação de problemas (PO soft).
- **Pesquisadores** que precisam documentar a aplicação do método num artigo, dissertação ou tese.
- Também serve para **uma pessoa sozinha**, que levanta os pressupostos de cada lado a partir de documentos e entrevistas. O relatório diz qual foi o caso.
- Pensada para o **usuário mais leigo**: quem nunca leu Mason e Mitroff deve conseguir usar a ferramenta sem ler os livros antes.

## 3. Por que

Com papel e quadro, os pressupostos se perdem, as notas se misturam e ninguém lembra o que mudou no debate. A ferramenta:

- ajuda a separar **o plano** daquilo que precisa ser **verdade para o plano dar certo**;
- deixa cada grupo trabalhar **sem ver o trabalho dos outros**, até a hora do debate;
- desenha sozinha o **mapa de importância e certeza** e aponta os pressupostos que mais pedem atenção;
- põe lado a lado os **pontos de choque** entre os grupos;
- guarda **como cada pressuposto era e como ficou** depois do debate;
- produz um **relatório organizado e bem documentado**, em PDF e em Word.

**Diferença para os outros guias:** o SODA junta as ideias de todos num mapa só. O Drama Theory trata de partes em confronto, com posições e ameaças. O CSH pergunta quem fica de fora e com que direito. O SAST trata de **planos opostos dentro de uma decisão comum** e testa o que cada um dá como certo.

## 4. Princípio central: navegação livre

- As 7 etapas ficam em **abas sempre visíveis**, e dá para entrar em qualquer uma a qualquer momento.
- **Não há etapa bloqueada.** O relatório sai mesmo com etapas vazias.
- Cada aba mostra um **status** (vazio / em andamento / preenchido), só como informação.
- Os botões "← anterior / Próximo →" são sugestão, não obrigação.
- O Início traz um aviso curto: *"Volte a qualquer etapa quando surgir uma ideia nova. Se o debate não chegar a um acordo, voltar aos pressupostos faz parte do método."*
- Apagar um grupo, uma parte interessada ou um pressuposto que já é usado em outra etapa gera **aviso**, e só acontece com confirmação.

## 5. Amigável para leigos

1. **Cada etapa tem um nome comum e uma pergunta-guia.** O nome técnico aparece menor, ao lado:

   | Na tela | Nome do método | Pergunta-guia |
   |---|---|---|
   | 1 · Qual é a questão? | Situação-problema e estratégias | "Sobre o que as pessoas discordam, e que caminhos elas defendem?" |
   | 2 · Quem defende o quê? | Formação dos grupos (*group formation*) | "Como dividir as pessoas para que cada visão tenha o seu grupo?" |
   | 3 · De quem depende o plano? | Análise das partes interessadas (*stakeholder analysis*) | "Quem pode fazer este plano dar certo ou dar errado?" |
   | 4 · O que estamos supondo? | Especificação dos pressupostos (*assumption specification*) | "O que precisa ser verdade sobre cada um deles para o plano funcionar?" |
   | 5 · O que pesa e o que é duvidoso? | Avaliação dos pressupostos (*assumption rating*) | "Quanto isto importa, e quanta certeza temos?" |
   | 6 · O debate | Debate dialético (*dialectical debate*) | "Em que os pressupostos dos grupos batem de frente, e o que muda depois de ouvir o outro lado?" |
   | 7 · O que sai daqui? | Síntese (*synthesis*) | "O que todos aceitam, que plano novo nasce disso, e o que falta descobrir?" |

2. **Passos numerados dentro de cada etapa**, cada um num bloco próprio.
3. **Perguntas em português comum**, com o termo técnico num selo pequeno.
4. **"Como fazer, na prática"** em cada passo, com um exemplo curto do caso fictício.
5. **"Saiba mais" recolhido** com a explicação técnica de cada passo.
6. **Não poluir a tela:** nas etapas 3, 4 e 5 aparece um grupo por vez.
7. **Avisos que explicam o que fazer** (ex.: "O grupo B ainda não disse o que supõe sobre os comerciantes. Volte à etapa 4 ou apague essa parte.").
8. **Glossário** acessível em todas as etapas e também no relatório.
9. **Termos explicados na primeira vez que aparecem**: pressuposto, parte interessada, pressuposto crítico, debate dialético, síntese.
10. **Tela inicial enxuta** (padrão de todas as ferramentas): só boas-vindas curtas, título do estudo e botão **"Começar pela etapa 1 →"**. Sem frase de efeito no cabeçalho.
11. **"O que é esta etapa?" e "Explicação mais detalhada"** (padrão de todas as ferramentas): caixa curta no alto e, abaixo dela, o link fechado com **Para que serve**, **Como fazer**, **um ponto próprio da etapa** e **Cuidado**. Conteúdo previsto:

    | Etapa | Ponto próprio | Cuidado (erro mais comum) |
    |---|---|---|
    | 1 · Questão | O método foi pensado para problemas **mal estruturados**, em que não há resposta certa e as pessoas veem a situação de modos diferentes. | Usar o método quando ninguém discorda, ou quando a decisão já foi tomada. O debate vira teatro. |
    | 2 · Grupos | A regra é **parecidos por dentro, diferentes entre si**. Cada visão precisa ser desafiada por pelo menos um outro grupo. | Misturar as visões em todos os grupos "para equilibrar". Assim a discordância some antes de aparecer. |
    | 3 · Partes interessadas | Vale para quem ganha, quem perde, quem executa e quem pode **atrapalhar**. | Listar só quem apoia o plano, ou só quem está dentro da organização. |
    | 4 · Pressupostos | Um pressuposto é algo que se **dá como certo sobre alguém**, e não uma tarefa nem um desejo. | Escrever o que o grupo vai fazer ("faremos uma campanha") em vez do que está supondo ("os clientes vão mudar de hábito"). |
    | 5 · Avaliação | O lugar mais perigoso do mapa é **muito importante e pouco certo**. É ali que o plano pode quebrar. | Dar certeza alta por torcida. A pergunta é que razões existem para acreditar, e não quanto se quer que seja verdade. |
    | 6 · Debate | Primeiro cada grupo apresenta o seu melhor caso, e os outros **só fazem perguntas de esclarecimento**. A discussão aberta vem depois. | Discutir qual plano é melhor. O debate é sobre os pressupostos. Outro risco é quem tem mais poder calar os demais. |
    | 7 · Síntese | A síntese procura um plano que **vá além** dos que estavam na mesa. Se ela não vier, registrar o desacordo também é resultado. | Forçar um acordo, ou fazer um "meio a meio" que ninguém defende. |

12. **Nenhum travessão nos textos** (padrão de todas as ferramentas). Em células vazias de tabelas, usar "-".

## 6. Autoria e texto-base do método

- **Faixa de autoria** (dentro do bloco fechado "O que é o SAST?" do Início): *"Método proposto por Richard O. Mason e Ian I. Mitroff (1981), a partir de trabalhos com James R. Emshoff e Ralph H. Kilmann (1979) e das ideias de C. West Churchman."*
- **Bloco "Autores e textos originais do método"** no Início, fechado até o usuário clicar, com uma frase sobre o que cada obra trouxe:
  - **Texto-base:** MASON, R. O.; MITROFF, I. I. *Challenging strategic planning assumptions: theory, cases, and techniques*. New York: Wiley, 1981.
  - **Origem:** MASON, R. O. A dialectical approach to strategic planning. *Management Science*, v. 15, n. 8, p. B403-B414, 1969. DOI: 10.1287/mnsc.15.8.B403.
  - **O papel dos pressupostos:** MITROFF, I. I.; EMSHOFF, J. R. On strategic assumption-making: a dialectical approach to policy and planning. *Academy of Management Review*, v. 4, n. 1, p. 1-12, 1979. DOI: 10.2307/257398.
  - **O método passo a passo:** MITROFF, I. I.; EMSHOFF, J. R.; KILMANN, R. H. Assumptional analysis: a methodology for strategic problem solving. *Management Science*, v. 25, n. 6, p. 583-593, 1979. DOI: 10.1287/mnsc.25.6.583.
  - **Caso numa empresa:** MASON, R. O.; MITROFF, I. I. Assumptions of Majestic Metals: strategy through dialectics. *California Management Review*, v. 22, n. 2, p. 80-88, 1979. DOI: 10.2307/41165323.
  - **Avaliação do método:** JACKSON, M. C. Assumptional analysis: an elucidation and appraisal for systems practitioners. *Systems Practice*, v. 2, n. 1, p. 11-28, 1989. DOI: 10.1007/BF01061615.
  - **Apresentação didática:** FLOOD, R. L.; JACKSON, M. C. *Creative problem solving: total systems intervention*. Chichester: Wiley, 1991. cap. 6.
  - **Versão recente, com Mitroff entre os autores:** BARABBA, V. P.; MITROFF, I. I. Assumptions: strategic assumption surfacing and testing (SAST). In: *Business strategies for a messy world*. New York: Palgrave Macmillan, 2014. p. 22-34. DOI: 10.1057/9781137386403_3.
  - **O debate funciona?** SCHWEIGER, D. M.; SANDBERG, W. R.; RAGAN, J. W. Group approaches for improving strategic decision making: a comparative analysis of dialectical inquiry, devil's advocacy, and consensus. *Academy of Management Journal*, v. 29, n. 1, p. 51-71, 1986. DOI: 10.2307/255859.
  - **Aplicação, de graça:** CHOWDHURY, R. Applying VSM, SSM, and SAST for problem-structuring and problem-solving in health systems. *Systemist*, v. 42, n. 2, p. 92-131, 2021.
  - **Uso em avaliação de políticas:** LEEUW, F. L. Reconstructing program theories: methods available and problems to be solved. *American Journal of Evaluation*, v. 24, n. 1, p. 5-20, 2003. DOI: 10.1177/109821400302400102.
- **Links clicáveis:** pelo DOI ou pelo endereço quando existem; nas outras, busca no Google Acadêmico. Só abrem ao clicar.
- **No relatório:** a linha "Proposto por" em cada capítulo, e referências em ABNT com link.
- **Em que esta spec se apoia (21/12/2026), só textos abertos na internet:**
  - um resumo de aula do capítulo 6 de Flood e Jackson (1991): os quatro estágios, os critérios para formar grupos, as perguntas sobre partes interessadas, as duas perguntas da avaliação, as perguntas do debate e o que fazer sem síntese;
  - Leeuw (2003): os mesmos quatro estágios, o caso do censo dos Estados Unidos, tirado do livro de 1981, e as limitações;
  - a página da Universidade de Cambridge (IfM) sobre o método: o teste do contrário, os pressupostos firmes e a lista do que falta descobrir;
  - Chowdhury (2021): uma aplicação completa num serviço de saúde, com as dificuldades encontradas.
- **O que não foi lido:** o livro de 1981 e os artigos de 1969, 1979, 1986 e 1989, que são pagos. Deles, foram conferidos os dados da referência e, quando há, o resumo. Por isso, as etapas seguem **descrições feitas por outros autores**. O texto mais útil para conferir as etapas 4, 5 e 6 é **Mitroff, Emshoff e Kilmann (1979)**.
- **Um ponto em que as fontes não concordam:** Chowdhury (2021) trata como mais urgente o que é importante **e certo**. Leeuw (2003) e Flood e Jackson (1991) apontam o que é importante **e pouco certo**. A ferramenta segue estes dois.

## 7. O que a ferramenta faz

### 7.0 Início
- **Aberto:** só o cartão de boas-vindas: "Bem-vindo ao Guia SAST", uma frase ("Um passo a passo para testar o que cada lado dá como certo antes de decidir, método de Richard Mason e Ian Mitroff."), o campo **Título do estudo** e o botão **"Começar pela etapa 1 →"**.
- **Fechados, abrem com um clique:** "O que é o SAST?" (explicação curta, figura dos quatro estágios e faixa de autoria), "Como usar" (em grupo ou sozinho), "Autores e textos originais do método" e "Glossário".
- Botões: **Carregar exemplo**, **Resetar**, **Salvar arquivo**, **Abrir arquivo**, **Apagar dados deste navegador**.
- Nome do autor opcional e fora da guarda automática, como nas outras ferramentas.

### 7.1 Qual é a questão? (Situação-problema e estratégias)
1. **Sobre o que as pessoas discordam?**: uma ou duas frases.
2. **Que caminhos estão na mesa?** (*estratégias*): de 2 a 4, com nome curto e descrição. A ferramenta sugere que sejam bem diferentes entre si.
3. **Por que isso ainda não se resolveu?**: campo opcional.
4. **Como o estudo está sendo feito?**: com os grupos reunidos, ou por uma pessoa, a partir de documentos e entrevistas. A resposta entra no relatório.
5. **Este método serve para o caso?**: duas perguntas de sim ou não ("Há visões opostas de verdade?" e "As pessoas podem falar sem medo?"). Se alguma resposta for não, a ferramenta explica e sugere outro guia (o CSH, quando o problema é de poder), mas não bloqueia.

### 7.2 Quem defende o quê? (Formação dos grupos)
1. **De 2 a 4 grupos**, cada um com nome curto, cor e letra (A, B, C, D), ligado a um dos caminhos da etapa 1.
2. **Quem está no grupo?**: por papel, e não por nome de pessoa (LGPD).
3. **O que une este grupo?**: escolha entre os critérios da literatura (defende o mesmo caminho, tem o mesmo interesse, é da mesma área, é do mesmo nível, pensa no curto ou no longo prazo, tem jeito parecido de ver as coisas) ou outro.
4. **Avisos**: caminho sem grupo que o defenda; dois grupos com o mesmo caminho ("Eles veem a questão de modos diferentes?").

### 7.3 De quem depende o plano? (Partes interessadas)
1. **Um grupo por vez**, com a letra e a cor dele no alto da tela.
2. **Lista de partes interessadas** do grupo, até 12, com nome curto.
3. **Perguntas de ajuda**, para não esquecer ninguém: Quem é afetado? Quem tem interesse? Quem pode influenciar a adoção ou a execução? Quem se importa com isso?
4. **Esconder o trabalho dos outros grupos**: ligado por padrão nas etapas 3, 4 e 5. É uma ajuda para trabalhar sem influência, e não uma senha. Quem quiser pode desligar.

### 7.4 O que estamos supondo? (Pressupostos)
1. Para cada parte interessada, a frase a completar: **"Para o nosso plano dar certo, estamos supondo que [os comerciantes]..."**. Até 30 pressupostos por grupo, com aviso a partir de 15.
2. **E se fosse o contrário?** (*teste do contrário*): em cada pressuposto, a pergunta "Se o contrário fosse verdade, o plano mudaria?". Se a resposta for **não**, ele fica guardado e aparece no relatório, mas sai do mapa e do debate. Dá para voltar atrás.
3. **Por que acreditamos nisso?**: campo opcional, que ajuda na nota de certeza e entra no relatório.
4. **Aviso de tarefa**: quando o texto começa por algo como "vamos", "faremos" ou "precisamos", a ferramenta pergunta se aquilo é uma suposição ou uma tarefa. É só um lembrete.

### 7.5 O que pesa e o que é duvidoso? (Avaliação)
1. **Duas perguntas por pressuposto**, com quatro respostas em palavras cada uma:
   - **Quanto isto importa para o plano dar certo?** Pouco · Um pouco · Muito · É decisivo.
   - **Quanta certeza temos de que é verdade?** Quase nenhuma · Pouca · Boa · Quase total.
2. **O mapa de importância e certeza**, desenhado sozinho, com quatro regiões:

   | Região | Onde fica | O que fazer |
   |---|---|---|
   | **Críticos** | Muito ou decisivo; quase nenhuma ou pouca certeza | Levar ao debate. É onde o plano pode quebrar. |
   | **Firmes** | Muito ou decisivo; boa ou quase total certeza | São a base do plano. Vale perguntar se os outros grupos concordam. |
   | **Secundários certos** | Pouco ou um pouco; boa ou quase total certeza | Só registrar. |
   | **Secundários duvidosos** | Pouco ou um pouco; quase nenhuma ou pouca certeza | Podem esperar. |

3. **O que levar ao debate?**: os críticos já vêm marcados. O grupo pode marcar outros ou desmarcar. A ferramenta sugere levar poucos, de 3 a 6.
4. Pressuposto com uma das respostas faltando fica numa lista "ainda sem lugar no mapa". Nada é presumido.
5. **Não há soma, média nem nota de grupo.**

### 7.6 O debate (Debate dialético)
1. **Apresentação**: um bloco por grupo, com o **melhor caso** do plano em poucas frases, os pressupostos que ele trouxe e um campo para as **perguntas de esclarecimento** dos outros. A tela lembra que ainda não é hora de discordar.
2. **Partes com nomes diferentes**: quando dois grupos usaram nomes diferentes para a mesma parte ("clientes" e "consumidores"), o usuário as junta aqui. Nomes iguais já vêm juntos.
3. **Pontos de choque**: o usuário liga pressupostos de grupos diferentes e diz se eles **dizem o contrário** ou **dizem o mesmo**. A ferramenta sugere olhar primeiro os que falam da mesma parte interessada. Quando dizem o mesmo e as respostas da etapa 5 são diferentes, ela mostra a diferença.
4. **O mapa de todos juntos**: os pressupostos levados ao debate num mapa só, com a cor **e a letra** de cada grupo e linhas entre os pontos de choque.
5. **Quatro perguntas para o debate**, com o que a ferramenta já sabe ao lado de cada uma e um campo para a conversa:
   - Em que os pressupostos dos grupos são diferentes? (ao lado: os pontos de choque)
   - Que partes interessadas concentram os pressupostos críticos? (ao lado: a contagem por parte)
   - Os grupos deram respostas diferentes para importância e certeza? (ao lado: os que dizem o mesmo e têm respostas diferentes)
   - Que pressuposto dos outros mais nos incomoda, e por quê? (cada grupo marca até 3)
6. **O que mudou?** (*modificação dos pressupostos*): para cada pressuposto do debate, **fica como está**, **muda** (com o texto novo, guardando o antigo) ou **sai**. Depois, a pergunta **"Todos aceitam?"**: sim, ainda não.

### 7.7 O que sai daqui? (Síntese)
1. **O que todos aceitam**: lista montada sozinha com os pressupostos marcados como aceitos. É a base do plano novo.
2. **Nasce um plano novo?**: sim, em parte, ou ainda não.
   - Se **sim** ou **em parte**: nome, descrição, o que ele aproveita de cada grupo e em que vai **além** deles. Os pressupostos aceitos aparecem ao lado, e dá para acrescentar outros.
   - Se **ainda não**: a ferramenta explica que o desacordo registrado também é resultado e mostra dois caminhos, voltar ao debate ou pesquisar o que falta.
3. **O que falta descobrir** (*livro de planejamento*): começa com os críticos que ainda não têm acordo. Para cada um: a pergunta a responder, como descobrir (pesquisa, teste em pequeno, consulta), quem cuida (por papel) e até quando.
4. **O que acompanhar**: para os pressupostos do plano novo, que sinal mostraria que ele deixou de ser verdade. Campo opcional.
5. A ferramenta **não escolhe** nem sugere um vencedor.

### 7.8 Relatório em PDF e em Word
- Dois botões: **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"** (ver `PADROES.md`), com o gerador de `_comum/gerador-word.js`.
- Capa, sumário, um capítulo por etapa (com "Proposto por"), pendências, glossário e referências em ABNT com link.
- **Os mapas como figuras** (imagem PNG no Word): um por grupo e o mapa de todos juntos.
- **Tabelas de verdade**: grupos, partes interessadas, pressupostos com importância e certeza, pontos de choque, **antes e depois do debate**, pressupostos aceitos e o que falta descobrir.
- **A regra do mapa escrita por extenso**, para que qualquer pesquisador possa refazer.
- Usa os **nomes técnicos** do método, com o glossário no final. O que estiver vazio aparece como pendência.

### 7.9 Exemplo fictício
O exemplo só serve para mostrar a ferramenta preenchida. Ele entra com **Carregar exemplo** e sai com **Resetar**.

**Sucos Boa Sombra, fábrica fictícia: voltar à garrafa de vidro retornável ou ficar no plástico, agora reciclado?**

- **Grupo A, "Retornável"** (produção e meio ambiente) e **Grupo B, "Plástico reciclado"** (vendas e finanças).
- **Pressupostos:**

| | Parte interessada | O grupo supõe que... | Importa | Certeza | Região |
|---|---|---|---|---|---|
| A1 | Consumidores | devolvem a garrafa se houver desconto | decisivo | pouca | crítico |
| A2 | Comerciantes | aceitam guardar as garrafas vazias | decisivo | quase nenhuma | crítico |
| A3 | Fornecedor de garrafas | entrega um vidro que aguenta muitas voltas | muito | boa | firme |
| A4 | Equipe de produção | aprende a operar a linha de lavagem | muito | boa | firme |
| A5 | Órgão ambiental | autoriza a água usada na lavagem | muito | pouca | crítico |
| A6 | Transportadora | tem espaço na volta para trazer os vazios | um pouco | quase total | secundário certo |
| A7 | Concorrentes | não copiam a ideia no primeiro ano | - | - | fora, pelo teste do contrário |
| B1 | Consumidores | não se dão ao trabalho de devolver | decisivo | pouca | crítico |
| B2 | Cooperativa de catadores | recolhe garrafas no volume necessário | decisivo | quase nenhuma | crítico |
| B3 | Comerciantes | preferem embalagem que não ocupa espaço | muito | quase total | firme |
| B4 | Fornecedor de garrafas | tem plástico reciclado próprio para bebida, a preço estável | decisivo | pouca | crítico |
| B5 | Órgão ambiental | não vai exigir a volta das embalagens | muito | quase nenhuma | crítico |
| B6 | Equipe de produção | segue com a linha atual, sem parar a fábrica | um pouco | quase total | secundário certo |
| B7 | Transportadora | tem espaço na volta dos caminhões | pouco | boa | secundário certo |

- **Pontos de choque:** A1 e B1 dizem o contrário; A2 e B3 dizem o contrário; A6 e B7 dizem o mesmo, com respostas diferentes.
- **Depois do debate:** A1 muda para "devolvem quando consomem no local, como em bares e restaurantes" e B1 muda para "quem leva para casa não se dá ao trabalho de devolver". A2 muda para "bares e restaurantes guardam os vazios se a coleta for semanal". Os três passam a ser aceitos por todos, e B3 também.
- **Plano novo:** vidro retornável nos bares e restaurantes da cidade, e plástico reciclado nos supermercados, com um teste de três meses.
- **O que falta descobrir:** quanto a cooperativa consegue recolher (B2), o preço do plástico reciclado (B4), a autorização da água (A5) e o que o órgão ambiental planeja exigir (B5).
- **O que o exemplo mostra:** os dois grupos discordavam sobre "o consumidor" porque pensavam em consumidores diferentes. Isso só apareceu quando o pressuposto foi escrito.
- Só nomes e dados inventados.

## 8. Critérios de aceite

1. As 7 etapas abrem a qualquer momento, sem bloqueio, inclusive com o estudo vazio. Um estudo novo começa em branco.
2. É possível cadastrar, editar, reordenar e apagar caminhos, grupos, partes interessadas e pressupostos, dentro dos limites da seção 7.
3. Mudar o nome de um item não apaga respostas nem ligações.
4. Com "Esconder o trabalho dos outros grupos" ligado, as etapas 3, 4 e 5 não mostram nada dos outros grupos.
5. Cada pressuposto cai na região certa do mapa, nas 16 combinações de respostas. As regiões do exemplo batem com a tabela da seção 7.9.
6. Pressuposto com resposta faltando não aparece no mapa e entra na lista "ainda sem lugar no mapa".
7. O teste do contrário com resposta "não" tira o pressuposto do mapa e do debate, sem apagá-lo, e dá para desfazer.
8. Pressupostos na mesma posição do mapa ficam todos visíveis, com o rótulo legível.
9. Os críticos já vêm marcados para o debate, e a escolha do grupo é respeitada mesmo que as respostas mudem depois.
10. Só é possível criar ponto de choque entre grupos diferentes.
11. A contagem de críticos por parte interessada bate com a conta feita à mão, inclusive com partes juntadas.
12. O pressuposto mudado no debate guarda o texto antigo, e o relatório mostra os dois.
13. A lista do que todos aceitam e a do que falta descobrir se atualizam sozinhas, sem apagar o que o usuário escreveu.
14. Não aparece soma, média, nota de grupo nem vencedor em lugar nenhum.
15. Apagar algo usado em outra etapa gera aviso e confirmação.
16. Um estudo no tamanho máximo (4 grupos, com 12 partes e 30 pressupostos cada) responde sem travar.
17. O PDF e o Word saem com o estudo completo ou incompleto e listam as pendências. O Word abre no Word, no LibreOffice e no Google Docs, com tabelas de verdade e mapas legíveis.
18. A guarda é automática no navegador, e dá para salvar e abrir o estudo em arquivo (`.sast.json`).
19. É um único arquivo HTML, que funciona sem internet e em navegadores a partir de 2017.
20. Nenhum dado sai do navegador: sem rastreadores, sem bibliotecas externas que enviem dados.
21. Toda a interface está em português. Grupos e regiões se distinguem por letra e palavra, e não só por cor.
22. **Para leigos:** cada etapa tem nome comum e pergunta-guia; cada passo tem selo com o termo técnico, "Como fazer, na prática" e "Saiba mais" recolhido; os avisos dizem o que fazer.
23. **Autoria:** a faixa e o bloco "Autores e textos originais" aparecem no Início, fechados; o relatório traz "Proposto por" e as referências completas.
24. **Tela inicial enxuta** e **explicação em cada etapa**, conforme o `PADROES.md` (conferido por teste).
25. **Sem travessões:** o arquivo não contém os caracteres de travessão nem de meia-risca (conferido por teste).

## 9. Desenvolvimento por etapas

| Etapa | Conteúdo |
|---|---|
| **A** | Estrutura (abas livres, guarda automática, arquivo), Início, etapas 1, 2 e 3. |
| **B** | Etapas 4 e 5: pressupostos, teste do contrário e mapa de importância e certeza. |
| **C** | Etapas 6 e 7: debate, síntese, relatório completo em PDF e Word, exemplo e revisão final. O `/registro` para o INPI fica para o final do projeto. |

## 10. O que é da ferramenta, e não do método

Fica escrito na tela ("Saiba mais") e no relatório:
- as **quatro respostas em palavras** para importância e certeza. As fontes lidas falam em "mais" e "menos", sem uma escala fixa;
- os **nomes das quatro regiões** em português;
- os **pontos de choque** com linhas no mapa, que ajudam a responder às perguntas do debate;
- **esconder o trabalho dos outros grupos** e o aviso de tarefa;
- os limites de quantidade e a sugestão de 3 a 6 pressupostos no debate.

## 11. Fora desta versão (anotado para a v2)

- **Cada grupo no seu computador**, com a junção dos arquivos na hora do debate. Na v1, os grupos se revezam na mesma tela, ou anotam no papel e alguém digita.
- Comparar pressupostos **dois a dois** para chegar a uma ordem de importância mais fina (a página de Cambridge cita o AHP).
- Análise dos argumentos por trás de cada pressuposto (dados, garantias e contestações).
- Trazer grupos e partes interessadas de um estudo do SSM, do CSH ou do SODA.

## 12. Privacidade (LGPD)

- Nada é coletado, enviado ou armazenado fora do navegador do usuário.
- A guarda automática fica só no navegador da pessoa e pode ser apagada com um botão.
- Participantes e responsáveis são registrados por papel ("Gerente de produção"), não por nome.
- O exemplo e os testes usam apenas dados fictícios.

## 13. Decisões do professor

- **21/12/2026:** pedido do professor: implementar seis guias novos para fechar a versão 1 da suíte. O SAST é o primeiro. Pasta `08-guia-sast/`. Padrões do `PADROES.md` aplicados desde o início.
- **21/12/2026:** exemplo fictício escolhido pelo professor: **garrafa retornável ou plástico reciclado** (Sucos Boa Sombra) ✔ (em vez da manutenção de um hospital ou do curso noturno híbrido).
- **21/12/2026:** spec aprovada ("Pode começar a construir o sast") ✔
