# Spec: 07 · Guia Robustness Analysis (Análise de Robustez)

**Status:** implementada na versão 1.0 (21/12/2026) · spec aprovada pelo professor
**Pasta:** `/07-guia-robustness/`

---

## 1. O que é

É uma ferramenta no navegador que conduz uma pessoa ou um grupo pela **Análise de Robustez** (*Robustness Analysis*), método de Jonathan Rosenhead, que nasceu de trabalhos com Shiv Gupta (1968) e Martin Elton (1972).

A ideia central é que, quando o futuro é muito incerto, não vale a pena procurar o plano perfeito para um futuro que talvez não aconteça. Vale mais escolher bem **o primeiro passo**: aquele que deixa abertos mais caminhos bons, seja qual for o futuro. Um passo assim é chamado de **robusto**. O lema do método é "mantenha as suas opções abertas".

O usuário descreve quatro coisas: os **primeiros passos** possíveis (o que dá para decidir agora), os **futuros** que podem acontecer, as **chegadas** (as situações em que a organização pode estar daqui a alguns anos) e a nota de cada chegada em cada futuro. A ferramenta faz a conta e mostra um **quadro de passos por futuros**.

O resultado não é "a resposta certa" calculada. É uma conversa bem informada sobre **com o que se comprometer agora e o que deixar para decidir depois**.

**A ferramenta serve para qualquer decisão que possa ser tomada por partes**: de empresa, órgão público, cooperativa, hospital, escola, comunidade ou até da vida pessoal. O estudo começa sempre **em branco**. O caso da seção 7.9 é só um exemplo, que aparece quando o usuário clica em **Carregar exemplo**.

## 2. Para quem

- **Gestores, planejadores e facilitadores** que precisam decidir algo agora sem saber como o futuro será.
- **Estudantes de graduação e pós** que estão aprendendo métodos de estruturação de problemas (PO soft).
- **Pesquisadores** que precisam documentar a aplicação do método num artigo, dissertação ou tese.
- Pensada para o **usuário mais leigo**: quem nunca leu Rosenhead deve conseguir usar a ferramenta sem ler os livros antes.

## 3. Por que

A conta do método é simples, mas é repetida muitas vezes: com 5 passos, 3 futuros e 8 chegadas, já são 24 notas e 30 resultados. À mão, é fácil errar e difícil refazer quando alguém muda uma nota. A ferramenta:

- ajuda a separar **o que se decide agora** do que é apenas **plano para depois**;
- incentiva a pensar em **futuros bem diferentes entre si**, e não só no mais esperado;
- **faz as contas** e refaz tudo na hora, a cada mudança;
- mostra **de onde veio cada número**, com a lista das chegadas contadas;
- mostra os **dois lados**: os caminhos bons que o passo deixa abertos e os ruins em que ele ainda pode dar;
- produz um **relatório organizado e bem documentado**, em PDF e em Word.

**Diferença para o Guia SCA:** o SCA parte de várias decisões ligadas entre si e compara combinações delas. A Análise de Robustez parte do **tempo**: o que decidir primeiro e quanta liberdade sobra depois. Os dois combinam: as combinações achadas no SCA podem virar as chegadas daqui.

## 4. Princípio central: navegação livre

Ao dar as notas, o grupo costuma lembrar de uma chegada nova; ao ver o quadro, percebe que faltava um futuro. Por isso, como nos guias anteriores:

- As 7 etapas ficam em **abas sempre visíveis**, e dá para entrar em qualquer uma a qualquer momento.
- **Não há etapa bloqueada.** O relatório sai mesmo com etapas vazias.
- Cada aba mostra um **status** (vazio / em andamento / preenchido), só como informação.
- Os botões "← anterior / Próximo →" são sugestão, não obrigação.
- O Início traz um aviso curto: *"Volte a qualquer etapa quando surgir uma ideia nova. Isso faz parte do método."*
- Apagar um passo, um futuro ou uma chegada que já tem marcações ou notas gera **aviso**, e só acontece com confirmação.

## 5. Amigável para leigos

1. **Cada etapa tem um nome comum e uma pergunta-guia.** O nome técnico aparece menor, ao lado:

   | Na tela | Nome do método | Pergunta-guia |
   |---|---|---|
   | 1 · Qual é a decisão? | Situação de planejamento e horizonte (*planning horizon*) | "O que precisamos decidir, e até quando estamos olhando?" |
   | 2 · Que primeiro passo podemos dar? | Compromissos iniciais (*initial commitments*) | "O que dá para decidir agora?" |
   | 3 · Como o futuro pode ser? | Futuros (*futures*) | "Que situações, fora do nosso controle, podem acontecer?" |
   | 4 · Aonde podemos chegar? | Configurações (*configurations*) e compatibilidade | "Como podemos estar no fim do período, e que passos deixam isso possível?" |
   | 5 · Como cada chegada se sai? | Desempenho das configurações em cada futuro | "Se este futuro acontecer, esta chegada é boa ou ruim?" |
   | 6 · Que passo deixa mais portas abertas? | Robustez (*robustness*) e debilidade (*debility*) | "Que passo mantém mais caminhos bons, e que passo ainda pode acabar mal?" |
   | 7 · O que fazemos agora? | Compromisso e plano | "Com o que nos comprometemos hoje, e o que deixamos para decidir depois?" |

2. **Passos numerados dentro de cada etapa**, cada um num bloco próprio.
3. **Perguntas em português comum**, com o termo técnico num selo pequeno.
4. **"Como fazer, na prática"** em cada passo, com um exemplo curto do caso fictício.
5. **"Saiba mais" recolhido** com a explicação técnica de cada passo.
6. **Não poluir a tela:** cada recurso aparece só quando faz sentido (ex.: a comparação entre futuros só aparece quando há dois ou mais).
7. **Avisos que explicam o que fazer** (ex.: "Nenhum passo leva à chegada 'Frota toda a gás'. Marque na etapa 4 que passos a deixam possível, ou apague a chegada.").
8. **Glossário** acessível em todas as etapas e também no relatório.
9. **Termos explicados na primeira vez que aparecem**: robustez, debilidade, compromisso, configuração, horizonte.
10. **Tela inicial enxuta** (padrão de todas as ferramentas): só boas-vindas curtas, título do estudo e botão **"Começar pela etapa 1 →"**. Sem frase de efeito no cabeçalho.
11. **"O que é esta etapa?" e "Explicação mais detalhada"** (padrão de todas as ferramentas): caixa curta no alto e, abaixo dela, o link fechado com **Para que serve**, **Como fazer**, **um ponto próprio da etapa** e **Cuidado**. Conteúdo previsto:

    | Etapa | Ponto próprio | Cuidado (erro mais comum) |
    |---|---|---|
    | 1 · Decisão | O método pede **duas condições**: a incerteza é grande demais para decidir com confiança, e a decisão pode ser tomada **por partes**. Se tudo se decide de uma vez, outro método serve melhor. | Confundir **decisão** com **plano**. Decisão compromete recursos e só se desfaz com outra decisão. Plano é uma intenção, que pode mudar. |
    | 2 · Primeiros passos | Aqui entra só o que se decide **agora**. O resto do caminho fica aberto de propósito. | Escrever o plano inteiro como se fosse o primeiro passo ("trocar toda a frota até 2034"). |
    | 3 · Futuros | Os futuros servem para **contrastar**, e não para acertar a previsão. Nenhuma lista garante que o futuro que vai acontecer esteja nela. | Olhar só para o futuro mais esperado. O passo que é o melhor para uma única previsão só mantém liberdade por acaso. |
    | 4 · Chegadas | A pergunta é de **sim ou não**: depois deste passo, ainda dá para chegar lá? | Fazer uma lista longa demais, ou com chegadas quase iguais. Cada chegada conta na conta, e as repetidas puxam o resultado para um lado. |
    | 5 · Notas | A pergunta é se a chegada é **boa o bastante** naquele futuro, na opinião de quem vai decidir. Não é preciso achar a melhor. | Dar a nota pensando no futuro mais provável, e não no futuro da coluna. |
    | 6 · Resultado | **Robustez** mostra os caminhos bons que continuam abertos. **Debilidade** mostra os ruins em que ainda se pode cair. Um passo pode ter as duas altas. | Tratar a conta como regra e escolher o maior número. Rosenhead diz que o método oferece uma **linguagem** para conversar sobre opções, e não uma regra de decisão. |
    | 7 · Agora | O compromisso é **só com o primeiro passo**. O resto é plano, e será revisto quando o futuro ficar mais claro. | Sair da reunião com o plano todo fechado e perder a liberdade que o método ajudou a manter. |

12. **Nenhum travessão nos textos** (padrão de todas as ferramentas). Em células vazias de tabelas, usar "-".

## 6. Autoria e texto-base do método

- **Faixa de autoria** (dentro do bloco fechado "O que é a Análise de Robustez?" do Início): *"Método proposto por Jonathan Rosenhead, a partir de trabalhos com Shiv K. Gupta (1968) e Martin Elton (1972)."*
- **Bloco "Autores e textos originais do método"** no Início, fechado até o usuário clicar, com uma frase sobre o que cada obra trouxe:
  - **Texto-base:** ROSENHEAD, J. Robustness analysis: keeping your options open. In: ROSENHEAD, J.; MINGERS, J. (ed.). *Rational analysis for a problematic world revisited*. 2. ed. Chichester: Wiley, 2001. p. 181-207. O método explicado pelo autor.
  - **Prática:** ROSENHEAD, J. Robustness to the first degree. No mesmo livro, p. 209-223.
  - **Resumo do autor, de graça:** ROSENHEAD, J. Robustness analysis. *Newsletter of the European Working Group "Multiple Criteria Decision Aiding"*, Fall 2002, seção Forum. Disponível em: http://www.cs.put.poznan.pl/ewgmcda/pdf/ForRosenh.pdf.
  - **Origem (1):** GUPTA, S. K.; ROSENHEAD, J. Robustness in sequential investment decisions. *Management Science*, v. 15, n. 2, p. B18-B29, 1968. DOI: 10.1287/mnsc.15.2.B18.
  - **Origem (2):** ROSENHEAD, J.; ELTON, M.; GUPTA, S. K. Robustness and optimality as criteria for strategic decisions. *Operational Research Quarterly*, v. 23, n. 4, p. 413-431, 1972. DOI: 10.1057/jors.1972.72.
  - **Debilidade:** CAPLIN, D. A.; KORNBLUTH, J. S. H. Multiobjective investment planning under uncertainty. *Omega*, v. 3, n. 4, p. 423-441, 1975. DOI: 10.1016/0305-0483(75)90006-7.
  - **Metodologia:** ROSENHEAD, J. Planning under uncertainty: II. A methodology for robustness analysis. *Journal of the Operational Research Society*, v. 31, n. 4, p. 331-341, 1980. DOI: 10.1057/jors.1980.60.
  - **Aplicação na saúde:** BEST, G.; PARSTON, G.; ROSENHEAD, J. Robustness in practice: the regional planning of health services. *Journal of the Operational Research Society*, v. 37, n. 5, p. 463-478, 1986. DOI: 10.1057/jors.1986.81.
  - **Definição rigorosa:** WONG, H.-Y.; ROSENHEAD, J. A rigorous definition of robustness analysis. *Journal of the Operational Research Society*, v. 51, n. 2, p. 176-182, 2000. DOI: 10.1057/palgrave.jors.2600868.
  - **Aplicação no Brasil, de graça:** NAMEN, A. A.; BORNSTEIN, C. T.; ROSENHEAD, J. The use of robustness analysis for planning actions in a poor Brazilian community. *Pesquisa Operacional*, v. 30, n. 2, p. 267-280, 2010. DOI: 10.1590/S0101-74382010000200002.
- **Links clicáveis:** pelo DOI ou pelo endereço quando existem; nas outras, busca no Google Acadêmico. Só abrem ao clicar.
- **No relatório:** a linha "Proposto por" em cada capítulo, e referências em ABNT com link.
- **Em que esta spec se apoia (21/12/2026), só textos abertos:**
  - o resumo de Rosenhead (2002): as duas condições, os elementos, a conta por futuro e os cuidados;
  - o artigo brasileiro de 2010, com Rosenhead entre os autores: a escala de notas, a debilidade e a escolha final do grupo;
  - a tese de E. Rizakou (London School of Economics, 1995): a fórmula escrita da robustez e da debilidade, e a atribuição da debilidade a Caplin e Kornbluth.
- **O que não foi lido, por ser pago:** os capítulos do livro de 2001 e os artigos de 1968, 1972, 1975, 1980, 1986 e 2000. Deles, foram conferidos só os dados da referência (e o resumo, quando há). O mais útil para conferir a etapa 6 é **Wong e Rosenhead (2000)**, porque ele revisa a definição da conta.

## 7. O que a ferramenta faz

### 7.0 Início
- **Aberto:** só o cartão de boas-vindas: "Bem-vindo ao Guia Robustness Analysis", uma frase ("Um passo a passo para decidir o primeiro passo quando o futuro é incerto, método de Jonathan Rosenhead."), o campo **Título do estudo** e o botão **"Começar pela etapa 1 →"**.
- **Fechados, abrem com um clique:** "O que é a Análise de Robustez?" (explicação curta, figura de passos que se abrem em caminhos, e faixa de autoria), "Como usar", "Autores e textos originais do método" e "Glossário".
- Botões: **Carregar exemplo**, **Resetar**, **Salvar arquivo**, **Abrir arquivo**, **Apagar dados deste navegador**.
- Nome do autor opcional e fora da guarda automática, como nas outras ferramentas.

### 7.1 Qual é a decisão? (Situação e horizonte)
1. **O que precisamos decidir?**: uma ou duas frases.
2. **Até quando estamos olhando?** (*horizonte de planejamento*): um ano ou um prazo ("daqui a 8 anos").
3. **O que não sabemos?**: lista curta das incertezas que pesam. Elas ajudam a montar os futuros na etapa 3.
4. **Este método serve para o caso?**: duas perguntas de sim ou não ("O futuro é incerto demais para decidir tudo agora?" e "Dá para decidir por partes?"). Se alguma resposta for não, a ferramenta explica e sugere outro guia, mas não bloqueia.
5. **Quem participa?**: por papel, e não por nome de pessoa (LGPD).

### 7.2 Que primeiro passo podemos dar? (Compromissos iniciais)
1. **Lista de passos**, de 2 a 8, com nome curto e descrição. Um passo pode ser uma decisão ou um pequeno conjunto de decisões tomadas juntas.
2. **O que este passo compromete?**: campo opcional (dinheiro, contrato, terreno, imagem).
3. A ferramenta lembra de incluir **"esperar"** ou **"testar em pequeno"**, quando fizer sentido. É uma sugestão da ferramenta, e o usuário pode ignorar.

### 7.3 Como o futuro pode ser? (Futuros)
1. **Lista de futuros**, de 1 a 6, com nome curto e uma descrição de duas ou três frases. O artigo brasileiro usou três.
2. **Ajuda para montar**: para cada incerteza da etapa 1, a pergunta "e se for para um lado? e se for para o outro?".
3. Aviso quando há só um futuro (o método continua valendo, mas perde o principal, que é o contraste).
4. **Não se pede probabilidade.** O método é para quando ela não faz sentido.

### 7.4 Aonde podemos chegar? (Configurações e compatibilidade)
1. **Lista de chegadas**, de 2 a 20, com nome curto e descrição. Aviso a partir de 12, porque o número de notas cresce depressa.
2. **Depois deste passo, ainda dá para chegar lá?** (*compatibilidade*): um quadro de passos por chegadas, com sim ou não em cada célula. O usuário também pode responder uma pergunta por vez, em frase inteira.
3. **O desenho dos caminhos**, feito sozinho: passos à esquerda, chegadas à direita e linhas entre eles. Clicar num passo destaca o que ele deixa aberto.
4. **Avisos**: chegada a que nenhum passo leva; passo que não leva a nenhuma chegada; duas chegadas com as mesmas marcações **e** as mesmas notas ("Elas são mesmo diferentes?").

### 7.5 Como cada chegada se sai? (Desempenho)
1. **Uma nota por chegada e por futuro**, nesta escala de cinco respostas: **muito boa**, **boa**, **ruim**, **muito ruim** ou **em dúvida**. É a escala do artigo de 2010.
2. **Um futuro por vez**: a tela mostra um futuro, com a descrição dele no alto, e pede a nota de todas as chegadas. Isso evita misturar os futuros. O quadro completo fica embaixo.
3. **Por quê?**: campo opcional em cada nota, que entra no relatório.
4. **Contador** do que falta ("18 de 24 notas"). Rosenhead avisa que grupos se cansam de avaliações repetidas, então a etapa sugere que uma pessoa faça um rascunho antes e o grupo confira.
5. **Cor e palavra juntas** em cada nota, para quem não distingue cores.

### 7.6 Que passo deixa mais portas abertas? (Robustez e debilidade)

| Na tela | Nome do método | Como a ferramenta calcula |
|---|---|---|
| **Caminhos bons abertos** | Robustez (*robustness score*) | Em cada futuro: chegadas **boas ou muito boas** que o passo ainda permite, divididas por **todas** as chegadas boas ou muito boas daquele futuro. |
| **Caminhos ruins abertos** | Debilidade (*debility score*) | A mesma conta com as chegadas **ruins ou muito ruins**. Aqui, quanto menor, melhor. |

1. **Dois quadros de passos por futuros**, um para cada medida. Cada célula mostra a fração e o número ("4 de 6 · 0,67"). Clicar nela mostra **que chegadas foram contadas**.
2. **O que chama a atenção**, em frases prontas:
   - o passo com mais caminhos bons em cada futuro, com os empates;
   - **passo que perde em tudo** (*dominado*): outro passo é igual ou melhor nas duas medidas, em todos os futuros, e melhor em pelo menos uma;
   - **passo forte dos dois lados**: o que tem a maior robustez e também a maior debilidade num mesmo futuro, com a pergunta "O que vocês fariam para não cair nos caminhos ruins?". Foi essa a conversa do grupo no artigo de 2010, que escolheu o passo mais robusto e tratou o risco com ações futuras;
   - **futuro que mais separa os passos**: aquele em que a diferença entre a maior e a menor robustez é maior. É o futuro que merece mais atenção.
3. **O que o grupo acha disso?**: campo livre.
4. **Regras da conta**:
   - "Em dúvida" e notas ainda vazias **não contam** como boas nem como ruins. A ferramenta mostra quantas são, porque o resultado pode mudar quando forem respondidas.
   - Se um futuro não tem nenhuma chegada boa, a robustez aparece como "-", com a explicação: "Neste futuro, nenhuma chegada é boa. Vale procurar uma chegada nova." Se não tem nenhuma ruim, a debilidade aparece como "-".
   - **Não há média entre futuros nem nota final.** Fazer a média trataria todos os futuros como igualmente prováveis, sem dizer isso a ninguém.
   - "Boa" e "muito boa" valem o mesmo na conta. O artigo de 2010 admite pesos diferentes, mas eles ficam para a v2.
5. **Autoria na tela e no relatório**: a robustez é de Rosenhead e colegas; a debilidade é de Caplin e Kornbluth. A frase do "passo forte dos dois lados" é leitura própria da ferramenta, e isso fica escrito. O "futuro que mais separa" segue a orientação de Rosenhead de ver que futuros mais pesam na escolha, mas o jeito de medir é da ferramenta.

### 7.7 O que fazemos agora? (Compromisso e plano)
1. **O passo escolhido** e **por quê**. A ferramenta mostra ao lado as duas medidas dele em cada futuro. Ela não escolhe pelo usuário.
2. **O que fica em aberto**: lista das chegadas que continuam possíveis. O que se fecha com esta escolha também aparece.
3. **Cuidados com os caminhos ruins**: para cada chegada ruim que continua possível, o que fazer para não cair nela.
4. **Sinais para acompanhar**: que notícia ou número mostraria que um futuro está chegando, quem acompanha (por papel) e quando rever a decisão.
5. **Dá para influenciar o futuro?**: campo opcional. É uma pergunta que Rosenhead sugere ao grupo.

### 7.8 Relatório em PDF e em Word
- Dois botões: **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"** (ver `PADROES.md`), com o gerador de `_comum/gerador-word.js`.
- Capa, sumário, um capítulo por etapa (com "Proposto por"), pendências, glossário e referências em ABNT com link.
- **O desenho dos caminhos como figura** (imagem PNG no Word).
- **Tabelas de verdade**: passos, futuros, chegadas, compatibilidade, notas, robustez, debilidade e plano.
- **A regra da conta escrita por extenso**, para que qualquer pesquisador possa refazer.
- Usa os **nomes técnicos** do método, com o glossário no final. O que estiver vazio aparece como pendência.

### 7.9 Exemplo fictício
O exemplo só serve para mostrar a ferramenta preenchida. Ele entra com **Carregar exemplo** e sai com **Resetar**.

**Distribuidora Rota Clara: os 40 caminhões estão no fim da vida útil, e ninguém sabe que tipo de veículo vai valer a pena daqui a 8 anos.**

- **Passos:** P1 comprar já 20 elétricos · P2 trocar tudo por diesel novo · P3 testar 4 elétricos e alugar o resto · P4 comprar 20 a gás · P5 comprar diesel usado.
- **Futuros:** F1 o elétrico fica barato e a recarga se espalha · F2 o gás avança e o elétrico continua caro · F3 pouca coisa muda e o crédito fica difícil.
- **Chegadas, compatibilidade e notas:**

| Chegada | Passos que a deixam possível | F1 | F2 | F3 |
|---|---|---|---|---|
| C1 Frota toda elétrica | P1, P3 | muito boa | ruim | muito ruim |
| C2 Elétrico na cidade e diesel na estrada | P1, P2, P3, P5 | boa | ruim | boa |
| C3 Elétrico na cidade e gás na estrada | P1, P3, P4 | boa | muito boa | ruim |
| C4 Frota toda a gás | P3, P4 | ruim | muito boa | ruim |
| C5 Frota própria toda a diesel | P2, P5 | muito ruim | ruim | boa |
| C6 Frota própria pequena e entregas terceirizadas | P2, P3, P4 | boa | boa | boa |
| C7 Frota toda alugada | P3 | boa | boa | em dúvida |
| C8 Veículos elétricos leves na cidade e estrada terceirizada | P1, P3 | muito boa | em dúvida | ruim |

- **Resultado:**

| Passo | Robustez F1 | F2 | F3 | Debilidade F1 | F2 | F3 |
|---|---|---|---|---|---|---|
| P1 | 4 de 6 | 1 de 4 | 1 de 3 | 0 de 2 | 2 de 3 | 3 de 4 |
| P2 | 2 de 6 | 1 de 4 | 3 de 3 | 1 de 2 | 2 de 3 | 0 de 4 |
| P3 | 6 de 6 | 4 de 4 | 2 de 3 | 1 de 2 | 2 de 3 | 4 de 4 |
| P4 | 2 de 6 | 3 de 4 | 1 de 3 | 1 de 2 | 0 de 3 | 2 de 4 |
| P5 | 1 de 6 | 0 de 4 | 2 de 3 | 1 de 2 | 2 de 3 | 0 de 4 |

- **O que o exemplo mostra:** o teste com aluguel (P3) deixa mais portas abertas em F1 e F2, mas em F3 ainda pode acabar em qualquer uma das chegadas ruins. O diesel novo (P2) só ganha se pouca coisa mudar. O diesel usado (P5) perde em tudo para o diesel novo. F2 é o futuro que mais separa os passos.
- Só nomes e dados inventados.

## 8. Critérios de aceite

1. As 7 etapas abrem a qualquer momento, sem bloqueio, inclusive com o estudo vazio. Um estudo novo começa em branco.
2. É possível cadastrar, editar, reordenar e apagar passos, futuros e chegadas, dentro dos limites da seção 7.
3. Mudar o nome de um item não apaga marcações nem notas.
4. A compatibilidade pode ser marcada no quadro ou por perguntas, com o mesmo resultado.
5. O desenho dos caminhos se atualiza sozinho e destaca o passo clicado.
6. As notas são dadas um futuro por vez, e o contador mostra o que falta.
7. A robustez e a debilidade do exemplo batem com a tabela da seção 7.9, e as de outros casos pequenos batem com a conta feita à mão.
8. Futuro sem chegada boa (ou sem chegada ruim) mostra "-" com explicação, sem erro.
9. "Em dúvida" e nota vazia não entram na conta, e a tela diz quantas são.
10. Clicar numa célula do resultado mostra as chegadas contadas.
11. O passo que perde em tudo é apontado corretamente, inclusive quando há empates. Dois passos iguais em tudo não são apontados.
12. Não aparece média entre futuros nem nota final em lugar nenhum.
13. A etapa 7 lista o que fica aberto e o que se fecha com o passo escolhido.
14. Apagar algo usado em outra etapa gera aviso e confirmação.
15. Um estudo no tamanho máximo (8 passos, 6 futuros e 20 chegadas) responde sem travar.
16. O PDF e o Word saem com o estudo completo ou incompleto e listam as pendências. O Word abre no Word, no LibreOffice e no Google Docs, com tabelas de verdade e o desenho legível.
17. A guarda é automática no navegador, e dá para salvar e abrir o estudo em arquivo (`.robustez.json`).
18. É um único arquivo HTML, que funciona sem internet e em navegadores a partir de 2017.
19. Nenhum dado sai do navegador: sem rastreadores, sem bibliotecas externas que enviem dados.
20. Toda a interface está em português.
21. **Para leigos:** cada etapa tem nome comum e pergunta-guia; cada passo tem selo com o termo técnico, "Como fazer, na prática" e "Saiba mais" recolhido; os avisos dizem o que fazer.
22. **Autoria:** a faixa e o bloco "Autores e textos originais" aparecem no Início, fechados; o relatório traz "Proposto por" e as referências completas.
23. **Tela inicial enxuta** e **explicação em cada etapa**, conforme o `PADROES.md` (conferido por teste).
24. **Sem travessões:** o arquivo não contém os caracteres de travessão nem de meia-risca (conferido por teste).

## 9. Desenvolvimento por etapas

| Etapa | Conteúdo |
|---|---|
| **A** | Estrutura (abas livres, guarda automática, arquivo), Início, etapas 1, 2 e 3. |
| **B** | Etapas 4 e 5: chegadas, compatibilidade, desenho dos caminhos e notas. |
| **C** | Etapas 6 e 7: contas, compromisso, relatório completo em PDF e Word, exemplo e revisão final. O `/registro` para o INPI fica para o final do projeto. |

É uma ferramenta mais simples que o Guia SODA: não há mapa para arrumar, e as contas são diretas.

## 10. Fora desta versão (anotado para a v2)

- **Diagrama de decisões em sequência** (*sequential decision chart*), usado no artigo de 2010, em que as chegadas são montadas a partir de várias decisões seguidas. Na v1, o usuário escreve as chegadas direto e marca que passos levam a elas.
- Pesos diferentes para "boa" e "muito boa".
- Mostrar o quanto o resultado mudaria se cada "em dúvida" virasse boa ou ruim.
- Trazer do Guia SCA as combinações prontas, como chegadas.
- Critérios que juntam robustez e debilidade num número só (a tese de Rizakou discute vários e mostra os problemas deles).

## 11. Privacidade (LGPD)

- Nada é coletado, enviado ou armazenado fora do navegador do usuário.
- A guarda automática fica só no navegador da pessoa e pode ser apagada com um botão.
- Participantes e responsáveis são registrados por papel ("Gerente de frota"), não por nome.
- O exemplo e os testes usam apenas dados fictícios.

## 12. Decisões do professor

- **21/12/2026:** pedido do professor: começar a spec da Análise de Robustez, sétimo guia da suíte. Pasta `07-guia-robustness/`. Padrões do `PADROES.md` aplicados desde o início.
- **21/12/2026:** exemplo fictício escolhido pelo professor: **renovação da frota** (Distribuidora Rota Clara) ✔ (em vez da água para uma cooperativa ou do lixo de uma cidade).
- **21/12/2026:** spec aprovada pelo professor: "Gostei. Pode criar." ✔
