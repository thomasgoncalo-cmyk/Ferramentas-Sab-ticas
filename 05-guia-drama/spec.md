# Spec: 05 · Guia Drama Theory (Teoria do Drama e Análise de Confrontos)

**Status:** implementada na versão 1.0 (11/12/2026) · spec de 11/12/2026
**Pasta:** `/05-guia-drama/`

---

## 1. O que é

É uma ferramenta no navegador que conduz uma pessoa ou um grupo pela **Teoria do Drama** (*Drama Theory*) e pela sua forma prática, a **Análise de Confrontos** (*Confrontation Analysis*), criadas por Nigel Howard e desenvolvidas com Peter Bennett, Jim Bryant e Morris Bradley a partir dos anos 1990.

A ideia central é tratar um conflito ou uma negociação como uma **peça de teatro**. Há **personagens** (os atores envolvidos), cada um com **opções** (o que pode fazer), uma **posição** (o futuro que propõe aos outros) e uma **ameaça** (o que fará se ninguém ceder, o chamado *futuro ameaçado*). Quando as posições não batem, cada personagem enfrenta **dilemas**: por exemplo, a ameaça não assusta o outro lado, ou ninguém acredita na promessa feita. São esses dilemas que produzem emoção, pressão e mudança. Para sair deles, os personagens mudam a cena: trazem uma opção nova, mudam a posição, chamam outro personagem ou passam a ver as coisas de outro jeito.

Diferente da teoria dos jogos tradicional, a Teoria do Drama **não procura "a jogada ótima"**. Ela procura os **dilemas** de cada personagem e mostra **como o confronto tende a mudar**. O resultado é um retrato claro do confronto (quem quer o quê, quem ameaça o quê, quem acredita em quem), a lista de dilemas de cada lado e um plano para lidar com eles.

**A ferramenta serve para qualquer confronto ou negociação**: entre empresas, órgãos públicos, comunidades, sindicatos, sócios, setores de uma organização, países. O usuário escreve os próprios personagens, opções e posições; nada é pré-definido. O caso da greve (seção 7.9) é só um exemplo, que aparece quando o usuário clica em **Carregar exemplo**, para mostrar como cada etapa fica preenchida.

## 2. Para quem

- **Facilitadores, gestores, negociadores e analistas** que lidam com conflitos entre grupos (gestão pública, recursos hídricos, cooperativas, relações de trabalho, sustentabilidade, cadeias de suprimento).
- **Estudantes de graduação e pós** que estão aprendendo métodos de estruturação de problemas (PO soft).
- **Pesquisadores** que precisam documentar a aplicação do método num artigo, dissertação ou tese.
- Pensada para o **usuário mais leigo**: quem nunca leu Howard ou Bryant deve conseguir usar a ferramenta sem ler os livros antes.

## 3. Por que

A Análise de Confrontos costuma ser feita em quadro branco ou em planilhas, e quase não há ferramenta gratuita em português. O quadro de opções é fácil de desenhar, mas difícil de **ler**: achar os dilemas exige comparar posições, ameaças, preferências e dúvidas de todos os personagens, par a par. A ferramenta:

- guia o grupo na montagem do **quadro de opções** (*options board* ou *card table*);
- registra **posições, futuro ameaçado, preferências e dúvidas** sem exigir conhecimento técnico;
- **aponta os seis dilemas** de cada personagem, com uma explicação em português comum, para o grupo confirmar ou descartar;
- sugere **saídas típicas** para cada dilema, com base na obra original;
- permite **comparar cenas** (o quadro antes e depois das mudanças), que é o coração do método;
- produz um **relatório organizado e bem documentado**, em PDF e em Word, com os autores do método citados.

## 4. Princípio central: navegação livre

O drama é **cíclico**: ao achar um dilema, o grupo percebe uma opção esquecida; ao pensar numa saída, muda uma posição. Por isso, como no Guia SCA e no Guia VFT:

- As 7 etapas ficam em **abas sempre visíveis**, e dá para entrar em qualquer uma a qualquer momento.
- **Não há etapa bloqueada.** O relatório sai mesmo com etapas vazias.
- Cada aba mostra um **status** (vazio / em andamento / preenchido), só como informação.
- Os botões "← anterior / Próximo →" existem como sugestão, mas não obrigam nada.
- O Início traz um aviso curto: *"Volte a qualquer etapa quando o confronto mudar. Isso faz parte do método."*
- Quando algo muda numa etapa e afeta outra (por exemplo, apagar um personagem que tem opções e preferências), a ferramenta **avisa** e só apaga com confirmação.

## 5. Amigável para leigos

As lições do Guia SSM, do Guia CSH, do Guia SCA e do Guia VFT valem desde o começo:

1. **Cada etapa tem um nome comum e uma pergunta-guia.** O nome técnico aparece menor, ao lado:

   | Na tela | Nome do método | Pergunta-guia |
   |---|---|---|
   | 1 · Qual é o confronto? | Cenário (*scene-setting*) e momento da verdade | "Sobre o que é a disputa, e até quando algo precisa ser decidido?" |
   | 2 · Quem está em cena? | Personagens (*characters*) | "Quem pode mudar o rumo desta história?" |
   | 3 · O que cada um pode fazer? | Opções e quadro de opções (*options board*) | "Que decisões de sim ou não cada personagem tem nas mãos?" |
   | 4 · O que cada um propõe e ameaça? | Posições e futuro ameaçado (*positions* e *threatened future*) | "O que cada um quer que aconteça, e o que acontece se ninguém ceder?" |
   | 5 · Quem prefere o quê e quem acredita em quem? | Preferências e credibilidade (*preferences* e *doubts*) | "Cada um prefere qual futuro? E quem duvida de quem?" |
   | 6 · Quais são os dilemas? | Dilemas do confronto (*dilemmas*) | "Onde cada personagem está preso?" |
   | 7 · Como sair dos dilemas? | Clímax, resolução e nova cena (*climax* e *resolution*) | "O que cada um pode mudar para sair do dilema, e o que vamos fazer?" |

2. **Passos numerados dentro de cada etapa**, cada um num bloco próprio, com espaço entre os campos.
3. **Perguntas em português comum.** O termo técnico vai num selo pequeno (ex.: a pergunta "O que acontece se ninguém ceder?" leva o selo *futuro ameaçado*).
4. **"Como fazer, na prática"** em cada passo: um exemplo curto tirado do caso fictício (seção 7.9).
5. **"Saiba mais" recolhido** com a explicação técnica e o erro comum de cada passo.
6. **Não poluir a tela:** cada recurso aparece só quando faz sentido (ex.: a lista de dilemas só aparece quando há pelo menos dois personagens com posição; a comparação de cenas só aparece quando há mais de uma cena).
7. **Mensagens de aviso explicam o que fazer**, e não só o que está errado (ex.: "O Sindicato ainda não tem posição sobre a opção 'contratar trabalhadores temporários'. Marque sim, não ou 'tanto faz' para cada opção.").
8. **Glossário** acessível em todas as etapas e também no relatório.
9. **Termos explicados na primeira vez que aparecem**: Teoria do Drama, Análise de Confrontos, quadro de opções, futuro ameaçado, dilema.
10. **Tela inicial enxuta** (padrão de todas as ferramentas): só boas-vindas curtas, título do estudo e botão **"Começar pela etapa 1 →"**. Sem frase de efeito no cabeçalho. O exemplo fica no botão **Carregar exemplo** do alto da página.
11. **"O que é esta etapa?" e "Explicação mais detalhada"** (padrão de todas as ferramentas): cada etapa abre com uma caixa curta "O que é esta etapa?" (uma ou duas frases). Logo abaixo, o link **"Explicação mais detalhada"**, fechado por padrão, com quatro pontos: **Para que serve**, **Como fazer**, **um ponto próprio da etapa** e **Cuidado** (o erro mais comum), com base em Howard (1999), Bennett, Bryant e Howard (2001) e Bryant (2003). Conteúdo previsto:

    | Etapa | Ponto próprio | Cuidado (erro mais comum) |
    |---|---|---|
    | 1 · Confronto | O **momento da verdade**: o ponto em que cada personagem terá de agir de verdade (um prazo, uma reunião, uma votação). Um confronto é um **episódio** com fases: preparação da cena, aquecimento (*build-up*), clímax e decisão. | Descrever a história inteira em vez de um episódio: o quadro fica enorme e nenhum dilema aparece com clareza. |
    | 2 · Personagens | Um personagem é quem **toma decisões** que mudam o resultado. Um grupo pode ser um personagem só, se age como um bloco. Personagens que só sofrem as consequências ficam anotados à parte, como **afetados**. | Colocar personagens demais (o quadro fica ilegível) ou esquecer um personagem que pode virar o jogo. |
    | 3 · Opções | Cada opção é uma decisão de **sim ou não** ("entrar em greve?"). Juntas, as opções de todos formam o **quadro de opções**; cada combinação de sim e não é um **futuro** possível. | Escrever opções vagas ("negociar melhor") em vez de ações concretas que dá para fazer ou não fazer. |
    | 4 · Posições e ameaça | A **posição** de um personagem é o futuro que ele propõe a todos (inclusive o que espera dos outros). O **futuro ameaçado** é o que cada um diz que fará se as posições não forem aceitas (as *intenções declaradas*). Se as intenções de todos levam a algo que todos propõem, há **acordo**. | Confundir posição com desejo secreto: a posição é o que o personagem **diz publicamente** que quer, não o que ele aceitaria no fundo. |
    | 5 · Preferências e dúvidas | Cada personagem compara os futuros em jogo (a própria posição, a posição dos outros e o futuro ameaçado). As **dúvidas** marcam quando alguém não acredita que o outro **queira** ou **consiga** fazer o que diz. | Dar ao outro as preferências que nós teríamos no lugar dele. É preciso pensar com a cabeça de cada personagem. |
    | 6 · Dilemas | Os **seis dilemas** de Howard e Bryant: cooperação, confiança, persuasão (ou dissuasão), rejeição (ou indução), ameaça e posicionamento. O **teorema fundamental**: se nenhum personagem tem dilema, existe um acordo em que todos confiam. | Tratar o dilema como erro a corrigir na planilha. O dilema é real: é ele que gera tensão e emoção, e é dele que nasce a mudança. |
    | 7 · Saídas | Para sair de um dilema, o personagem **redefine o jogo**: muda a posição, cria uma opção nova, traz um personagem, dá garantias, ou muda as próprias preferências (pela emoção, como a raiva que torna uma ameaça crível, e pela *racionalização*, a nova história que conta a si e aos outros). Cada mudança gera uma **nova cena**. | Achar que existe uma saída "certa" ou um vencedor. O método mostra caminhos prováveis e as pressões de cada lado, não uma solução ótima. |

12. **Nenhum travessão nos textos** (padrão de todas as ferramentas): usar vírgula, ponto, parênteses ou dois-pontos (nos títulos, como "Etapa 6: Quais são os dilemas?"). Em células vazias de tabelas, usar "-".

## 6. Autoria e texto-base do método

O usuário deve saber, desde a primeira tela, **quem propôs o método e onde está o texto original**:

- **Faixa de autoria** (dentro do bloco fechado "O que é a Teoria do Drama?" do Início): *"Método proposto por Nigel Howard, a partir da teoria dos metajogos (1971), e desenvolvido com Peter Bennett, Jim Bryant e Morris Bradley (1993). A forma prática usada aqui, a Análise de Confrontos, segue Howard (1999) e Bennett, Bryant e Howard (2001)."*
- **Bloco "Autores e textos originais do método"** no Início, fechado até o usuário clicar, com uma frase sobre o que cada obra trouxe:
  - **Texto-base (capítulo de referência):** BENNETT, P.; BRYANT, J.; HOWARD, N. Drama theory and confrontation analysis. In: ROSENHEAD, J.; MINGERS, J. (ed.). *Rational analysis for a problematic world revisited*: problem structuring methods for complexity, uncertainty and conflict. 2. ed. Chichester: Wiley, 2001. Apresenta o método inteiro de forma didática, com exemplos, no mesmo livro que trata do SSM, do SCA e de outros métodos de PO soft.
  - **Manual prático:** HOWARD, N. *Confrontation analysis*: how to win operations other than war. Washington, DC: CCRP Publications, 1999. O passo a passo do quadro de opções, posições, futuro ameaçado e dilemas (disponível de graça no site do CCRP).
  - **Origem:** HOWARD, N. *Paradoxes of rationality*: theory of metagames and political behavior. Cambridge, MA: MIT Press, 1971. A teoria dos metajogos, de onde a Teoria do Drama nasceu.
  - **Manifesto:** HOWARD, N.; BENNETT, P.; BRYANT, J.; BRADLEY, M. Manifesto for a theory of drama and irrational choice. *Systems Practice*, v. 6, n. 4, p. 429-434, 1993. DOI: 10.1007/BF01061961. O texto que lançou a Teoria do Drama como abordagem própria.
  - **Base teórica:** HOWARD, N. Drama theory and its relation to game theory. Part 1: dramatic resolution vs. rational solution. *Group Decision and Negotiation*, v. 3, p. 187-206, 1994. DOI: 10.1007/BF01384354. E a Parte 2 no mesmo volume (p. 207-235). Mostra como o drama se separa da teoria dos jogos.
  - **Os seis dilemas:** BRYANT, J. *The six dilemmas of collaboration*: inter-organisational relationships as drama. Chichester: Wiley, 2003. Explica cada dilema e como os personagens saem dele.
  - **Obra recente:** BRYANT, J. *Acting strategically using drama theory*. Boca Raton: CRC Press, 2016. Versão atualizada e prática do método, para gestores.
- **Links clicáveis:** os artigos abrem pelo DOI; o manual de Howard (1999) abre no site do CCRP; as obras sem versão digital oficial abrem uma busca no Google Acadêmico. Os links só abrem ao clicar, sem nenhuma conexão automática.
- **No relatório:** a linha "Proposto por" em cada capítulo, e referências em ABNT com link.
- As referências serão **conferidas** (ano, páginas, DOI, edição) durante a implementação. Já conferidos em 11/12/2026: Manifesto (Systems Practice, v. 6, n. 4, p. 429-434, 1993) e Howard 1994 Parte 1 (GDN, v. 3, p. 187-206).

## 7. O que a ferramenta faz

### 7.0 Início
- **Aberto:** só o cartão de boas-vindas: "Bem-vindo ao Guia Drama Theory", uma frase ("Um passo a passo para analisar confrontos e negociações com a Teoria do Drama, de Nigel Howard e Jim Bryant."), o campo **Título do estudo** e o botão **"Começar pela etapa 1 →"**.
- **Fechados, abrem com um clique:** "O que é a Teoria do Drama?" (explicação curta, figura do ciclo "cena, dilemas, emoção, nova cena" e faixa de autoria), "Como usar", "Autores e textos originais do método" e "Glossário".
- Botões: **Carregar exemplo**, **Resetar**, **Salvar arquivo**, **Abrir arquivo**, **Apagar dados deste navegador**.
- Título do estudo e nome do autor (o nome é opcional e fica fora da guarda automática, como nas outras ferramentas).

### 7.1 Qual é o confronto? (Cenário e momento da verdade)
1. **Sobre o que é a disputa?** (*episódio*): uma ou duas frases.
2. **Qual é o momento da verdade?**: quando cada um terá de agir (data, reunião, votação). Campo livre com exemplo.
3. **De que ponto de vista estamos olhando?** (opcional): escolher um personagem como "nós" (quem encomendou a análise) ou "visão de fora" (análise neutra). Isso muda só os textos do plano de ação na etapa 7.
4. **Em que fase está o confronto?**: preparação da cena, aquecimento, clímax ou decisão, com uma frase explicando cada uma. Só informativo.

### 7.2 Quem está em cena? (Personagens)
1. **Personagens**: lista de 2 a 6, por papel e não por nome de pessoa (LGPD), cada um com uma frase "o que quer, em poucas palavras".
2. **Afetados que não decidem** (opcional): lista à parte, que aparece no relatório.
3. Aviso quando há só um personagem, ou mais de 6 (sugere juntar quem age como bloco).

### 7.3 O que cada um pode fazer? (Opções e quadro de opções)
1. **Opções por personagem**: cada uma escrita como pergunta de sim ou não ("Contratar trabalhadores temporários?"). De 1 a 4 por personagem; até 15 no total.
2. **Quadro de opções** montado sozinho: personagens e opções nas linhas, ainda sem colunas.
3. Aviso quando a opção parece vaga (sem verbo de ação) ou quando um personagem não tem opção nenhuma.

### 7.4 O que cada um propõe e ameaça? (Posições e futuro ameaçado)
1. **Posição de cada personagem**: uma coluna no quadro. Para cada opção (dele e dos outros), marcar **Sim**, **Não** ou **Tanto faz** (o "?" do método). Ex.: a posição do Sindicato diz "Diretoria: dar 8% agora, sim; Sindicato: entrar em greve, não".
2. **Futuro ameaçado**: uma coluna a mais. Para cada opção, o que o dono dela diz que fará se ninguém ceder. A ferramenta preenche um rascunho a partir das próprias posições e o usuário ajusta.
3. **Acordo?**: a ferramenta mostra quando o futuro ameaçado coincide com todas as posições ("já existe acordo") ou não ("há confronto").
4. **Quadro de opções completo**, como na obra de Howard: linhas = opções agrupadas por personagem; colunas = uma posição por personagem e o futuro ameaçado; células com ✔ (sim), ✘ (não) ou ? (tanto faz).

### 7.5 Quem prefere o quê e quem acredita em quem? (Preferências e dúvidas)
1. **Preferências**: para cada personagem, uma pergunta simples por vez: "Entre a sua posição, a posição de [outro] e o futuro ameaçado, qual [personagem] prefere?" O usuário coloca os futuros em ordem (1º, 2º, 3º...) com botões "subir" e "descer", sem arrastar. Empate é permitido.
2. **Dúvidas** (*credibilidade*): para cada personagem e cada opção dos outros que aparece numa posição ou no futuro ameaçado, a pergunta "[A] acredita que [B] fará isso?" com três respostas: **acredita**, **duvida que queira**, **duvida que consiga**. No quadro, a dúvida aparece como um pequeno quadrado ao lado da marca, como em Howard (1999).
3. Contagem: *"X preferências e Y dúvidas registradas; faltam Z"*.

### 7.6 Quais são os dilemas? (Dilemas)
1. **Lista de dilemas sugeridos**, calculada a partir das etapas 4 e 5. Para cada par de personagens (A diante de B):

   | Dilema de A | Quando a ferramenta sugere | Em palavras simples |
   |---|---|---|
   | **Cooperação** | B duvida que A cumpriria a parte de A na posição de B. | "A promete, mas B não acredita na promessa." |
   | **Confiança** | A duvida que B cumpriria a parte de B na posição de A. | "B promete, mas A não acredita." |
   | **Persuasão** (dissuasão) | B prefere o futuro ameaçado à posição de A. | "A ameaça de A não assusta B." |
   | **Rejeição** (indução) | A prefere a posição de B ao futuro ameaçado. | "A diz que rejeita a proposta de B, mas no fundo ela é melhor para A do que a briga." |
   | **Ameaça** | B duvida que A cumpriria a parte de A no futuro ameaçado. | "B acha que A está blefando." |
   | **Posicionamento** | A prefere a posição de B à própria. | "A defende uma posição que nem ele prefere." |

2. **Confirmar ou descartar**: cada dilema sugerido tem os botões "Sim, este dilema existe" e "Não se aplica", e um campo de comentário. A ferramenta só sugere; quem decide é o grupo.
3. **Dilema anotado à mão**: o usuário pode acrescentar um dilema que a ferramenta não viu.
4. **Mapa dos dilemas**: tabela personagem × tipo de dilema, com a contagem, para ver onde está a maior pressão.
5. Mensagem do **teorema fundamental** quando nenhum dilema é confirmado: "Nenhum personagem tem dilema: existe um acordo em que todos confiam."

### 7.7 Como sair dos dilemas? (Clímax, resolução e nova cena)
1. **Saídas típicas** para cada dilema confirmado, como sugestão (com base em Bryant, 2003, e Bennett, Bryant e Howard, 2001). Ex.: para o dilema de persuasão, "tornar a ameaça mais forte com uma opção nova", "aproximar a própria posição da do outro" ou "mostrar ao outro que o futuro ameaçado é pior do que ele pensa"; para o de confiança, "pedir garantias" ou "dividir o acordo em etapas". O usuário escolhe uma ou escreve a sua.
2. **Emoção e racionalização** (opcional): campo para anotar a emoção que o dilema tende a provocar (raiva, medo, entusiasmo, desconfiança) e a "nova história" que o personagem pode contar para justificar a mudança.
3. **Nova cena**: botão "Criar nova cena a partir desta", que copia o quadro inteiro para uma cena nova, onde o usuário aplica as mudanças (opção nova, posição nova, personagem novo). Até 3 cenas por estudo (ponto a confirmar, seção 12).
4. **Comparar cenas**: os quadros de cada cena, um embaixo do outro, com as mudanças destacadas, e a contagem de dilemas em cada cena.
5. **Plano de ação**: do ponto de vista escolhido na etapa 1, o que fazer, que mensagem passar a cada personagem e o que observar (sinais de que o confronto está mudando).
6. **O que o grupo aprendeu**: campo livre com a conclusão.

### 7.8 Relatório em PDF e em Word
- Dois botões: **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"**, como nas outras ferramentas (ver `PADROES.md`, item 4). O Word usa o gerador de `_comum/gerador-word.js`: títulos com Título 1 e Título 2, **o quadro de opções como tabela de verdade** (com ✔, ✘ e ?), a tabela de dilemas, a figura do ciclo e legendas com o estilo Legenda.
- Capa, sumário, um capítulo por etapa (com "Proposto por"), um capítulo por cena quando houver mais de uma, figuras e tabelas numeradas, pendências, glossário e referências em ABNT com link.
- Usa os **nomes técnicos** do método (personagem, quadro de opções, posição, futuro ameaçado, dilema de persuasão...), com o glossário no final.
- Mostra **o estado atual** do estudo. O que estiver vazio aparece como pendência, sem impedir a geração.

### 7.9 Exemplo fictício
O exemplo só serve para mostrar a ferramenta preenchida. Ele entra quando o usuário clica em **Carregar exemplo** e sai com **Resetar**; um estudo novo começa sempre vazio.

**Calçados Passo Firme, fábrica fictícia na cidade fictícia de Nova Aurora do Norte: a ameaça de greve às vésperas do maior pedido do ano.**
- **Personagens:** Sindicato dos Trabalhadores, Diretoria da fábrica e Rede Bom Passo (grande cliente varejista, também fictícia). Afetados que não decidem: as famílias dos trabalhadores e os fornecedores locais de couro.
- **Momento da verdade:** a assembleia do sindicato, marcada para dez dias antes do prazo de entrega do pedido de Natal.
- **Opções (exemplos):** Sindicato: "entrar em greve?", "aceitar a proposta da Diretoria?"; Diretoria: "dar 8% de reajuste agora?", "contratar trabalhadores temporários?"; Rede Bom Passo: "cancelar o pedido de Natal?", "antecipar parte do pagamento?".
- **Cena 1:** o Sindicato quer 8% e ameaça greve; a Diretoria oferece 4% e ameaça contratar temporários; a Rede Bom Passo ameaça cancelar o pedido se houver atraso. Dilemas esperados: persuasão da Diretoria (o Sindicato prefere a greve aos 4%), ameaça da Diretoria (o Sindicato duvida que ela consiga treinar temporários a tempo), rejeição da Diretoria (perder o pedido de Natal é pior do que pagar os 8%) e confiança do Sindicato (não acredita numa segunda parcela "para depois").
- **Cena 2:** a Rede Bom Passo antecipa parte do pagamento, a Diretoria oferece 6% agora e 2% em março, com cláusula escrita no acordo coletivo, e o Sindicato suspende a greve. Os dilemas diminuem.
- Só nomes e dados inventados.

## 8. Critérios de aceite

1. As 7 etapas abrem a qualquer momento, sem bloqueio, inclusive com o estudo vazio.
2. É possível cadastrar, editar e apagar personagens (2 a 6) e opções (1 a 4 por personagem, até 15 no total), e cada opção pertence a um personagem.
3. O quadro de opções mostra uma coluna de posição por personagem e a coluna do futuro ameaçado, com Sim, Não e Tanto faz em cada célula.
4. A ferramenta indica se o futuro ameaçado coincide com todas as posições (acordo) ou não (confronto).
5. Cada personagem pode ordenar os futuros (própria posição, posições dos outros, futuro ameaçado), com empate, sem arrastar.
6. As dúvidas guardam quem duvida, de quem, de qual opção e o tipo (não quer / não consegue), e aparecem no quadro.
7. Os seis dilemas são sugeridos pelas regras da seção 7.6 e cada um pode ser confirmado, descartado ou comentado; o usuário pode acrescentar dilemas à mão.
8. Quando nenhum dilema é confirmado, aparece a mensagem do teorema fundamental.
9. Cada dilema confirmado tem saídas típicas sugeridas e campo para a saída escolhida.
10. Dá para criar até 3 cenas a partir da anterior e comparar os quadros (um embaixo do outro), com as mudanças destacadas.
11. Apagar algo usado em outra etapa gera aviso e confirmação.
12. O PDF e o Word saem com o estudo completo ou incompleto e listam as pendências. O Word abre no Word, no LibreOffice e no Google Docs, com o quadro de opções e a tabela de dilemas como tabelas de verdade.
13. A guarda é automática no navegador, e dá para salvar e abrir o estudo em arquivo (`.drama.json`).
14. É um único arquivo HTML, que funciona sem internet e em navegadores a partir de 2017.
15. Nenhum dado sai do navegador: sem rastreadores, sem bibliotecas externas que enviem dados.
16. O exemplo preenche as 7 etapas, com 2 cenas.
17. Toda a interface está em português.
18. **Para leigos:** cada etapa tem nome comum e pergunta-guia; cada passo tem pergunta em português comum, selo com o termo técnico, "Como fazer, na prática" e "Saiba mais" recolhido; os termos são explicados na primeira aparição; os avisos dizem o que fazer.
19. **Autoria:** a faixa e o bloco "Autores e textos originais" aparecem no Início (fechados, abrem com um clique), com Bennett, Bryant e Howard (2001) e Howard (1999) indicados como texto-base; o relatório traz "Proposto por" e as referências completas.
20. **Tela inicial enxuta:** o Início mostra aberto só boas-vindas, título do estudo e "Começar"; os demais blocos ficam fechados (conferido por teste).
21. **Explicação por etapa:** cada uma das 7 etapas tem "O que é esta etapa?" e o link "Explicação mais detalhada", fechado, com Para que serve, Como fazer, ponto próprio e Cuidado (conferido por teste).
22. **Sem travessões:** o arquivo não contém os caracteres de travessão nem de meia-risca (conferido por teste).

## 9. Desenvolvimento por etapas

| Etapa | Conteúdo |
|---|---|
| **A** | Estrutura (abas livres, guarda automática, arquivo), Início (com autoria e texto-base), etapas 1, 2 e 3, glossário e relatório dessas partes. Ao final da Etapa A, já dá para montar o elenco e as opções. |
| **B** | Etapas 4 e 5: posições, futuro ameaçado, quadro de opções completo, preferências e dúvidas. |
| **C** | Etapas 6 e 7 (dilemas, saídas, cenas, comparação e plano de ação), relatório completo em PDF e Word, exemplo completo e revisão final. O `/registro` para o INPI fica para o final do projeto. |

## 10. Fora desta versão (anotado para a v2)

- A versão 2.5 da Análise de Confrontos (com o "dilema de suficiência" e outras mudanças de nome, do site ConfrontationAnalysis.info). A v1 segue os seis dilemas clássicos de Bryant (2003), que estão nos livros acadêmicos.
- Cálculo de todos os futuros possíveis do quadro (a ferramenta trabalha só com posições e futuro ameaçado, como Howard recomenda para o uso prático).
- Mais de 3 cenas, ou uma linha do tempo de episódios.
- Entrevistas separadas por personagem (cada lado preenche o próprio quadro e depois se compara).
- Uso simultâneo por várias pessoas.

## 11. Privacidade (LGPD)

- Nada é coletado, enviado ou armazenado fora do navegador do usuário.
- A guarda automática fica só no navegador da pessoa e pode ser apagada com um botão.
- Personagens e afetados são registrados por papel ("Sindicato dos Trabalhadores"), não por nome de pessoa. O README traz essa orientação, que é ainda mais importante aqui porque o método registra ameaças e desconfianças.
- O exemplo e os testes usam apenas dados fictícios.

## 12. Decisões do professor

- **11/12/2026:** pedido do professor: fazer em seguida a Drama Theory (escolhida entre SODA, Robustness Analysis, VSM e SAST), começando pela spec. Pasta `05-guia-drama/` (próximo número livre). Padrões do `PADROES.md` aplicados desde o início.
- **11/12/2026, 15h45:** exemplo fictício escolhido pelo professor: **ameaça de greve na fábrica Calçados Passo Firme** ✔ (em vez da disputa pela água ou do parque eólico).
- **11/12/2026, 15h49:** nome na tela confirmado: **"Guia Drama Theory"** ✔, com o subtítulo "Teoria do Drama e Análise de Confrontos". O professor lembrou que o app deve servir para qualquer caso; a greve é só o exemplo carregável (seção 1 e 7.9).
- **11/12/2026, 15h54:** spec aprovada pelo professor ("Gostei. Pode criar o app?"), com até 3 cenas ✔. Versão 1.0 construída.
- **21/12/2026:** o professor manteve as quatro escolhas de implementação da versão 1.0 ✔: persuasão, rejeição e posicionamento só quando as posições se chocam; rejeição também no empate; dúvidas perguntadas só onde importam; quadros das cenas um embaixo do outro na comparação.
