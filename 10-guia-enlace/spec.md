# Spec: 10 · Guia Enlace Causal (diagramas de enlace causal)

**Status:** aprovada pelo professor em 22/12/2026. Versão 1.0 construída no mesmo dia.
**Pasta:** `/10-guia-enlace/`

---

## 1. O que é

É uma ferramenta no navegador que conduz uma pessoa ou um grupo na construção de um **diagrama de enlace causal** (*causal loop diagram*), o desenho usado na dinâmica de sistemas para mostrar **por que um problema continua, piora ou volta**. O guia segue as orientações de John Sterman para desenhar e o caminho de Jac Vennix para construir o diagrama com um grupo.

A ideia central é que muitos problemas não têm uma causa no começo e um efeito no fim. O efeito **volta** e mexe na causa. Esse caminho fechado é um **ciclo** (*enlace*), e há dois tipos:

| Ciclo | O que faz | Exemplo comum |
|---|---|---|
| **De reforço (R)** | A mudança volta **aumentada**. Pode ser para o bem ou para o mal. | Quanto mais gente usa um aplicativo, mais gente quer usar. |
| **De equilíbrio (B)** | A mudança volta **diminuída**. O ciclo segura a situação perto de um ponto. | Quanto mais fome, mais se come; quanto mais se come, menos fome. |

(A letra B vem de *balancing* e é a mais usada nos textos, inclusive em português.)

Muitas vezes há ainda um **atraso** (*delay*): o efeito demora. É por isso que uma solução parece boa hoje e cobra a conta daqui a seis meses.

O resultado é um **desenho com os ciclos encontrados e com nome**, uma **explicação escrita de por que o problema persiste** e uma lista de **pontos onde vale a pena mexer**, com os efeitos colaterais de cada ação.

**A ferramenta não faz simulação nem previsão.** O diagrama é uma hipótese do grupo, e não uma prova. Isso fica dito na tela e no relatório.

**A ferramenta serve para qualquer problema que mude com o tempo**: de empresa, órgão público, cooperativa, escola, comunidade ou pesquisa. O estudo começa sempre **em branco**. O caso da seção 7.9 é só um exemplo, que aparece quando o usuário clica em **Carregar exemplo**.

## 2. Para quem

- **Gestores e analistas** que já tentaram resolver um problema e viram que ele voltou.
- **Facilitadores** que querem que um grupo enxergue o conjunto, e não só o pedaço de cada um.
- **Estudantes de graduação e pós** que estão aprendendo PO soft, pensamento sistêmico ou dinâmica de sistemas.
- **Pesquisadores** que precisam documentar o diagrama num artigo, dissertação ou tese.
- Serve para um grupo reunido ou para **uma pessoa sozinha**. O relatório diz qual foi o caso.
- Pensada para o **usuário mais leigo**: quem nunca leu Sterman ou Vennix deve conseguir usar a ferramenta sem ler os livros antes.

## 3. Por que

Diagramas de enlace causal costumam ser feitos em papel ou em programas de desenho, que não sabem o que as setas significam. Achar à mão todos os ciclos e dizer se cada um é de reforço ou de equilíbrio é uma fonte comum de erro. A ferramenta:

- ajuda a dar **bons nomes** aos fatores, que é onde a maioria dos diagramas começa a dar errado;
- mostra cada seta como uma **frase para conferir** ("Quanto mais horas extras, mais cansaço da equipe");
- **desenha o diagrama sozinha** e deixa o usuário arrumar;
- **encontra os ciclos**, diz o tipo de cada um e conta a história dele em português comum;
- aponta **padrões conhecidos** (*arquétipos*), como o conserto que falha, sempre como pergunta ao grupo;
- liga cada ação a uma seta ou a um fator do desenho e pede o **efeito colateral**;
- produz um **relatório organizado e bem documentado**, em PDF e em Word.

**Diferença para o Guia SODA:** os dois usam setas, e o desenho é parecido. A SODA mapeia **as ideias das pessoas**, com as palavras delas, e a seta quer dizer "pode levar a", dos meios para os objetivos. Aqui, cada caixa é um **fator que aumenta ou diminui**, a seta diz **em que sentido** um muda o outro, e o que interessa são os **ciclos ao longo do tempo**. Um mapa da SODA pode ajudar a descobrir os fatores deste guia.

## 4. Princípio central: navegação livre

O diagrama cresce em idas e vindas: ao contar a história de um ciclo, percebe-se que faltava um fator.

- As 7 etapas ficam em **abas sempre visíveis**, e dá para entrar em qualquer uma a qualquer momento.
- **Não há etapa bloqueada.** O relatório sai mesmo com etapas vazias.
- Cada aba mostra um **status** (vazio / em andamento / preenchido), só como informação.
- Os botões "← anterior / Próximo →" são sugestão, não obrigação.
- O Início traz um aviso curto: *"O primeiro desenho nunca é o último. Volte às setas sempre que a história de um ciclo não fizer sentido."*
- Apagar um fator ou uma seta que já aparece num ciclo com nome, na explicação ou numa ação gera **aviso**, e só acontece com confirmação.

## 5. Amigável para leigos

1. **Cada etapa tem um nome comum e uma pergunta-guia.** O nome técnico aparece menor, ao lado:

   | Na tela | Nome do método | Pergunta-guia |
   |---|---|---|
   | 1 · Que problema não vai embora? | Definição do problema (*problem articulation*) | "O que vem piorando, voltando ou não saindo do lugar?" |
   | 2 · Como ele muda com o tempo? | Comportamento ao longo do tempo (*reference mode*) | "Se fosse uma linha num gráfico, que desenho ela teria?" |
   | 3 · Que fatores entram nisso? | Variáveis (*variables*) | "O que aumenta ou diminui e tem a ver com o problema?" |
   | 4 · O que muda o quê? | Relações causais, polaridade e atraso (*links, polarity, delays*) | "Se isto aumenta, o que acontece com aquilo? E demora?" |
   | 5 · Que ciclos aparecem? | Enlaces de reforço e de equilíbrio (*feedback loops*) | "Por onde a mudança volta ao ponto de partida?" |
   | 6 · Por que o problema persiste? | Hipótese dinâmica (*dynamic hypothesis*) e arquétipos | "Que ciclos explicam o desenho da linha?" |
   | 7 · Onde vale a pena mexer? | Pontos de alavancagem (*leverage points*) | "Que mudança enfraquece o ciclo ruim, e o que mais ela provoca?" |

2. **Passos numerados dentro de cada etapa**, com **perguntas em português comum**, o termo técnico num selo pequeno, **"Como fazer, na prática"** com um exemplo curto e **"Saiba mais"** recolhido.
3. **As palavras "polaridade" e "arquétipo"** ficam no selo, no "Saiba mais" e no glossário. Na tela, a pergunta é "aumenta ou diminui?".
4. **Os sinais nunca ficam só no desenho**: cada seta tem a sua frase ao lado. O tipo do ciclo aparece por letra e palavra, e não só por cor.
5. **Não poluir a tela:** com muitos ciclos, a ferramenta destaca um por vez no desenho.
6. **Avisos que explicam o que fazer** (ex.: "O nome 'falta de treinamento' já traz a direção. Tente 'treinamento' e deixe a seta dizer se aumenta ou diminui.").
7. **Glossário** acessível em todas as etapas e também no relatório.
8. **Termos explicados na primeira vez que aparecem**: fator, ciclo, reforço, equilíbrio, atraso, hipótese.
9. **Tela inicial enxuta** (padrão de todas as ferramentas): só boas-vindas curtas, título do estudo e botão **"Começar pela etapa 1 →"**. Sem frase de efeito no cabeçalho.
10. **"O que é esta etapa?" e "Explicação mais detalhada"** (padrão de todas as ferramentas): caixa curta no alto e, abaixo dela, o link fechado com **Para que serve**, **Como fazer**, **um ponto próprio da etapa** e **Cuidado**. Conteúdo previsto:

    | Etapa | Ponto próprio | Cuidado (erro mais comum) |
    |---|---|---|
    | 1 · Problema | O diagrama explica **um problema**, e não o sistema inteiro. É o tema que diz o que entra e o que fica de fora. | Querer desenhar "a empresa toda". O desenho cresce sem parar e não explica nada. |
    | 2 · No tempo | O que importa é o **desenho da linha** (sobe, oscila, estaciona), e não o número exato. A linha é o que os ciclos terão de explicar. | Olhar só para o último mês. Um período curto demais esconde os efeitos que demoram. |
    | 3 · Fatores | O nome é um **substantivo que pode aumentar ou diminuir**, sem dizer a direção: "vendas", e não "queda nas vendas". | Usar acontecimentos ("a máquina 3 quebrou") ou palavras vagas ("tecnologia"). Outro erro é pôr o tempo como causa. |
    | 4 · Setas | O sinal diz o que acontece com o segundo fator **em comparação com o que seria sem a mudança, com o resto igual**. Não diz o que de fato vai acontecer. | Confundir **coisas que andam juntas** com causa. Venda de sorvete e crimes sobem no calor, e um não causa o outro. |
    | 5 · Ciclos | O mesmo ciclo de reforço pode ser **vicioso ou virtuoso**: basta virar o sentido da mudança. | Só contar os sinais de menos. Conte também a história: se ela não fizer sentido, alguma seta está errada. |
    | 6 · Explicação | A explicação é uma **hipótese**. Ela pode estar errada, e deve dizer que dado mostraria isso. | Achar culpados. O método procura a montagem que leva pessoas sensatas a resultados ruins. |
    | 7 · Onde mexer | Pequenas mudanças no lugar certo podem valer mais que muito esforço no lugar errado. E às vezes se acha o lugar certo e se empurra **para o lado errado** (Meadows, citando Forrester). | Tratar o diagrama como previsão. Sem simulação, ele mostra caminhos possíveis, e não o tamanho nem a data do efeito. |

11. **Nenhum travessão nos textos** (padrão de todas as ferramentas). Em células vazias de tabelas, usar "-".

## 6. Autoria e texto-base do método

- **Faixa de autoria** (dentro do bloco fechado "O que é um diagrama de enlace causal?" do Início): *"Diagramas da dinâmica de sistemas, campo criado por Jay Forrester. O guia segue as orientações de John Sterman (2000) para o desenho e de Jac Vennix (1996) para o trabalho em grupo."*
- **Bloco "Autores e textos originais do método"** no Início, fechado até o usuário clicar, com uma frase sobre o que cada obra trouxe:
  - **O livro de referência:** STERMAN, J. D. *Business dynamics*: systems thinking and modeling for a complex world. Boston: Irwin/McGraw-Hill, 2000. (Cap. 3, o processo; cap. 4, os comportamentos; cap. 5, os diagramas.)
  - **As regras do desenho, de graça:** STERMAN, J. D. Fine-tuning your causal loop diagrams: part I e part II. *The Systems Thinker*.
  - **A construção em grupo:** VENNIX, J. A. M. *Group model building*: facilitating team learning using system dynamics. Chichester: Wiley, 1996.
  - **O passo a passo num caso real:** VENNIX, J. A. M. Building consensus in strategic decision making: system dynamics as a group support system. *Group Decision and Negotiation*, v. 4, p. 335-355, 1995.
  - **O papel do facilitador:** VENNIX, J. A. M. Group model-building: tackling messy problems. *System Dynamics Review*, v. 15, n. 4, p. 379-401, 1999. DOI: 10.1002/(SICI)1099-1727(199924)15:4<379::AID-SDR179>3.0.CO;2-E.
  - **Os limites do desenho (1):** RICHARDSON, G. P. Problems with causal-loop diagrams. *System Dynamics Review*, v. 2, n. 2, p. 158-170, 1986. DOI: 10.1002/sdr.4260020207.
  - **Os limites do desenho (2), por que usar + e -:** RICHARDSON, G. P. Problems in causal loop diagrams revisited. *System Dynamics Review*, v. 13, n. 3, p. 247-252, 1997.
  - **Os limites do desenho (3):** LANE, D. C. The emergence and use of diagramming in system dynamics: a critical account. *Systems Research and Behavioral Science*, v. 25, n. 1, p. 3-23, 2008.
  - **Orientações práticas, de graça:** KIM, D. H. Guidelines for drawing causal loop diagrams. *The Systems Thinker*. E WARDMAN, K. Selecting variable names for causal loop diagrams. *The Systems Thinker*.
  - **Os padrões que se repetem:** KIM, D. H. *Systems archetypes I*. Waltham: Pegasus Communications, 1992. Popularizados por SENGE, P. M. *The fifth discipline*. New York: Doubleday, 1990.
  - **Onde mexer, de graça:** MEADOWS, D. H. *Leverage points*: places to intervene in a system. Hartland: The Sustainability Institute, 1999.
  - **Roteiros para oficinas:** HOVMAND, P. S. et al. Group model-building "scripts" as a collaborative planning tool. *Systems Research and Behavioral Science*, v. 29, n. 2, p. 179-193, 2012. DOI: 10.1002/sres.2105.
  - **Manual recente, de graça:** BARBROOK-JOHNSON, P.; PENN, A. S. Causal loop diagrams. In: *Systems mapping*: how to build and use causal models of systems. Cham: Palgrave Macmillan, 2022. cap. 4. DOI: 10.1007/978-3-031-01919-7_4.
  - **Em português, de graça:** SALES, L. S. B.; ROSES, L. K.; PRADO, H. A. Aplicação do balanced scorecard dinâmico na governança da informação do Exército Brasileiro. *Gestão & Produção*, v. 23, n. 4, p. 757-770, 2016. DOI: 10.1590/0104-530X2155-15.
- **Links clicáveis:** pelo DOI ou pelo endereço quando existem; nas outras, busca no Google Acadêmico. Só abrem ao clicar.
- **No relatório:** a linha "Proposto por" em cada capítulo, e referências em ABNT com link.
- **Em que esta spec se apoia (22/12/2026):** textos abertos, consultados por leitura assistida, e não página a página:
  - Sterman, partes I e II: sinais, atrasos, metas, nomes dos ciclos, causa e coincidência, tamanho do desenho;
  - Vennix (1995): a ordem da construção (fatores escritos em silêncio, fator central, causas, consequências e, por fim, as ligações entre consequências e causas, que formam os ciclos);
  - Vennix (1999): a postura de quem conduz (neutro no conteúdo, pergunta em vez de responder, separa a hora de dar ideias da hora de avaliar);
  - Richardson (1997) e um texto dele sobre mapas e modelos: por que usar + e -, e por que não se deve prever comportamento só pelo desenho;
  - Kim (dois textos), Wardman, Meadows (1999) e o capítulo de Barbrook-Johnson e Penn (2022);
  - Mui et al. (2019, DOI 10.1371/journal.pone.0216985): uma oficina real, das linhas no tempo até as ações;
  - Sales, Roses e Prado (2016): os termos em português;
  - um resumo de aula sobre o livro de Sterman: que ciclos costumam gerar cada desenho de linha (etapa 6).
- **O que não foi lido:** os livros de Sterman (2000), Vennix (1996) e Senge (1990), que são pagos, Richardson (1986) e o artigo de Lane (2008), do qual só se viu o resumo. Os textos mais úteis para conferir a spec são os **capítulos 4 e 5 de Sterman (2000)** e o **capítulo 6 de Vennix (1996)**, sobre a dinâmica de sistemas sem números, se o professor os tiver.
- **Críticas ao método, ditas na tela e no relatório:** o desenho sozinho não permite prever o comportamento, a não ser em casos muito simples ou já estudados (Richardson); dá muito poder a quem conduz; e só olha para o que forma ciclo. Quem precisa de números deve seguir para um modelo de simulação, com estoques e fluxos.

## 7. O que a ferramenta faz

### 7.0 Início
- **Aberto:** só o cartão de boas-vindas: "Bem-vindo ao Guia Enlace Causal", uma frase ("Um passo a passo para descobrir por que um problema persiste, com os diagramas da dinâmica de sistemas, segundo John Sterman e Jac Vennix."), o campo **Título do estudo** e o botão **"Começar pela etapa 1 →"**.
- **Fechados, abrem com um clique:** "O que é um diagrama de enlace causal?" (explicação curta, figura com um ciclo de reforço e um de equilíbrio, e faixa de autoria), "Como usar" (em grupo ou sozinho), "Autores e textos originais do método" e "Glossário".
- Botões: **Carregar exemplo**, **Resetar**, **Salvar arquivo**, **Abrir arquivo**, **Apagar dados deste navegador**, e o link **"← Todos os guias"**.
- Nome do autor opcional e fora da guarda automática, como nas outras ferramentas.

### 7.1 Que problema não vai embora? (Definição do problema)
1. **O que está acontecendo?**: uma ou duas frases. Aviso quando a frase parece uma solução.
2. **O fator central** (*variável-problema*): o que, no problema, aumenta ou diminui ("paradas de máquina"). Ele entra sozinho na etapa 3.
3. **O que já foi tentado, e o que aconteceu depois?**: lista curta, até 6 itens. É a melhor pista para achar os ciclos.
4. **Que período vamos olhar?** (*horizonte de tempo*): quanto para trás e quanto para a frente, em semanas, meses ou anos.
5. **Quem participa e como o estudo está sendo feito?**: até 8 participantes, por papel, e se é um grupo, entrevistas, documentos ou uma pessoa sozinha.

### 7.2 Como ele muda com o tempo? (Comportamento ao longo do tempo)
1. **Escolher o desenho da linha** do fator central, entre seis figuras: cresce ou cai cada vez mais rápido · aproxima-se de um nível e fica · sobe e desce · cresce e depois estaciona · cresce, passa do ponto e oscila · cresce e desaba. Há também "não sei".
2. **Ajustar a linha** (opcional): arrastar 8 pontos num quadro, ou escolher a altura de cada um numa lista. O eixo vertical diz só "baixo" e "alto".
3. **E daqui para a frente?**: o que o grupo **teme** e o que o grupo **deseja**, em duas linhas tracejadas.
4. **Outros fatores** (opcional): até 4 linhas a mais, para comparar com a do fator central.
5. **De onde vem isso?**: dados, lembrança do grupo ou estimativa. Entra no relatório.

### 7.3 Que fatores entram nisso? (Variáveis)
1. **Anotar os fatores**, um por linha. Dá para **colar várias linhas** de uma vez. Em grupo, a tela sugere que cada um escreva em silêncio antes de falar (Vennix).
2. **Conferir os nomes**, com avisos simples, que o usuário pode ignorar:
   - começa com "falta de", "excesso de", "aumento", "queda", "mais", "menos", "baixo" ou "alto": sugere tirar a direção;
   - começa com verbo: sugere um substantivo;
   - tem mais de 5 palavras: sugere encurtar;
   - tem "tempo" ou "passar dos anos" como causa sozinha: lembra que o tempo não é causa.
3. **Faz diferença?**: "Se isto dobrasse ou caísse pela metade, o problema mudaria?" Sim, não, não sei. Quem recebe "não" vai para a lista **"de fora por enquanto"** e não aparece no desenho.
4. **Fator que ninguém controla** (*variável externa*): marca opcional ("chuva", "preço do dólar").
5. Aviso a partir de 20 fatores (sugere começar pelo núcleo); limite de 40.

### 7.4 O que muda o quê? (Relações, polaridade e atraso)
1. **Primeiro as causas, depois as consequências** (*ordem de Vennix*): a ferramenta parte do fator central e pergunta "O que faz isto aumentar ou diminuir?". Depois, "O que muda quando isto muda?". Em seguida, faz as mesmas perguntas para os outros fatores e, no fim, **"Alguma consequência volta e mexe numa das causas?"**, que é o que fecha os ciclos.
2. **O sentido** (*polaridade*): "Se o primeiro aumenta, o segundo..." **aumenta também (+)** ou **diminui (-)**. A frase aparece para conferir: *"Quanto mais consertos de emergência, menos horas de manutenção preventiva."* A leitura contrária também: *"E quanto menos consertos de emergência, mais horas de manutenção preventiva."*
3. **"Depende"**: se o grupo não consegue escolher, a ferramenta explica que devem existir **dois caminhos diferentes** e ajuda a separar, com um fator no meio de cada um. Ex.: aumentar o preço rende mais por unidade, mas vende menos unidades.
4. **Demora?** (*atraso*): sim ou não. No desenho, a seta ganha dois riscos (//) e a palavra "demora".
5. **Quanta certeza temos?**: há dados, é experiência do grupo ou é um palpite. O palpite aparece com linha tracejada e vai para "o que falta conferir" no relatório.
6. **O diagrama**, desenhado sozinho em setas curvas enquanto o usuário responde. Dá para **arrastar** as caixas, aproximar e afastar, e voltar com **"Arrumar sozinho"**. Clicar num fator destaca o que está ligado a ele.
7. Botão para **inverter a seta**. Não se liga um fator a ele mesmo nem se repete uma ligação no mesmo sentido.
8. Tudo o que se faz no desenho também se faz por listas e botões. Limite de 80 setas.

### 7.5 Que ciclos aparecem? (Enlaces de reforço e de equilíbrio)
1. **A ferramenta encontra os ciclos** e mostra um cartão para cada um, dos mais curtos para os mais longos: o caminho, o tipo, se tem demora e a **história** em frases ("Quanto mais paradas, mais consertos de emergência. Quanto mais consertos de emergência, menos paradas. A mudança volta diminuída: é um ciclo de equilíbrio."). Um botão destaca o ciclo no desenho.
2. **Como o tipo é definido**, com a regra escrita na tela: número par de sinais de menos (ou nenhum) é **reforço**; número ímpar é **equilíbrio**.
3. **Esta história faz sentido?**: **sim**, **não** (leva às setas do ciclo, para corrigir) ou **preciso ver melhor**.
4. **Dar nome aos ciclos**: o grupo escolhe os que importam, até 8, e dá um nome fácil de lembrar ("Apagar incêndio"). Eles recebem os números R1, R2, B1, B2.
5. **Para o ciclo de reforço:** hoje ele está sendo **vicioso** (piora), **virtuoso** (melhora) ou **não sei**.
6. **Para o ciclo de equilíbrio:** "Que nível ou meta ele tenta manter, e quem definiu essa meta?" (*meta*, recomendação de Sterman).
7. **Nenhum ciclo?** A ferramenta diz isso e volta à pergunta "Alguma consequência volta e mexe numa das causas?". Mostra também os fatores soltos e os que só recebem ou só enviam setas.
8. Se houver ciclos demais, mostra os 20 mais curtos e avisa que há outros.

### 7.6 Por que o problema persiste? (Hipótese dinâmica e arquétipos)
1. **O desenho da linha e os ciclos lado a lado.** A ferramenta mostra que ciclos **costumam** gerar o desenho escolhido na etapa 2, e se eles existem no diagrama:

   | Desenho da linha | Ciclos que costumam gerar |
   |---|---|
   | Cresce ou cai cada vez mais rápido | Reforço mandando |
   | Aproxima-se de um nível e fica | Equilíbrio mandando |
   | Sobe e desce | Equilíbrio **com demora** |
   | Cresce e depois estaciona | Reforço no começo, equilíbrio depois |
   | Cresce, passa do ponto e oscila | Reforço e equilíbrio **com demora** |
   | Cresce e desaba | Reforço que gasta o próprio limite |

   Se faltar um deles, o aviso é: "Pode estar faltando um ciclo no desenho." Nunca diz que o diagrama está certo.
2. **Padrões conhecidos** (*arquétipos*): a ferramenta procura três, por regra escrita na tela, e pergunta se é o caso. O usuário responde **É isto mesmo**, **Não é o caso** ou **Preciso ver melhor**. Os ciclos que levaram à sugestão aparecem sempre.

   | Padrão | Em palavras comuns | Regra da ferramenta |
   |---|---|---|
   | **Conserto que falha** (*fixes that fail*) | A solução alivia logo, mas traz de volta o problema mais tarde. | Um ciclo B e um R começam juntos no problema e passam pela mesma solução. Depois dela não têm outro fator em comum, e só a volta do R demora. |
   | **Transferir o fardo** (*shifting the burden*) | O alívio rápido tira a força da solução de verdade. | Dois ciclos B têm em comum só o problema, um deles sem demora e o outro com demora, e há uma seta de menos que vai de um fator do rápido para um do demorado. |
   | **Limite ao sucesso** (*limits to success*) | O que fazia crescer encontra um freio. | Um ciclo R marcado como virtuoso e um B com demora têm um só fator em comum. |

3. **A nossa explicação**: um texto curto do grupo, com um começo sugerido: *"[O fator central] [desenho da linha] porque..."*, e a lista dos ciclos com nome ao lado, para citar.
4. **O que mostraria que estamos errados?**: um campo. Com ele vai a lista automática das setas que são palpite.
5. **O que já foi tentado** (etapa 1) aparece ao lado, com a pergunta: "O diagrama explica por que isso não resolveu?"

### 7.7 Onde vale a pena mexer? (Pontos de alavancagem)
1. **Tipos de mudança**, em palavras comuns, com exemplos, como ajuda para ter ideias. São uma seleção da lista de Meadows (1999), da que costuma mudar menos para a que costuma mudar mais. A autora avisa que a ordem é provisória:
   - mudar um número (verba, quantidade, taxa);
   - encurtar uma demora, ou esperar o efeito aparecer;
   - fortalecer um ciclo de equilíbrio que ajuda;
   - enfraquecer um ciclo vicioso;
   - fazer a informação chegar a quem decide;
   - mudar uma regra;
   - mudar a meta.
2. **Ações**, até 10. Cada uma diz: o que fazer, o **tipo**, **em que seta, fator ou ciclo mexe** e se quer aumentar, diminuir, cortar ou criar uma ligação.
3. **O que mais isso provoca?** (*efeito colateral*): a ferramenta segue as setas a partir do ponto escolhido e lista os fatores que podem mudar, com o caminho e com a demora. Quando dois caminhos levam a sentidos opostos, avisa: "pode aumentar por um lado e diminuir por outro". O grupo escreve o que acha.
4. **Pode piorar antes de melhorar?**: sim, não, não sei. Aparece quando há demora no caminho.
5. **Combinado**: para as ações escolhidas, primeiro passo, responsável (por papel), prazo e **que fator acompanhar** para saber se deu certo.
6. **Conferência final**, uma pergunta: "Esta ação muda o ciclo, ou só alivia o sintoma?"
7. **Não há nota nem ordem automática das ações.**

### 7.8 Relatório em PDF e em Word
- Dois botões: **"Imprimir / Salvar em PDF"** e **"Baixar em Word (.docx)"** (ver `PADROES.md`), com o gerador de `_comum/gerador-word.js`.
- Capa, sumário, um capítulo por etapa (com "Proposto por"), pendências, limites do método, glossário e referências em ABNT com link.
- **Figuras** (imagem PNG no Word): as linhas no tempo, o diagrama completo com a legenda e **uma figura por ciclo com nome**, para a letra ficar legível na folha A4.
- **Tabelas de verdade**: fatores, relações (de, para, sentido, demora, certeza), ciclos (nome, tipo, caminho, história), padrões, ações e combinado.
- **As regras da ferramenta escritas por extenso** (tipo do ciclo, padrões, efeitos das ações), para que qualquer pesquisador possa refazer.
- Usa os **nomes técnicos** do método, com o glossário no final. O que estiver vazio aparece como pendência.

### 7.9 Exemplo fictício (proposta, o professor escolhe)
O exemplo só serve para mostrar a ferramenta preenchida. Ele entra com **Carregar exemplo** e sai com **Resetar**.

**Telhas Serra do Sol, fábrica fictícia de telhas: por que as máquinas param cada vez mais, se a equipe de manutenção nunca trabalhou tanto?**

- **Fator central:** paradas de máquina. **Período:** 18 meses para trás e 12 para a frente. **Desenho da linha:** cresce cada vez mais rápido.
- **O que já foi tentado:** horas extras para recuperar a produção (o atraso caiu por um mês e voltou); contratar um mecânico para emergências (as paradas ficaram mais curtas, mas não diminuíram).
- **10 fatores:** 1 paradas de máquina, 2 produção atrasada, 3 pressão para entregar, 4 consertos de emergência, 5 horas de manutenção preventiva, 6 desgaste das máquinas, 7 horas extras, 8 cansaço da equipe, 9 erros de operação, 10 projetos de melhoria das máquinas.
- **16 setas** (com // quando demora):

| De | Para | De | Para |
|---|---|---|---|
| 1 | 2 (+) | 4 | 1 (-) |
| 2 | 3 (+) | 4 | 5 (-) |
| 3 | 7 (+) | 3 | 5 (-) |
| 7 | 2 (-) | 5 | 6 (-) // |
| 7 | 8 (+) // | 6 | 1 (+) |
| 8 | 9 (+) | 1 | 10 (+) // |
| 9 | 1 (+) | 4 | 10 (-) |
| 1 | 4 (+) | 10 | 6 (-) // |

- **7 ciclos, conferidos por programa:**

| Ciclo | Nome | Caminho |
|---|---|---|
| B1 | Conserto rápido | 1, 4, 1 |
| B2 | Cuidar da causa | 1, 10, 6, 1 (demora) |
| B3 | Correr atrás do atraso | 2, 3, 7, 2 |
| R1 | Apagar incêndio | 1, 4, 5, 6, 1 (demora) |
| R2 | Sem gente para melhorar | 1, 4, 10, 6, 1 (demora) |
| R3 | A pressa come a prevenção | 1, 2, 3, 5, 6, 1 (demora) |
| R4 | O preço da hora extra | 1, 2, 3, 7, 8, 9, 1 (demora) |

- **Padrões que aparecem:** *conserto que falha* em quatro pares de ciclos: B1 com R1, B1 com R2, B3 com R3 e B3 com R4. *Transferir o fardo* uma vez: os consertos de emergência (B1) tiram gente dos projetos de melhoria (B2). No exemplo, o grupo confirma B1 com R1, B3 com R4 e a transferência do fardo, e recusa os outros dois por serem variações dos primeiros.
- **Explicação:** cada conserto resolve a parada de hoje e tira horas da prevenção. Meses depois, o desgaste traz mais paradas, e a equipe trabalha mais para ficar no mesmo lugar.
- **Ações:** reservar horas fixas de prevenção que a produção não pode usar (mexe na seta 4 para 5); limitar as horas extras seguidas (mexe no fator 7, e o atraso pode crescer no começo); mostrar no quadro da fábrica as horas de prevenção, e não só as paradas (informação).
- **O que o exemplo mostra:** o problema parecia ser "falta de mecânico". O diagrama mostra que consertar mais rápido, sozinho, alimenta o problema.
- A situação é inspirada num padrão descrito por Repenning e Sterman (2001, DOI 10.2307/41166101). Os nomes e os dados são inventados.

**Outras duas opções de exemplo:** a evasão num curso de graduação noturno, ou o trânsito numa cidade média que alarga avenidas e continua engarrafada.

## 8. Critérios de aceite

1. As 7 etapas abrem a qualquer momento, sem bloqueio, inclusive com o estudo vazio. Um estudo novo começa em branco.
2. É possível cadastrar, editar, colar em lote e apagar fatores, setas e ações, dentro dos limites da seção 7. Mudar um nome não apaga nada.
3. Os avisos de nome aparecem nos casos previstos e podem ser ignorados.
4. Cada seta tem sentido, demora e certeza, pode ser invertida e aparece como frase nas duas leituras. A ferramenta não aceita ligar um fator a ele mesmo nem repetir uma ligação.
5. "Depende" abre a ajuda para separar os dois caminhos e nunca cria uma seta sem sentido definido.
6. O diagrama se desenha sozinho, com 40 fatores e 80 setas, sem caixas sobrepostas. As caixas podem ser arrastadas, a posição fica guardada, e "Arrumar sozinho" refaz o desenho.
7. A ferramenta encontra todos os ciclos em diagramas pequenos conferidos à mão e acerta o tipo de cada um. No exemplo, são os 7 da seção 7.9.
8. Com ciclos demais, mostra os 20 mais curtos, avisa e não trava.
9. A história de cada ciclo segue os sinais das setas e se refaz quando uma seta muda.
10. O nome, o tipo e a avaliação de um ciclo continuam guardados enquanto o ciclo existir. Se ele deixar de existir, a ferramenta avisa.
11. Os três padrões aparecem quando a regra manda e só então. Os do exemplo batem com a seção 7.9. A resposta do usuário é respeitada.
12. Os efeitos de cada ação seguem as setas e apontam os caminhos em sentidos opostos.
13. Não aparece nota, ordem automática de ações nem previsão numérica em lugar nenhum. A tela e o relatório dizem que o diagrama é uma hipótese.
14. Apagar algo usado em outra etapa gera aviso e confirmação.
15. O PDF e o Word saem com o estudo completo ou incompleto e listam as pendências. O Word abre no Word, no LibreOffice e no Google Docs, com tabelas de verdade e figuras legíveis.
16. A guarda é automática no navegador, e dá para salvar e abrir o estudo em arquivo (`.enlace.json`).
17. É um único arquivo HTML, que funciona sem internet e em navegadores a partir de 2017.
18. Nenhum dado sai do navegador: sem rastreadores, sem bibliotecas externas que enviem dados.
19. Toda a interface está em português. Sentido, demora e tipo de ciclo se distinguem por sinal, letra ou palavra, e não só por cor.
20. **Para leigos:** cada etapa tem nome comum e pergunta-guia; cada passo tem selo com o termo técnico, "Como fazer, na prática" e "Saiba mais" recolhido; os avisos dizem o que fazer.
21. **Autoria:** a faixa e o bloco "Autores e textos originais" aparecem no Início, fechados; o relatório traz "Proposto por" e as referências completas.
22. **Tela inicial enxuta**, **explicação em cada etapa** e link **"← Todos os guias"**, conforme o `PADROES.md` (conferido por teste).
23. **Sem travessões:** o arquivo não contém os caracteres de travessão nem de meia-risca (conferido por teste).
24. O guia entra na tela inicial da suíte, com imagem e relatório de exemplo.

## 9. Desenvolvimento por etapas

| Etapa | Conteúdo |
|---|---|
| **A** | Estrutura (abas livres, guarda automática, arquivo), Início, etapas 1 a 4, com o diagrama desenhado sozinho. |
| **B** | Etapas 5 e 6: ciclos, histórias, padrões e explicação. |
| **C** | Etapa 7: ações e efeitos. Relatório completo em PDF e Word, exemplo, tela inicial da suíte e revisão final. O `/registro` para o INPI fica para o final do projeto. |

**O que se aproveita do Guia SODA:** a busca de círculos, o arrastar das caixas, o destaque ao clicar e a imagem do mapa para o Word. **O que muda:** o desenho da SODA põe os objetivos no alto e as ações embaixo. Aqui não há alto nem baixo, e os ciclos precisam aparecer **redondos**, com setas curvas. Essa é a parte mais trabalhosa.

## 10. O que é da ferramenta, e não do método

Fica escrito na tela ("Saiba mais") e no relatório:
- a divisão em **7 etapas**, que junta orientações de Sterman, Vennix, Kim e Meadows;
- as três respostas de certeza (dados, experiência, palpite);
- as **regras** que reconhecem os três padrões num diagrama. Os padrões são da literatura; a regra automática é da ferramenta;
- a lista automática de efeitos de cada ação;
- a seleção de 7 tipos de mudança, tirada dos 12 pontos de Meadows;
- os limites de quantidade.

## 11. Fora desta versão (anotado para a v2)

- **Simulação**, estoques e fluxos. É outro tipo de ferramenta, com números e equações.
- Outros padrões conhecidos (metas que caem, escalada, sucesso para quem já tem sucesso, tragédia dos comuns, crescimento com pouco investimento).
- Juntar diagramas feitos por grupos diferentes.
- Trazer as ideias de um estudo do Guia SODA como fatores.
- Exportar para programas de dinâmica de sistemas.

## 12. Privacidade (LGPD)

- Nada é coletado, enviado ou armazenado fora do navegador do usuário.
- A guarda automática fica só no navegador da pessoa e pode ser apagada com um botão.
- Participantes e responsáveis são registrados por papel ("Chefe da manutenção"), não por nome.
- O exemplo e os testes usam apenas dados fictícios.

## 13. Decisões do professor

- **21/12/2026:** pedido do professor: implementar seis guias novos para fechar a versão 1 da suíte. O de enlace causal é o terceiro. Pasta `10-guia-enlace/`. Padrões do `PADROES.md` aplicados desde o início.
- **22/12/2026:** spec aprovada, com o exemplo da fábrica de telhas (Telhas Serra do Sol).
