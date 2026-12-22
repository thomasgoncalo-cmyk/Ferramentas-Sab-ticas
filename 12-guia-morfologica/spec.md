# Spec: 12 · Guia Análise Morfológica (combinar as formas possíveis e tirar as impossíveis)

**Status:** aprovada pelo professor em 22/12/2026. Versão 1.0 construída no mesmo dia.
**Pasta:** `/12-guia-morfologica/`

---

## 1. O que é

É uma ferramenta no navegador que ajuda a **enxergar todas as formas que um problema ou uma solução pode tomar**, e a tirar do caminho as que não param em pé. O método é a **Análise Morfológica Geral** (*General Morphological Analysis*), criada pelo astrônomo Fritz Zwicky. Tom Ritchey a levou para o computador e para os problemas sociais e de política pública.

A ideia cabe em quatro passos:

1. **Dividir** o assunto em partes (ex.: lugar, quem cuida, quem paga).
2. **Listar** as formas que cada parte pode tomar (ex.: lugar no campus, no centro, casa alugada).
3. **Riscar** os pares de formas que não podem existir juntos.
4. **Ver** que combinações completas sobram, e explorar o que acontece quando se fixa uma forma.

| Peça | O que é | Exemplo |
|---|---|---|
| **Parte** (*parâmetro*) | Uma dimensão do problema | "Quem cuida do dia a dia?" |
| **Forma** (*valor*) | Um dos estados que a parte pode ter | "Uma empresa contratada" |
| **Quadro** (*campo morfológico*) | Uma coluna por parte, com as formas embaixo | O quadro da seção 7.9 |
| **Combinação** (*configuração*) | Uma forma de cada parte | "Casa alugada + empresa + taxa pequena + ..." |
| **Combinações que sobram** (*espaço solução*) | As que não têm nenhum par impossível | 363 de 1.296, no exemplo |

O resultado é um **quadro que responde a perguntas do tipo "e se?"**. O grupo clica em uma forma e o quadro mostra, na hora, o que ainda é possível nas outras partes.

**A ferramenta não diz qual combinação é a melhor.** Ela mostra o que é possível. Também não explica causas: só diz se as formas podem existir juntas.

**A ferramenta serve para qualquer assunto**: um serviço, um produto, uma política, um projeto, uma pesquisa ou um conjunto de cenários de futuro. O estudo começa sempre **em branco**. O caso da seção 7.9 é só um exemplo, que aparece quando o usuário clica em **Carregar exemplo**.

## 2. Para quem

- **Equipes que vão criar algo novo** e não querem ficar só nas duas ou três ideias de sempre.
- **Gestores e planejadores** que precisam montar cenários ou desenhos de um programa.
- **Estudantes de graduação e pós** que estão aprendendo PO soft e estruturação de problemas.
- **Pesquisadores** que querem construir uma tipologia (um quadro de tipos) com critério explícito.
- Serve para um grupo ou para uma pessoa sozinha. Ritchey recomenda grupos de até 6 ou 7 pessoas que conheçam o assunto.
- Pensada para o **usuário mais leigo**: quem nunca leu Zwicky ou Ritchey deve conseguir usar a ferramenta sem ler os livros antes.

## 3. Por que

Com seis partes e poucas formas em cada uma, já existem mais de mil combinações. Ninguém confere mil combinações à mão. O truque do método é conferir **pares**: o que não combina em um par derruba, de uma vez, todas as combinações que têm aquele par. A ferramenta:

- monta o quadro e **faz toda a conta sozinha**;
- pergunta **só sobre os pares que importam**, bloco por bloco;
- guarda **por que** cada par foi riscado, para que outra pessoa possa conferir;
- **separa o que é impossível do que é só indesejado**;
- deixa **explorar o quadro com cliques**;
- avisa quando uma forma nunca aparece, ou quando não sobra nada;
- produz um **relatório organizado e bem documentado**, em PDF e em Word.

### 3.1 Qual a diferença para o Guia SCA?

Os dois se parecem no meio do caminho: listam alternativas, marcam os pares que não combinam e deixam o computador montar o resto. O que muda é **o que entra** e **o que sai**.

**Em uma frase:** a **Análise Morfológica** pergunta *"que formas isto pode ter?"*. O **SCA** pergunta *"o que nós decidimos, e quando?"*.

| | **Análise Morfológica** | **SCA (Escolha Estratégica)** |
|---|---|---|
| **Serve para** | Abrir o leque e conhecer o terreno inteiro | Fechar decisões que dependem umas das outras |
| **O que vai em cada coluna** | Qualquer parte do assunto, inclusive o que **ninguém ali controla** (ex.: como estará a economia) | Uma **decisão** que o grupo precisa tomar |
| **Quantas colunas** | O assunto inteiro de uma vez, de 3 a 8 partes | Um foco pequeno, de 2 a 4 decisões por vez |
| **O que significa a marca do meio** | "Pode, com ressalva": é possível, mas não é o ideal | "Talvez": o grupo **não sabe** se combina |
| **O que se faz com o que sobra** | Explora com "e se?" e dá nome às combinações interessantes | Compara os caminhos por critérios e trata as incertezas |
| **O que sai no fim** | Um quadro do que é possível, com algumas combinações típicas | Um pacote: decidir agora, investigar, deixar para depois |
| **Tempo** | Não diz o que fazer primeiro | O que fazer primeiro é o centro do método |

**Como escolher, em três perguntas** (aparecem na tela, em "Qual a diferença para o Guia SCA?"):

1. Alguma coluna é algo que o grupo **não decide**? Se sim, Análise Morfológica.
2. O grupo já sabe **quais são as decisões** e precisa sair com um compromisso? Se sim, SCA.
3. Ainda não se sabe bem **o que é possível**? Comece pela Análise Morfológica e, depois, leve para o SCA as poucas decisões que restarem.

**O mesmo assunto nos dois**, moradia para estudantes: na Análise Morfológica, o grupo descobre que há 363 desenhos possíveis e que, com pressa, só servem a casa alugada e o auxílio em dinheiro. No SCA, com o desenho já escolhido, o grupo decide onde alugar, com que contrato e com que dinheiro, e o que ainda precisa investigar.

**Outros guias parecidos:** o **VFT** cria alternativas a partir dos valores, e a Análise Morfológica as cria a partir das partes do assunto. O **Robustness** olha a ordem das decisões no tempo e a liberdade que sobra depois.

Esta comparação foi feita para a suíte, a partir das duas literaturas. Na busca feita para esta spec não apareceu um artigo que compare os dois métodos diretamente.

## 4. Princípio central: navegação livre

O método é de idas e vindas. Ao conferir os pares, o grupo descobre que uma parte estava mal definida, e volta. Ritchey chama a conferência dos pares de "detector de lixo", porque ela mostra os conceitos confusos.

- As 7 etapas ficam em **abas sempre visíveis**, e dá para entrar em qualquer uma a qualquer momento.
- **Não há etapa bloqueada.** O relatório sai mesmo com etapas vazias.
- Mudar um texto **não apaga** as marcações dos pares.
- Uma forma nova entra com os pares "ainda não conferidos". A conta segue, e a tela avisa quantos faltam.
- Cada aba mostra um **status** (vazio / em andamento / preenchido), só como informação.
- Apagar uma parte ou forma que já tem marcações gera **aviso** com a lista do que sai junto, e só acontece com confirmação.
- O Início traz um aviso curto: *"Se um par for difícil de julgar, talvez uma das partes esteja mal explicada. Volte e reescreva."*

## 5. Amigável para leigos

1. **Cada etapa tem um nome comum e uma pergunta-guia.** O nome técnico aparece menor, ao lado:

   | Na tela | Nome do método | Pergunta-guia |
   |---|---|---|
   | 1 · Qual é a pergunta? | Formulação do problema | "O que queremos conhecer por inteiro?" |
   | 2 · De que partes isto é feito? | Parâmetros (*parameters*) | "O que pode variar de um caso para outro?" |
   | 3 · Que formas cada parte pode ter? | Valores e campo morfológico (*morphological field*) | "Quais são todas as formas, inclusive as estranhas?" |
   | 4 · O que não pode andar junto? | Verificação cruzada de consistência (*cross-consistency assessment*) | "Estas duas formas podem existir ao mesmo tempo?" |
   | 5 · O que sobra, e se...? | Espaço solução e modelo de inferência (*solution space*) | "Se isto for assim, o que ainda é possível?" |
   | 6 · Que combinações merecem um nome? | Configurações escolhidas | "Quais representam bem os tipos diferentes?" |
   | 7 · O que aprendemos? | Uso dos resultados | "O que o quadro mostrou, e o que faremos com isso?" |

2. **Passos numerados dentro de cada etapa**, com **perguntas em português comum**, o termo técnico num selo pequeno, **"Como fazer, na prática"** com um exemplo curto e **"Saiba mais"** recolhido.
3. **As marcas nunca se distinguem só pela cor**: "pode" leva um traço curto (hífen), "com ressalva" leva a letra K e "não pode" leva um X. São os sinais de Ritchey.
4. **Um bloco de pares por vez**, e nunca a tabela gigante logo de cara.
5. **A conta aparece em palavras**: "De 1.296 combinações, sobraram 363".
6. **Avisos que explicam o que fazer** (ex.: "Esta forma não combina com nenhuma de 'Quem cuida'. Reveja os X desta linha ou crie a forma 'não se aplica'.").
7. **Glossário** acessível em todas as etapas e também no relatório.
8. **Tela inicial enxuta** (padrão de todas as ferramentas): só boas-vindas curtas, título do estudo e botão **"Começar pela etapa 1 →"**. Sem frase de efeito no cabeçalho.
9. **"O que é esta etapa?" e "Explicação mais detalhada"** (padrão de todas as ferramentas): caixa curta no alto e, abaixo dela, o link fechado com **Para que serve**, **Como fazer**, **um ponto próprio da etapa** e **Cuidado**. Conteúdo previsto:

   | Etapa | Ponto próprio | Cuidado (erro mais comum) |
   |---|---|---|
   | 1 · Pergunta | A pergunta é **aberta**: "que formas pode ter...?". Zwicky pede que ela seja escrita de modo curto e exato. | Perguntar qual é a melhor solução. Isso vem depois: aqui se quer conhecer o conjunto. |
   | 2 · Partes | Uma parte **pode ser algo que ninguém controla**. É o que permite usar o método para cenários. | Pôr partes demais. Cada parte nova multiplica as combinações, e duas partes que dizem a mesma coisa só dão trabalho. |
   | 3 · Formas | As formas de uma parte devem **cobrir todos os casos** e **não se misturar** entre si. Quando a parte pode não existir, crie a forma "não se aplica". | Detalhar mais do que se sabe (ex.: faixas de preço exatas sem ter dados), ou apagar cedo a forma que parece absurda. |
   | 4 · Pares | A pergunta é só **"podem existir juntas?"**. Não importa qual causa qual. | Marcar X porque a combinação é ruim ou cara. X é para o impossível. O que é só indesejado tem lugar próprio, na etapa 5. |
   | 5 · O que sobra | **Qualquer parte pode ser o ponto de partida.** O grupo fixa uma ou várias formas e olha as outras. | Tratar o que sobrou como recomendação. Sobrar só quer dizer que nada foi riscado. |
   | 6 · Combinações | Procure combinações **bem diferentes entre si**, inclusive uma que surpreenda. | Escolher só as que o grupo já tinha em mente antes de começar. |
   | 7 · O que aprendemos | O quadro vale **tanto quanto os julgamentos** que entraram nele. Mudar um X muda o resultado. | Apresentar o número de combinações como prova. Ele depende das partes e formas que o grupo escreveu. |

10. **Nenhum travessão nos textos** (padrão de todas as ferramentas). Em células vazias de tabelas, usar "-".

## 6. Autoria e texto-base do método

- **Faixa de autoria** (dentro do bloco fechado "O que é a Análise Morfológica?" do Início): *"Análise Morfológica, método proposto por Fritz Zwicky (1969). A versão com verificação cruzada de consistência, feita em grupo e com computador, é de Tom Ritchey (1998, 2011)."*
- **Bloco "Autores e textos originais do método"** no Início, fechado até o usuário clicar, com uma frase sobre o que cada obra trouxe:
  - **A obra de origem:** ZWICKY, F. *Discovery, invention, research*: through the morphological approach. Toronto: Macmillan, 1969. (Edição alemã: *Entdecken, Erfinden, Forschen im morphologischen Weltbild*. München: Droemer Knaur, 1966.)
  - **Os usos em várias áreas:** ZWICKY, F.; WILSON, A. G. (ed.). *New methods of thought and procedure*. Berlin: Springer, 1967.
  - **O texto que apresenta o método, de graça:** RITCHEY, T. *General morphological analysis*: a general method for non-quantified modelling. Swedish Morphological Society, 2002, revisto em 2013 (adaptado de trabalho apresentado na 16th EURO Conference, Bruxelas, 1998). Disponível em: https://www.swemorph.com.
  - **O artigo na revista de PO:** RITCHEY, T. Problem structuring using computer-aided morphological analysis. *Journal of the Operational Research Society*, v. 57, n. 7, p. 792-801, 2006. DOI: 10.1057/palgrave.jors.2602177.
  - **O livro de referência:** RITCHEY, T. *Wicked problems, social messes*: decision support modelling with morphological analysis. Berlin: Springer, 2011. DOI: 10.1007/978-3-642-19653-9.
  - **As regras para conferir os pares, de graça:** RITCHEY, T. Principles of cross-consistency assessment in general morphological modelling. *Acta Morphologica Generalis*, v. 4, n. 2, p. 1-20, 2015. Disponível em: https://www.swemorph.com/pdf/amg-4-2-2015.pdf.
  - **O uso em cenários, com os limites:** JOHANSEN, I. Scenario modelling with morphological analysis. *Technological Forecasting and Social Change*, v. 126, p. 116-125, 2018. DOI: 10.1016/j.techfore.2017.05.016.
  - **O uso em estudos do futuro:** VOROS, J. Morphological prospection: profiling the shapes of things to come. *Foresight*, v. 11, n. 6, p. 4-20, 2009. DOI: 10.1108/14636680911004939.
  - **Em português, de graça:** SILVA, L. L. C. da. Análise morfológica da introdução de veículos elétricos no tráfego urbano de São Paulo. *Future Studies Research Journal*, v. 3, n. 1, p. 14-37, 2011. E o resumo do método em português, de Ritchey: https://swemorph.com/blurbs/gma-blurb-por.pdf.
- **Links clicáveis:** pelo DOI ou pelo endereço quando existem; nas outras, busca no Google Acadêmico. Só abrem ao clicar.
- **No relatório:** a linha "Proposto por" em cada capítulo, e referências em ABNT com link.
- **Em que esta spec se apoia (22/12/2026):** textos abertos, consultados por leitura assistida, e não página a página:
  - Ritchey (texto geral, versão 2013): o que é o método, a conta dos pares, os tipos de X e o uso do quadro para perguntas "e se?";
  - Ritchey (2015): primeiro decidir que partes têm ligação direta, depois conferir os pares; os sinais "-", K e X; a forma "nenhuma das anteriores"; o excesso de precisão; a parcela que costuma sobrar, entre 1% e 10%;
  - Ritchey (2006): grupos de até 6 ou 7 pessoas, 6 a 10 partes num quadro típico, de 2 a 15 dias de oficina, dois facilitadores;
  - um artigo de Ritchey sobre Zwicky: os cinco passos do método original;
  - Johansen (2018): os limites do método e o cuidado de agrupar o que sobra em poucos tipos;
  - Silva (2011) e o resumo em português de Ritchey: os termos em português.
- **O que não foi lido:** os livros de Zwicky (1969) e de Ritchey (2011), que são pagos. Os passos de Zwicky vieram citados por Ritchey. Para conferir a spec, o mais útil é o **artigo de Ritchey de 2006**.
- **Um ponto em que as fontes variam:** o que fazer com o que é proibido por valores ou regras (*restrição normativa*). O artigo de 2015 lista esse tipo ao lado dos outros dois. O texto geral avisa que ele não deve entrar na primeira conferência, porque antes é preciso saber o que é possível, para depois julgar o que é desejável. A ferramenta segue o aviso e trata o indesejado à parte, com um botão de ligar e desligar.
- **Críticas ao método, ditas na tela e no relatório:** toma tempo e pede boa condução; apoia-se em muitos julgamentos; não garante que nada foi esquecido; não explica causas; pode sobrar combinação demais para analisar.

## 7. O que a ferramenta faz

### 7.0 Início
- **Aberto:** só o cartão de boas-vindas: "Bem-vindo ao Guia Análise Morfológica", uma frase ("Um passo a passo para ver todas as formas que algo pode ter e tirar as que não funcionam, método de Fritz Zwicky, desenvolvido por Tom Ritchey."), o campo **Título do estudo** e o botão **"Começar pela etapa 1 →"**.
- **Fechados, abrem com um clique:** "O que é a Análise Morfológica?" (explicação curta, figura com um quadro pequeno e faixa de autoria), "Como usar", **"Qual a diferença para o Guia SCA?"** (a frase, a tabela e as três perguntas da seção 3.1, com link para o SCA), "Autores e textos originais do método" e "Glossário".
- Botões: **Carregar exemplo**, **Resetar**, **Salvar arquivo**, **Abrir arquivo**, **Apagar dados deste navegador**, e o link **"← Todos os guias"**.
- Nome do autor opcional e fora da guarda automática, como nas outras ferramentas.

### 7.1 Qual é a pergunta? (Formulação do problema)
1. **O que queremos conhecer por inteiro?**: uma pergunta aberta. A ferramenta oferece começos prontos ("Que formas pode ter...?", "Que futuros são possíveis para...?") e avisa se o texto pede a "melhor" opção.
2. **Para que vai servir o resultado?**: criar algo novo, montar cenários, classificar casos ou preparar uma decisão. Serve só para ajustar os exemplos da tela.
3. **O que fica de fora?**: os limites do estudo.
4. **Quem participa?**: até 8 participantes, por papel, com o que cada um conhece do assunto.

### 7.2 De que partes isto é feito? (Parâmetros)
1. **Lista de partes**, de 3 a 8, cada uma com nome curto, pergunta completa e explicação.
2. **O grupo controla esta parte?** (sim, em parte, não): aparece no quadro e ajuda a separar o que se escolhe do que só se acompanha.
3. **Teste da troca**, no "Saiba mais": se mudar esta parte não muda o assunto, ela pode sair. Se duas partes mudam sempre juntas, talvez sejam uma só.
4. A ordem das partes pode ser mudada, sem perder marcações.

### 7.3 Que formas cada parte pode ter? (Valores e quadro)
1. **De 2 a 7 formas por parte.** Dá para **colar várias linhas** de uma vez.
2. **Duas perguntas de conferência**, por parte: "Todo caso cabe em alguma destas formas?" e "Um caso pode estar em duas ao mesmo tempo?". Se puder, a tela explica como arrumar.
3. **Botão "não se aplica"**: acrescenta essa forma quando a parte pode não existir.
4. **O quadro** (*campo morfológico*), que se monta sozinho, uma coluna por parte.
5. **A conta em palavras**: "4 x 4 x 3 x 3 x 3 x 3 = 1.296 combinações".
6. **Limite de 100 mil combinações.** Perto dele, a ferramenta sugere juntar formas ou dividir o estudo. Acima dele, o quadro continua editável, mas a etapa 5 espera a redução.

### 7.4 O que não pode andar junto? (Verificação cruzada de consistência)
1. **Que partes têm ligação direta?**: para cada par de partes, sim ou não. Só os blocos ligados são conferidos. Uma ligação que passa por uma terceira parte não conta, para não riscar duas vezes a mesma coisa.
2. **Um bloco por vez**, em tabela, com três marcas:

   | Marca | Na tela | Quando usar |
   |---|---|---|
   | **-** | Pode | As duas formas podem existir juntas |
   | **K** | Pode, com ressalva | É possível, mas não é o ideal ou está no limite |
   | **X** | Não pode | É impossível |

3. **Por que não pode?**: todo X pede o tipo e uma frase curta. **Contradição** (*lógica*: as duas ideias se negam) ou **não funciona na prática** (*empírica*: não há como, pelo que se sabe hoje). O motivo pode ficar para depois, e a falta aparece como pendência.
4. **Atalho "o resto pode"**: preenche o bloco com "-" depois que o grupo marcou os X e K. A tela pede confirmação de que o bloco foi lido.
5. **Discordância**: se o grupo não chega a um acordo, o par fica como "em discussão". Ele **não elimina** combinações e entra na lista de pendências.
6. **Avisos:** forma que só tem X com uma parte inteira; blocos ligados sem conferir; muitos X num bloco só (convite para rever se a ligação é mesmo direta).
7. **A tabela inteira** (*matriz de consistência*), só para leitura, com todos os blocos.

### 7.5 O que sobra, e se...? (Espaço solução)
1. **O placar:** "De 1.296 combinações, sobraram 363 (28%)", e quantas não têm nenhuma ressalva.
2. **O quadro interativo**, o coração da ferramenta. O usuário clica em uma forma e ela fica **fixa**. Nas outras colunas, cada forma mostra se **ainda é possível** (com o número de combinações) ou se **ficou de fora**. Dá para fixar várias, em qualquer coluna, inclusive duas na mesma coluna (uma ou outra).
3. **Por que esta forma ficou de fora?**: clicar nela mostra o par que a impede e o motivo escrito na etapa 4. Quando nenhum par sozinho explica, a ferramenta diz que é o conjunto que impede.
4. **O que não queremos** (*restrição normativa*): o grupo marca pares que são possíveis, mas inaceitáveis, com o motivo. Um botão liga e desliga esse filtro, e o placar mostra os dois números.
5. **Esconder as que têm ressalva**: outro botão, também reversível.
6. **Guardar uma pergunta "e se?"**: o usuário salva as formas fixadas, com o que o quadro mostrou e um comentário. Vai para o relatório.
7. **Lista das combinações**, em páginas, com botão para guardar qualquer uma na etapa 6.
8. **Sinais:** nenhuma combinação sobrou (com os X que mais eliminam, para rever primeiro); sobrou mais de 10% (convite para rever os pares ou explorar por partes, porque Ritchey costuma ver entre 1% e 10%); forma que nunca aparece. São lembretes, e não erros.

### 7.6 Que combinações merecem um nome? (Configurações escolhidas)
1. **De 2 a 8 combinações**, escolhidas na etapa 5 ou montadas forma por forma. Se a combinação tiver um X, a tela mostra qual é e não a aceita como possível.
2. Para cada uma: **um nome** que ajude a lembrar, **uma história curta** e as ressalvas que ela traz (a ferramenta já lista os K).
3. **O que as separa?**: tabela com as combinações lado a lado, e o número de partes em que cada par difere. Se duas diferem em só uma parte, a tela pergunta se são mesmo tipos diferentes.
4. **O que ficou sem representante?**: formas possíveis que não aparecem em nenhuma das escolhidas.
5. **Não há nota nem ordem de preferência.**

### 7.7 O que aprendemos? (Uso dos resultados)
1. **O que surpreendeu?**, **o que se mostrou impossível?** e **o que é mais apertado do que parecia?**, com as perguntas "e se?" guardadas ao lado.
2. **Que julgamentos pesam mais?**: a ferramenta mostra os cinco X que mais eliminam, com quantas combinações voltariam se cada um fosse retirado. O grupo diz se está seguro de cada um.
3. **O que conferir antes de seguir?**: os pares em discussão e os X inseguros, com responsável (por papel) e prazo.
4. **Para onde vai agora?**: aprofundar uma combinação, levar as decisões para o **Guia SCA**, comparar valores no **Guia VFT**, ou refazer o quadro com outro grupo. Só indica o caminho, sem passar dados.

### 7.8 Relatório em PDF e em Word
- Dois botões: **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"** (ver `PADROES.md`), com o gerador de `_comum/gerador-word.js`.
- Capa, sumário, um capítulo por etapa (com "Proposto por"), pendências, limites do método, glossário e referências em ABNT com link.
- **Figuras** (imagem PNG no Word): o quadro completo e um quadro para cada combinação com nome, com as formas dela em destaque.
- **Tabelas de verdade**: partes e formas, um bloco de pares por tabela, todos os X com tipo e motivo, os pares indesejados, as perguntas "e se?", as combinações lado a lado e os julgamentos que mais pesam.
- **Combinações que sobraram**: a lista completa até 60. Acima disso, o relatório traz a contagem por forma e as combinações com nome, e explica como refazer a conta.
- Usa os **nomes técnicos** do método, com o glossário no final. O que estiver vazio aparece como pendência.

### 7.9 Exemplo fictício (escolhido pelo professor)
O exemplo só serve para mostrar a ferramenta preenchida. Ele entra com **Carregar exemplo** e sai com **Resetar**.

**Universidade Serra do Juá (fictícia): que formas pode ter a moradia para estudantes?**

| | A · Lugar | B · Quem cuida | C · Quem pode morar | D · Quanto o aluno paga | E · Como se mora | F · Quando começa |
|---|---|---|---|---|---|---|
| **1** | Prédio novo no campus | Servidores da universidade | Só alunos de baixa renda | Nada | Quarto individual | Em até 6 meses |
| **2** | Prédio vazio reformado no centro | Empresa contratada | Baixa renda primeiro, depois os demais | Uma taxa pequena | Quarto para duas a quatro pessoas | De 1 a 2 anos |
| **3** | Casas alugadas pela universidade | Associação dos estudantes moradores (a criar) | Qualquer aluno, por sorteio | Um valor que cobre os custos | Casa inteira dividida | Em 3 anos ou mais |
| **4** | Auxílio em dinheiro, e o aluno aluga onde quiser | Não se aplica: cada um cuida da sua | - | - | - | - |

- **A conta:** 4 x 4 x 3 x 3 x 3 x 3 = **1.296 combinações**. São 166 pares ao todo, mas só 7 blocos têm ligação direta (AB, AD, AE, AF, BD, BF e CD), com **85 pares** para conferir.
- **Pares que não podem (15 X):**

  | Par | Tipo | Motivo |
  |---|---|---|
  | A1, A2 e A3 com B4 | Na prática | Um imóvel da universidade, ou alugado por ela, precisa de quem cuide |
  | A4 com B1, B2 e B3 | Contradição | No auxílio não há imóvel da universidade para cuidar |
  | A4 com D2 e D3 | Contradição | O aluno recebe o dinheiro, e não paga à universidade |
  | A1 e A2 com E3 | Contradição | Um prédio de quartos não é uma casa inteira |
  | A1 com F1 e F2 | Na prática | Projeto, licitação e obra não cabem no prazo |
  | A2 com F1 | Na prática | A reforma não termina em 6 meses |
  | B3 com F1 | Na prática | A associação ainda precisa ser criada |
  | C1 com D3 | Na prática | O aluno de baixa renda não consegue pagar o custo cheio |

- **Pares com ressalva (4 K):** A3 com E1 (casas têm poucos quartos), A3 com F1 (é preciso achar várias casas depressa), B2 com D1 (a universidade paga a empresa sozinha), C2 com D3 (afasta parte de quem mais precisa).
- **O que sobra: 363 combinações (28%)**, das quais 207 sem nenhuma ressalva. Como passa de 10%, a tela sugere explorar por partes.
- **O que não queremos (1 par):** C3 com D1, moradia de graça por sorteio, porque o dinheiro público deixaria de ir primeiro a quem precisa. Com o filtro ligado, sobram **312**.
- **Perguntas "e se?"** (com o filtro do indesejado desligado):
  - *E se precisar começar em até 6 meses?* Sobram **57**. Só servem as casas alugadas (48) e o auxílio (9). A associação dos moradores fica de fora.
  - *E se a associação dos estudantes cuidar?* Sobram **96**, e nenhuma começa em até 6 meses.
  - *E se for só para baixa renda e em até 6 meses?* Sobram **15**, e só **3** sem ressalva, todas com o auxílio em dinheiro.
- **Quatro combinações com nome:**

  | Nome | Combinação | Ressalvas |
  |---|---|---|
  | **Socorro rápido** | A4 B4 C1 D1 E3 F1 | - |
  | **Casas espalhadas** | A3 B1 C1 D2 E3 F1 | A3 com F1 |
  | **Vida no centro** | A2 B3 C2 D2 E2 F2 | - |
  | **Casa no campus** | A1 B1 C1 D1 E2 F3 | - |

  As duas mais parecidas (Socorro rápido e Casas espalhadas) diferem em 3 das 6 partes. Socorro rápido e Vida no centro diferem em todas.
- **O que o exemplo mostra:** a pressa decide mais do que parecia. Quem quer moradia já no próximo semestre abre mão, sem perceber, do prédio próprio e da gestão pelos estudantes. O quadro também sugere um caminho em etapas: começar com o auxílio e preparar, enquanto isso, o prédio do centro.
- Contagens conferidas por programa, em `testes/teste_morfologica.py`. Só nomes e dados inventados.

**Outras duas opções de exemplo:**
- **Que formas pode ter um curso de extensão para agricultores?** Partes: onde, quando, quem ensina, como se aprende, quem paga e como se comprova.
- **Que futuros são possíveis para o comércio de rua de uma cidade média daqui a dez anos?** É um caso de cenários, com partes que ninguém controla sozinho (renda, compras pela internet, transporte). É o que fica mais longe do SCA.

## 8. Critérios de aceite

1. As 7 etapas abrem a qualquer momento, sem bloqueio, inclusive com o estudo vazio. Um estudo novo começa em branco.
2. É possível cadastrar, editar, reordenar, colar em lote e apagar partes e formas. Mudar um texto ou a ordem não apaga marcações.
3. As combinações que sobram são **exatamente** as que não têm nenhum X em bloco ligado (conferido por teste contra uma conta independente, inclusive nos casos de zero e de nenhum X).
4. K, "em discussão" e "não conferido" **não eliminam** combinações. O placar informa quantos pares faltam conferir.
5. Desligar a ligação entre duas partes deixa de aplicar os X do bloco, guarda as marcações e avisa. Religar traz tudo de volta.
6. Ao fixar formas, cada número do quadro bate com a contagem das combinações restantes. Duas formas fixas na mesma coluna valem como "uma ou outra".
7. "Por que ficou de fora?" mostra o par e o motivo certos, ou diz que é o conjunto que impede.
8. O filtro do indesejado e o das ressalvas ligam e desligam sem mudar as marcações da etapa 4.
9. Todo X tem tipo e motivo, ou aparece como pendência.
10. Os avisos previstos (forma sem par possível, nada sobrou, sobrou mais de 10%, forma que nunca aparece) surgem quando a regra manda e só então.
11. Com 100 mil combinações, a resposta a um clique no quadro sai em até 1 segundo num computador comum. Acima do limite, a tela explica o que fazer e não trava.
12. Uma combinação com X não entra como possível na etapa 6. Se uma mudança posterior a tornar impossível, ela continua guardada, com aviso.
13. Os números do exemplo batem com a seção 7.9.
14. Não aparece nota, peso nem ordem de preferência em lugar nenhum.
15. **A diferença para o SCA** está no Início, em bloco fechado, com a frase, a tabela, as três perguntas e o link que funciona.
16. Apagar uma parte ou forma com marcações gera aviso, com a lista do que sai junto, e confirmação.
17. O PDF e o Word saem com o estudo completo ou incompleto e listam as pendências. O Word abre no Word, no LibreOffice e no Google Docs, com tabelas de verdade e figuras legíveis.
18. A guarda é automática no navegador, e dá para salvar e abrir o estudo em arquivo (`.morfo.json`).
19. É um único arquivo HTML, que funciona sem internet e em navegadores a partir de 2017.
20. Nenhum dado sai do navegador: sem rastreadores, sem bibliotecas externas que enviem dados.
21. Toda a interface está em português. As marcas e as situações se distinguem por sinal, letra ou palavra, e não só por cor. O quadro pode ser usado só com o teclado.
22. **Para leigos:** cada etapa tem nome comum e pergunta-guia; cada passo tem selo com o termo técnico, "Como fazer, na prática" e "Saiba mais" recolhido; os avisos dizem o que fazer.
23. **Autoria:** a faixa e o bloco "Autores e textos originais" aparecem no Início, fechados; o relatório traz "Proposto por" e as referências completas.
24. **Tela inicial enxuta**, **explicação em cada etapa** e link **"← Todos os guias"**, conforme o `PADROES.md` (conferido por teste).
25. **Sem travessões:** o arquivo não contém os caracteres de travessão nem de meia-risca (conferido por teste).
26. O guia entra na tela inicial da suíte, com imagem e relatório de exemplo. O texto "Use quando" dele e o do SCA deixam clara a diferença.

## 9. Desenvolvimento por etapas

| Etapa | Conteúdo |
|---|---|
| **A** | Estrutura (abas livres, guarda automática, arquivo), Início, etapas 1 a 3, com o quadro e a conta. |
| **B** | Etapa 4 (ligações, blocos de pares, motivos e avisos) e etapa 5 (conta, quadro interativo, filtros e perguntas "e se?"). |
| **C** | Etapas 6 e 7, relatório completo em PDF e Word, exemplo, tela inicial da suíte e revisão final. O `/registro` para o INPI fica para o final do projeto. |

**O que se aproveita do Guia SCA:** a marcação de pares e a conta das combinações. **O que é novo:** o quadro interativo, que é a parte mais trabalhosa, a explicação do "ficou de fora" e o limite maior de combinações.

## 10. O que é da ferramenta, e não do método

Fica escrito na tela ("Saiba mais") e no relatório:
- a divisão em **7 etapas**. Zwicky descreve cinco passos: formular o problema, achar as partes, montar o quadro, examinar as soluções e aplicar as melhores;
- os limites de 3 a 8 partes, 2 a 7 formas e 100 mil combinações. Ritchey trabalha com 6 a 10 partes num quadro típico;
- a situação "em discussão" e a regra de que ela não elimina nada;
- o filtro do indesejado como passo separado e reversível;
- a lista dos X que mais eliminam. Johansen recomenda testar o efeito de mudar os julgamentos, mas a forma de mostrar é da ferramenta;
- a contagem de partes em que duas combinações diferem;
- a tabela de diferenças para o SCA e as três perguntas para escolher.

## 11. Fora desta versão (anotado para a v2)

- **Dois quadros ligados**, um de cenários e outro de estratégias, para ver que estratégia resiste a que cenário. Ritchey usa muito essa ligação.
- Mandar partes e formas para o Guia SCA com um botão.
- Agrupar sozinho as combinações parecidas.
- Vários grupos preenchendo o mesmo quadro, com comparação das marcas.
- Probabilidades ou pesos nas formas.

## 12. Privacidade (LGPD)

- Nada é coletado, enviado ou armazenado fora do navegador do usuário.
- A guarda automática fica só no navegador da pessoa e pode ser apagada com um botão.
- Participantes e responsáveis são registrados por papel ("Pró-reitoria de assuntos estudantis"), não por nome.
- O exemplo e os testes usam apenas dados fictícios.

## 13. Decisões do professor

- **21/12/2026:** pedido do professor: implementar seis guias novos para fechar a versão 1 da suíte. A Análise Morfológica é o quinto. Pasta `12-guia-morfologica/`. Padrões do `PADROES.md` aplicados desde o início.
- **22/12/2026:** spec aprovada, com o exemplo da moradia para estudantes.

**Ajustes feitos na construção:** no quadro, uma coluna que já tem uma forma fixa mostra "+ incluir" nas outras, com quantas combinações cada uma acrescentaria. O sinal de "mais de 10%" só aparece depois do primeiro X. Um X de que o grupo não está seguro continua à vista na etapa 7, mesmo que outros passem a pesar mais. O botão "Repetir o motivo de cima" evita digitar o mesmo motivo várias vezes. No relatório, um quadro alto demais para a folha sai em duas figuras.
