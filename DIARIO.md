# Diário — Ferramentas Sabáticas

## Sessão 1 — 28/11/2026 (sábado à noite)

**Feito**
- Escolha da primeira ferramenta, depois de discutir ideias em gestão de
  projetos, MCDA e PO soft.
- 01-ssm-definicao-raiz: spec aprovada → plano → tarefas → código →
  19 testes automáticos aprovados (critérios de aceite da spec).
- Spec da Matriz de Riscos escrita e guardada em `_ideias/` para outro sábado.

**Decisões**
- Frase-modelo da definição-raiz aprovada, com muita explicação para leigos.
- Critérios 3E: opcionais.
- Exemplo: restaurante universitário de universidade fictícia (3 perspectivas).
- Campo "responsável"/nomes de pessoas evitados por LGPD; orientação no README.

**Mudança de rumo (22h10)**
- Professor gostou da v1 e decidiu ampliar: um **guia da SSM completa**
  (7 estágios), com figura rica e relatório em PDF no final.
- Decisões: não usar "validado" — o relatório deve ser organizado,
  estável e bem documentado; editor de figura rica fica para a v3
  (na v2, figura rica = imagem enviada); registrar no INPI só a
  versão completa.
- Decisões (22h18): guarda automática no próprio navegador (regra LGPD
  revisada nas Instruções gerais); nome do autor opcional, fora da
  guarda automática; desenvolvimento por etapas (A: estrutura + estágios
  1–3 + relatório; B: estágios 4–5; C: estágios 6–7 + registro).
- Spec v2 completa em `01-ssm-definicao-raiz/spec-v2.md`.
- Spec v2 aprovada (22h31) e **Etapa A feita na mesma noite**:
  pasta renomeada para `01-guia-ssm/` (v1 guardada em `v1/`);
  estrutura com menu e status por estágio, guarda automática no
  navegador, salvar/abrir arquivo, estágios 1–3, páginas "em breve"
  para 4–7, relatório (capa, sumário, capítulos, figuras/tabelas
  numeradas, pendências, glossário, referências), exemplo fictício
  com figura rica desenhada. 31 testes automáticos aprovados.

**Falta**
- Ajustes pós-teste (22h57): menu de estágios sempre na lateral (também
  em telas estreitas); janelinhas do navegador (confirmar/perguntar)
  trocadas por caixas da própria página, porque a pré-visualização as
  bloqueava e botões como "Novo" pareciam não funcionar. 35/35 testes.
- 23h02: no Chrome do professor (Linux) a página abriu vazia — o
  JavaScript não rodou. Código tornado compatível com navegadores a
  partir de 2017 (sem recursos recentes) e incluída mensagem de erro na
  própria página, com dados do navegador, caso algo falhe ao iniciar.
- 23h04: funcionou no Chrome do professor. Ajustes: espaçamentos
  compatíveis com Chrome antigo (botões e bolinhas estavam grudados) e
  mensagem de confirmação após Novo / Carregar exemplo / Abrir arquivo.
- 23h08: o botão "Novo" confundia (parecia abrir um formulário). Decisão:
  renomeado para "Novo estudo" e, em seguida (23h10), para "Resetar",
  que apaga os campos e leva direto ao Estágio 1; botão
  "Começar pelo Estágio 1 →" no Início; botões "← anterior / Próximo →"
  no fim de cada estágio (passo a passo). 39/39 testes.
- 23h14: decidido manter o plano — editor de figura rica DEPOIS das
  Etapas B e C (proposta discutida: área de desenho, biblioteca de ~40
  elementos próprios, caneta à mão livre, desfazer/refazer; ~2 sessões;
  em aberto: ícones específicos de cadeias produtivas; uma ou várias
  figuras por estudo).
- Repositório GitHub criado pelo professor e conectado:
  thomasgoncalo-cmyk/Ferramentas-Sab-ticas (primeiro envio nesta sessão).
- Em aberto: juntar "Resetar" e "Apagar dados deste navegador" num botão
  só? (por ora, mantidos separados).
- Etapa B: estágio 4 (modelos conceituais com diagrama automático) e
  estágio 5 (comparação).
- Etapa C: estágios 6 e 7, revisão final e `/registro` para o INPI.
- Ao concluir o guia completo (fim da Etapa C): preparar `/registro` (descrição técnica, linguagem,
  campo de aplicação, tipo de programa, data, hash SHA-512).
- Confirmar titularidade com o NIT da UFERSA.

**Ideias na fila**
- Gestão de projetos: Matriz de riscos (spec pronta), PERT/CPM, mapa de stakeholders.
- MCDA: elicitação de pesos (ROC/SWING) → AHP → TOPSIS → PROMETHEE II → PROMSORT.
- PO soft: AIDA (Escolha Estratégica), VFT (Keeney), mapa cognitivo (SODA);
  v2 do SSM (modelo conceitual).

## Sessão 2 — 29/11/2026 (domingo de manhã)

**Feito (ajustes na Etapa A, antes da Etapa B)**
- Estágio 1: "Saiba mais — exemplos de atores" (5 tipos de ator, exemplo do
  restaurante, exemplo de cadeia produtiva, erro comum); cada campo agora fica
  num bloco próprio, com espaçamento (vale para todos os estágios); colunas da
  lista de atores com títulos.
- Estágio 3 reorganizado para leigos em 6 passos numerados: 1 ponto de vista
  (perspectivas, em bloco separado), 2 frase simples (PQR), 3 coração (T e W),
  4 envolvidos e limites (C, A, O, E), 5 definição-raiz, 6 como medir (3E,
  opcional). Perguntas em português comum com a letra da SSM num selo;
  siglas explicadas num "Saiba mais"; prévia da definição no topo;
  comparação entre perspectivas recolhida no fim.
- Passo 1 com exemplo "Como fazer, na prática": estudantes → pró-reitoria →
  empresa que administra o restaurante.
- Exemplo fictício refeito para bater com a explicação: perspectivas dos
  estudantes, da pró-reitoria de assuntos estudantis e da empresa terceirizada
  (estágios 1 e 2 e figura rica ajustados; comissão de sustentabilidade
  continua como ator). `relatorio-exemplo.pdf` regenerado.
- Testes: 44/44 (5 novos).
- Autoria do método em destaque: cartão "Autores e textos originais do método"
  no Início; quadro "Quem propôs" no topo de cada estágio; "Proposto por" em
  cada capítulo do relatório; referências ABNT com link clicável (também no
  PDF). Fontes: Checkland (1972, artigo original da SSM); Smyth e Checkland
  (1976, CATWOE); Checkland (1981, 7 estágios, figura rica, modelos);
  Checkland e Scholes (1990, Análises 1–3 e 3E); Checkland e Poulter (2006,
  PQR); Checkland (2000, retrospectiva, DOI). Os artigos de 1972 e 1976 não
  têm versão digital oficial: o link abre a busca no Google Acadêmico.
  Links só abrem ao clicar (nenhuma conexão automática). 48/48 testes.

**Decisões**
- No relatório em PDF, as siglas tradicionais (CATWOE etc.) continuam.

**Etapa B feita (manhã de 29/11)**
- Estágio 4 (modelos conceituais) em 5 passos: escolher a definição-raiz;
  listar atividades com "depende de" (botões numerados); monitoramento e
  controle M1–M3 já criado (editável, mostra os 3E); diagrama automático
  em camadas (setas longas em curva); observações. Avisos: regra 7 ± 2,
  atividade solta, sem dependências, dependência circular.
- Estágio 5 (comparação) em 3 passos: escolher a perspectiva; um cartão por
  atividade (existe? como? quem? como é avaliada? comentários), com cor
  conforme a resposta; resumo com contagem e "candidatas a mudança".
- Relatório: capítulos dos estágios 4 (figura + tabela por perspectiva) e
  5 (tabela de comparação por perspectiva). Nova referência: Miller (1956),
  origem da regra "7 ± 2" (DOI). Glossário ampliado.
- Exemplo fictício completo nos estágios 4 e 5 (três perspectivas).
- Testes: 65/65.

**Decisões (Etapa B)**
- Um modelo por definição-raiz; monitoramento criado automaticamente e
  editável (padrão de Checkland; o professor autorizou seguir "na mesma
  linha").

- 08h27: quadro "Quem propôs" retirado do topo dos estágios, a pedido do
  professor; a autoria fica só no Início (faixa + cartão "Autores e textos
  originais") e, no relatório, nas linhas "Proposto por" e nas referências.

**Etapa C feita (08h30–)**
- Estágio 6 (mudanças) em 3 passos: candidatas vindas do Estágio 5 (botão
  "Transformar em mudança", com origem preenchida); cartão por mudança com
  descrição, origem, tipo (estrutura/processo/atitude), desejável? e
  viável? (sim/talvez/não + justificativa) e situação calculada
  (aprovada / em debate / descartada); resumo. "Acomodação" no Saiba mais.
- Estágio 7 (ação): ações por mudança aprovada (o quê, quem por papel,
  prazo) e tabela "Plano de ação".
- Relatório completo com os 7 estágios; exemplo fictício completo (5
  mudanças: 3 aprovadas, 1 em debate, 1 descartada; 4 ações).
- Ajuste: conteúdo não alarga a tela em janelas estreitas.
- Testes: 79/79.
- `registro/`: descrição técnica, linguagem, campo de aplicação e tipo de
  programa (descrições; códigos a escolher com o NIT), data de criação,
  hash SHA-512 do código-fonte e da pasta, e script `gerar-hash.sh` para
  recalcular.

- 08h50: tudo enviado ao GitHub (escrita liberada após pedido do professor).

**Falta**
- Teste final do professor (em outra conversa).
- Com o NIT: titularidade, criadores e códigos do INPI; recalcular o hash
  se algo mudar depois do teste.
- v3: editor de figura rica.

## Sessão 3 — 29/11/2026 (domingo, 09h11–) — teste final do professor

**Feito**
- Estágio 1: preocupações agora são registradas **por ator** (nova coluna
  "O que o preocupa" na lista de atores, ao lado de "O que quer"). As caixas
  de texto da lista crescem conforme o conteúdo.
- O antigo campo "Preocupações" virou "Preocupações gerais ou compartilhadas
  (opcional)", para o que é de vários atores ou da situação como um todo.
- Relatório: tabela "Atores envolvidos, seus interesses e preocupações"
  (3 colunas); preocupações gerais logo abaixo, só se preenchidas.
- Exemplo fictício: preocupações distribuídas entre os 6 atores + 2 gerais.
- Arquivos salvos antes continuam abrindo: o texto antigo vai para o campo geral.
- Testes: 84/84 (5 novos). `relatorio-exemplo.pdf` regenerado; hash SHA-512
  recalculado em `registro/`.

**Decisões**
- Estágio 1 conta como completo quando pelo menos um ator tem preocupação
  registrada (não exige de todos, para não travar o levantamento).

**Editor de figura rica (09h40–) — antecipado a pedido do professor, versão completa**
- Spec, plano e tarefas em `01-guia-ssm/spec-editor-figura-rica.md`.
- Editor na própria página (Estágio 2): biblioteca de 43 elementos próprios em
  6 grupos (incl. cadeias produtivas: lavoura, salina, armazém, caminhão, navio,
  consumidor, pesca, meio ambiente, água); seta, seta dupla, influência
  (tracejada) e linha, com texto; caneta livre; texto livre; mover, tamanho,
  duplicar, frente/trás, apagar; 7 cores, 3 espessuras, tamanho do texto;
  desfazer/refazer (também Ctrl+Z/Ctrl+Y); teclado (Delete, setas, Ctrl+D).
- "Trazer atores do Estágio 1": boneco por ator + balão com a preocupação dele.
- "Baixar imagem (PNG)". Área de desenho se ajusta à janela (também estreita).
- O desenho é guardado como lista de elementos (editável depois) e convertido
  em SVG para tela, relatório e PDF. Ao abrir arquivo, tudo é conferido
  (textos tratados como texto; elementos desconhecidos descartados).
- Foto continua possível; foto e desenho se substituem, com aviso.
- Exemplo fictício refeito no editor. Versão do app: 2.1.
- Testes: 112/112 (28 novos). PDF de exemplo e hash SHA-512 atualizados.

**Decisões (editor)**
- Uma figura por estudo; letra "à mão" (Comic Sans) com reserva sem serifa
  em computadores que não a têm (Linux).
- Ficam para depois: ligações que acompanham os elementos ao movê-los; várias
  figuras por estudo; importar ícones próprios.

**Biblioteca ampliada (10h00–) — a pedido do professor**
- De 43 para 86 elementos, em 9 grupos. Novos grupos: Relações e comunicação;
  Logística e transporte; Energia e meio ambiente. Novos elementos em Pessoas,
  Lugares, Cadeias produtivas (fazenda, trator, gado, grãos), Recursos e regras
  (indicador, cronograma, restrição, solução, manutenção, capacitação) e
  Formas (nota adesiva, círculo, seta larga).
- Caixa "Procurar elemento" na biblioteca (ignora acentos).
- Testes: 115/115. PDF de exemplo e hash SHA-512 atualizados.

**Inovações simples (10h06–) — professor escolheu 4 de 6 sugestões**
- Modelos prontos de figura (cadeia produtiva, serviço público, projeto):
  aparecem só com o desenho vazio, num cartão "Como você quer começar?",
  junto com "Atores do Estágio 1" e "Começar em branco".
- "Conferir a figura: X de 6": pessoas, estrutura, processos, o que pensam,
  conflitos e observador (Checkland); recolhida numa linha, com dica do que falta.
  Os modelos deixam "conflitos" de propósito para o grupo preencher.
- Modo apresentação (tela cheia, sem menus; Esc sai), no editor e no Estágio 2.
- Estágio 3: "Criar perspectivas a partir dos atores" (só aparece quando há
  ator sem perspectiva; reaproveita a "Perspectiva 1" vazia).
- Testes: 130/130. PDF de exemplo e hash SHA-512 atualizados.

**Decisões**
- Princípio reforçado pelo professor: não poluir a tela; pensar sempre no
  usuário mais leigo (cada recurso aparece só quando faz sentido).
- Sugestões não escolhidas, para depois: ligações que acompanham os elementos;
  encaixar na grade.

**Falta**
- Professor testar o editor e o restante do guia.
- (10h12) Tudo enviado ao GitHub a pedido do professor.
- Com o NIT: titularidade, criadores e códigos do INPI.

## Sessão 4 — 29/11/2026 (domingo, 11h40–) — 02 · Guia SCA (em paralelo ao SSM)

**Feito**
- Escolhida a segunda ferramenta: Abordagem da Escolha Estratégica (SCA,
  Friend e Hickling), trabalhada em paralelo ao teste final do Guia SSM.
- Spec escrita em `02-guia-sca/spec.md` (aguardando aprovação final).

**Decisões**
- Guia completo dos 4 modos (Moldar, Desenhar, Comparar, Escolher) com
  relatório em PDF, mas com **navegação livre** (abas sem bloqueio),
  porque o método é cíclico; pacote de compromissos pode ser montado a
  qualquer momento; relatório mostra o estado atual.
- 11h53: exemplo fictício = coleta seletiva em Vila Serena; foco com no
  máximo 4 áreas (recomendação dos autores); comparação em escala verbal
  de 5 pontos.
- 12h04: amigável para leigos desde o início (modos com nome comum e
  pergunta-guia, passos numerados, selo com termo técnico, "Como fazer, na
  prática", "Saiba mais", não poluir a tela) e indicação do texto-base:
  Luckman (1967, artigo original da AIDA, DOI 10.1057/jors.1967.68),
  Friend e Jessop (1969), Friend e Hickling (1987).
- Etapas: A (estrutura + modos 1 e 2/AIDA), B (modo 3 + incertezas),
  C (modo 4 + relatório completo + registro).

- 12:07: spec aprovada; `plano.md` e `tarefas.md` escritos.
- 12:09: professor decidiu parar aqui e retomar depois.

**Falta**
- Etapa A (tarefas 1–10 de `02-guia-sca/tarefas.md`), em outra sessão.

## Sessão 5 — 29/11/2026 (domingo, 12h09–) — 03 · Guia CSH

**Feito**
- Discussão de candidatos de PO soft: VFT (Keeney), mapa cognitivo
  (SODA/JOURNEY), Teoria do Drama (Howard, Bennett, Bryant), Heurística
  Crítica de Sistemas (CSH, Ulrich) e Análise Morfológica (Zwicky/Ritchey).
- Professor escolheu a **CSH**. Spec em `03-guia-csh/spec.md`, revista às
  12h17 para alinhamento estrito a Ulrich e Reynolds (2010), conferido no
  texto dos autores: 12 perguntas na sequência-padrão (fig. 6.3); "deveria
  ser" antes de "é" (p. 258); comparação só "coincidem / não coincidem"
  (p. 264), sem escala; os 4 usos do quadro 6.5 (mapeamento ideal,
  avaliação, reenquadramento, contestação) definem o passo final.
- 12h21: spec aprovada; `plano.md` e `tarefas.md` escritos.
- **Etapa A** (tarefas 1–10): Início com faixa de autoria, "Como você quer
  começar?", figura dos 4 grupos e cartão com o **ARTIGO ORIGINAL** (Ulrich,
  1987, EJOR, DOI 10.1016/0377-2217(87)90036-1) em destaque; passos 1–3;
  glossário; relatório parcial; exemplo de Enseada Azul. 54/54 testes.
- **Etapa B** (tarefas 11–17): passo 4 (coincidem / não coincidem, questão
  em aberto, mapa das fronteiras em SVG com cor e símbolo, resumo por grupo,
  tabela "Entre pontos de vista" com marcação "divergem?"); passo 5
  conforme o uso (síntese da visão; "rever o é?"; recorte alternativo;
  argumento de contestação com "Usar modelo de frase"); relatório completo
  em 8 capítulos; exemplo completo; README com "Privacidade"; `/registro`
  com descrição técnica, `gerar-hash.sh` e hashes SHA-512. Versão 1.0.
  Testes: **100/100** (Etapa A 54 + Etapa B 46).
- 12h51: tudo enviado ao GitHub a pedido do professor; hashes recalculados
  com a pasta completa (spec, plano e tarefas incluídos).

**Decisões**
- Perspectivas: de 1 a 3, o usuário decide.
- Ordem dos modos: a de Ulrich ("deveria ser" primeiro).
- Exemplo fictício: ampliação do porto de Enseada Azul (uso "avaliação",
  perspectivas do porto e da colônia de pescadores).
- Escala da diferença: não há escala no método; fica "coincidem / não
  coincidem" com a questão de fronteira em aberto descrita.
- Princípio: nenhuma etapa sem respaldo no texto dos autores.
- Em vez de reproduzir o texto em inglês das 12 perguntas (direitos
  autorais), o "Saiba mais" mostra uma tradução fiel feita para a ferramenta
  + o termo original de Ulrich; o relatório avisa que as traduções são da
  ferramenta.
- 12h38: o texto cinza de exemplo dentro dos campos (placeholder) fica como
  está.
- Comparação entre pontos de vista marcada pelo grupo, não pela ferramenta.

**Falta**
- Professor testar a versão 1.0 no Chrome dele.
- Conferir DOI da 2ª ed. (2020) e volume/ano da revisão de Hutcheson et al.
- Com o NIT: titularidade, criadores e códigos do INPI.
- Etapa A da SCA continua pendente.
- VFT e Teoria do Drama ficam na fila de PO soft.

## Sessão 6: 10/12/2026, padrões para todas as ferramentas

**Feito**
- Guia SSM 2.2: tela inicial enxuta (boas-vindas, título do estudo e
  "Começar"; o resto fechado), "Explicação mais detalhada" nos 7 estágios
  e nenhum travessão. Testes: 130/130 (teste atualizado para os novos
  títulos com dois-pontos).
- Guia CSH 1.1: os mesmos três ajustes. Sem frase de efeito no cabeçalho;
  "O que é a CSH?", "Como usar", "Autores e textos originais" e "Glossário"
  fechados; nos 5 passos, "O que é esta etapa?" e "Explicação mais
  detalhada" (para que serve, como fazer, ponto próprio e cuidado, com base
  em Ulrich 1983/1987 e Ulrich e Reynolds 2010); travessões trocados por
  vírgula, parênteses, dois-pontos ou "-" nas células vazias.
  Testes: 106/106 (Etapa A 60, com 6 novos; Etapa B 46).
- Guia SCA: spec, plano e tarefas atualizados com os padrões (sem app).
- `PADROES.md`: os padrões como regra para todas as próximas ferramentas.
- A branch `guia-csh` foi levada para a `main`.

## Sessão 6 (continuação): relatório também em Word

**Feito**
- Pedido do professor: os usuários acadêmicos copiam partes do relatório
  para artigos, então o PDF sozinho não basta. Decisão: manter o PDF e
  acrescentar o botão "Baixar em Word (.docx)".
- Gerador de Word próprio, sem bibliotecas externas e sem internet
  (`_comum/gerador-word.js`, embutido nos dois guias): Título 1 e 2,
  tabelas de verdade, figuras em PNG, legendas, A4 com margens da ABNT,
  número de página.
- Guia SSM 2.3 (140/140 testes) e Guia CSH 1.2 (60 + 53 testes).
- Testado com o caso da cooperativa de castanha de caju (SSM) e com o
  exemplo do porto (CSH), abrindo o .docx no LibreOffice.
- `PADROES.md` (item 4) e spec do SCA atualizados.
- Hashes do INPI não refeitos (só no final).

## Sessão 7: Guia SCA 1.0

**Feito**
- Pedido do professor: "faça o app do SCA". As etapas A, B e C da spec
  foram feitas de uma vez (versão 1.0), seguindo o `PADROES.md`.
- Os 4 modos em abas livres, com bolinha de situação; mapa das decisões
  desenhado sozinho; sugestão de foco (urgente +2, importante +2, +1 por
  ligação); caminhos possíveis montados pela ferramenta (AIDA), com
  "talvez" marcado com "?" e aviso quando não sobra nenhum caminho;
  avaliação em 5 palavras sem pesos nem soma; frente a frente; incertezas
  UE, UV e UR com sugestão por tipo; pacote de compromissos em 4 colunas,
  com botão que traz as incertezas do modo 3.
- Apagar algo usado em outro modo mostra o que será afetado e pede
  confirmação.
- Relatório em PDF e Word (mesmo gerador do SSM e do CSH), com 2 figuras
  (ciclo dos 4 modos e grafo de decisão) e capítulos dos modos começando
  em página nova.
- Testes: `teste_sca.py` (115/115) e `teste_ponta_a_ponta.py` (15/15, caso
  novo da cooperativa de castanha de caju digitado do zero).
- Referências conferidas (Luckman 1967 com DOI; capítulo de Friend 2001,
  p. 115-149).
- Hashes do INPI não gerados (só no final).

**Decisões tomadas na implementação (podem ser revistas)**
- Incompatibilidades só valem entre perguntas ligadas, como na AIDA.
- Responsável e prazo ficam por linha do pacote (pergunta), não por item.
- O pacote mostra as perguntas do foco, depois as outras e uma linha
  "Geral".
- Com mais de 5.000 combinações a ferramenta pede para reduzir o foco.
- **21/12/2026:** o professor reviu as quatro escolhas acima e decidiu
  manter todas.

## Sessão 8: 10/12/2026, spec do Guia VFT

**Feito**
- Pedido do professor: "fazer o do VFT nesses mesmos moldes", começando
  pelas specs. Pasta `04-guia-vft/` com `spec.md`, `plano.md` e `tarefas.md`,
  no modelo do Guia SCA e seguindo o `PADROES.md`.
- Base: Keeney (1992), com Keeney e Raiffa (1976), Keeney (1994, 1996),
  Keeney e Gregory (2005) e Bond, Carlson e Keeney (2008).
- 7 etapas em abas livres: contexto de decisão, valores (as dez perguntas
  de Keeney), fins e meios (teste do por quê), hierarquia e rede,
  atributos, criar alternativas (e oportunidades de decisão) e tabela de
  consequências.

**Decidido:** etapa 7 sem pesos na v1 (pesos ficam para a v2).

**Em aberto**
- Exemplo fictício (proposta: evasão na Faculdade Serra Azul).

## Sessão 9: 10/12/2026, Guia VFT 1.0

**Feito**
- Pedido do professor (spec aprovada, com o exemplo da evasão): "consegue
  construir a versão?". As etapas A, B e C foram feitas de uma vez
  (versão 1.0), seguindo o `PADROES.md`.
- As 7 etapas em abas livres: contexto de decisão (problema ou
  oportunidade), valores com as dez perguntas de Keeney, teste do por quê
  (com bloqueio de ligações em círculo), hierarquia e rede meios-fins
  desenhadas pela ferramenta, atributos (natural, construído, indireto),
  criação e combinação de alternativas, oportunidades de decisão e tabela
  de consequências em palavras, sem pesos.
- Relatório em PDF e Word (3 figuras, tabelas de verdade), exemplo da
  Faculdade Serra Azul (fictícia).
- Testes: `teste_vft.py` (89/89) e `teste_ponta_a_ponta.py` com um caso
  novo, a cooperativa Caju Forte (18/18). O Word abre no LibreOffice.

**Decisões de implementação a confirmar com o professor**
- Na etapa 4, cada fim escolhe numa lista qual objetivo ele detalha (em
  vez de botões "subir/descer nível").
- A tabela de consequências usa só os fins da ponta da hierarquia.
- Ao marcar um objetivo como fim, as ligações dele como meio são desfeitas.

**Em aberto**
- `registro/` para o INPI, só no final do projeto.

## Sessão 10: 11/12/2026, spec do Guia Drama Theory

**Feito**
- Pedido do professor: fazer em seguida a Drama Theory (escolhida entre
  SODA, Robustness Analysis, VSM e SAST), começando pela spec. Pasta
  `05-guia-drama/` com `spec.md`, `plano.md` e `tarefas.md`, no modelo do
  Guia VFT e seguindo o `PADROES.md`.
- Base: Bennett, Bryant e Howard (2001, capítulo em Rosenhead e Mingers),
  Howard (1971, 1994, 1999), Howard, Bennett, Bryant e Bradley (1993) e
  Bryant (2003, 2016).
- 7 etapas em abas livres: confronto e momento da verdade, personagens,
  opções, posições e futuro ameaçado, preferências e dúvidas, os seis
  dilemas (sugeridos pela ferramenta e confirmados pelo grupo) e saídas,
  com novas cenas e comparação entre elas.

**Decidido:** exemplo fictício da ameaça de greve na Calçados Passo
  Firme.

**Em aberto**
- Nada: spec aprovada pelo professor com até 3 cenas e o nome
  "Guia Drama Theory".

## Sessão 11: 11/12/2026, Guia Drama Theory 1.0

**Feito**
- Pedido do professor (spec aprovada): "Pode criar o app?". As etapas A, B
  e C foram feitas de uma vez (versão 1.0), seguindo o `PADROES.md`.
- 7 etapas em abas livres: confronto e momento da verdade, personagens,
  opções (quadro de opções), posições e futuro ameaçado (com rascunho e
  aviso de acordo ou confronto), preferências (ordem com empate) e dúvidas
  (não quer / não consegue), os seis dilemas sugeridos por regras e
  confirmados pelo grupo (com mapa e teorema fundamental) e saídas típicas,
  emoção, racionalização, até 3 cenas com comparação, plano de ação.
- Relatório em PDF e Word (quadros de opções como tabelas de verdade),
  exemplo fictício da greve na Calçados Passo Firme (2 cenas).
- Testes: `teste_drama.py` (84/84) e `teste_ponta_a_ponta.py` com um caso
  novo, coleta seletiva em Vila Nova (13/13). O Word abre no LibreOffice.
- Referências conferidas: capítulo de Bennett, Bryant e Howard (2001,
  p. 225-248), Manifesto (1993) e Howard (1994, partes 1 e 2) com DOI.

**Decisões de implementação** (confirmadas pelo professor em 21/12/2026: manter as quatro)
- Persuasão, rejeição e posicionamento só são conferidos quando as posições
  dos dois personagens se chocam (sem isso, apareceriam dilemas falsos
  quando todos já concordam).
- Rejeição também aparece no empate ("A pode preferir"), como na obra.
- As dúvidas são perguntadas só onde importam: sobre o que cada um propõe
  ao outro e sobre as ameaças que o contrariam.
- Na comparação, os quadros das cenas ficam um embaixo do outro (lado a
  lado ficavam apertados demais).

**Em aberto**
- `registro/` para o INPI, só no final do projeto.

## Sessão 12: 21/12/2026, revisão das escolhas do Guia VFT

**Decisões do professor**
- Etapa 4: fica a lista para dizer qual objetivo cada fim detalha.
- Etapa 3: fica como está (as ligações de um meio que vira fim são
  desfeitas, com aviso).
- Etapa 7: a tabela de consequências passa a ter **também os objetivos de
  cima** da hierarquia.

**Feito (versão 1.1)**
- Na etapa 7 e no relatório, os objetivos de cima aparecem na ordem da
  hierarquia, com fundo cinza e a marca "resume F6, F7", e recebem uma
  avaliação geral. Um texto explica que essa linha não deve ser somada com
  as de baixo. A etapa 7 só fica verde quando eles também são avaliados.
- Exemplo da Serra Azul com a avaliação de "Aumentar a qualidade da
  formação" para as 4 alternativas.
- Testes: `teste_vft.py` (92/92) e `teste_ponta_a_ponta.py` (18/18).

## Sessão 13: 21/12/2026, spec do Guia SODA

**Feito**
- Pedido do professor: spec da SODA (Eden e Ackermann), nos mesmos moldes
  dos outros guias. Escrita em `06-guia-soda/spec.md`.
- 7 etapas em abas livres: questão e participantes, ideias com contraste,
  ligações (mapa desenhado sozinho), juntar as visões, papéis (objetivos,
  questões estratégicas e opções), análise do mapa e acordo.
- Referências principais conferidas (ano, páginas e DOI).

**Em aberto**
- Professor aprovar a spec (o exemplo já foi escolhido por ele: filas e
  faltas no posto de saúde).
- Etapa 6 conferida com o artigo completo de Eden (2004), enviado pelo
  professor (o PDF é pago e não entra no repositório). Os pesos 1, 1/2, 1/3
  estavam certos; a conta agora segue até o fim do mapa.
- Plano e tarefas só depois da aprovação.

## Sessão 14: 21/12/2026, Guia SODA versão 1.0

**Decisão do professor**
- Spec aprovada: "Aprovado. Pode construir".

**Feito**
- `06-guia-soda/`: plano, tarefas, `index.html` (7 etapas, mapa desenhado
  sozinho, análise, acordo, relatório em PDF e Word), README, relatório de
  exemplo e testes.
- Exemplo do Posto de Saúde Jardim das Acácias: 24 ideias, 31 ligações, três
  círculos viciosos e um dilema (marcar mais pacientes por turno).
- Testes: `teste_soda.py` (129/129) e `teste_ponta_a_ponta.py` (17/17), com
  um caso novo: falta de água num assentamento rural.
- `_comum/gerador-word.js` 1.1: uma figura pode pedir mais que 14 cm de
  altura (o mapa pede 17,5 cm). Só o Guia SODA usa. Os guias anteriores
  continuam com a 1.0 dentro deles, e nada muda no Word que geram.

**Escolhas de implementação, para o professor rever**
- Ao criar uma seta que só encurta um caminho que já existe, a ferramenta
  pergunta se ela diz algo novo.
- Arrastar uma caixa fixa a posição das outras. "Arrumar sozinho" volta ao
  desenho automático.
- Com mais de 40 ideias, o relatório traz também um mapa por tema.
- "Objetivos sem ação" é leitura própria da ferramenta, e isso está escrito
  na tela e no relatório.

**Em aberto**
- `registro/` para o INPI, só no final do projeto.

## Sessão 15: 21/12/2026, spec do Guia Robustness Analysis

**Feito**
- Pedido do professor: spec da Análise de Robustez (Rosenhead), sétimo guia.
  Escrita em `07-guia-robustness/spec.md`, nos moldes dos outros guias.
- 7 etapas em abas livres: decisão, primeiros passos, futuros, chegadas,
  notas, robustez e debilidade, compromisso.
- Base: textos abertos (Rosenhead, 2002; Namen, Bornstein e Rosenhead, 2010;
  tese de Rizakou, 1995). Os pagos não foram lidos, e a spec diz quais são.
- As contas do exemplo proposto foram conferidas por programa.

**Em aberto**
- Professor aprovar a spec (o exemplo já foi escolhido por ele: renovação
  da frota da Distribuidora Rota Clara).
- Plano e tarefas só depois da aprovação.

## Sessão 16: 21/12/2026, Guia Robustness Analysis versão 1.0

**Decisão do professor**
- Spec aprovada: "Gostei. Pode criar."

**Feito**
- `07-guia-robustness/`: plano, tarefas, `index.html` (7 etapas, desenho dos
  caminhos, robustez e debilidade, compromisso, relatório em PDF e Word),
  README, relatório de exemplo e testes.
- Exemplo da Distribuidora Rota Clara: 5 passos, 3 futuros e 8 chegadas. As
  contas do app são iguais às da tabela da spec.
- Testes: `teste_robustness.py` (107/107) e `teste_ponta_a_ponta.py` (15/15),
  com um caso novo: a água de uma cooperativa de frutas.

**Escolhas de implementação, para o professor rever**
- No quadro da etapa 4, as chegadas ficam nas linhas e os passos nas
  colunas, porque pode haver até 20 chegadas.
- O resultado aparece mesmo com respostas faltando, com um aviso de
  "resultado parcial".
- Na etapa 7, a ferramenta pede um cuidado para cada chegada ruim que o
  passo escolhido ainda permite.

**Em aberto**
- Conferir a etapa 6 com Wong e Rosenhead (2000), se o professor conseguir o
  PDF (é pago e não entra no repositório).
- `registro/` para o INPI, só no final do projeto.

## Sessão 17: 21/12/2026, tela inicial da suíte

**Decisão do professor**
- A versão 1 da suíte terá uma tela inicial com todos os guias, para que
  serve cada um e uma imagem de exemplo do resultado.

**Feito**
- `index.html` na raiz: um cartão por guia (sete hoje), com "Para que serve",
  "Use quando", a imagem (clique amplia), o botão "Abrir o guia" e o
  relatório de exemplo em PDF. "Como usar" e "Privacidade" ficam fechados.
- `inicio/`: imagens, programa que as gera e teste (`teste_inicio.py`, 51/51).
- `PADROES.md`, item 6: como incluir um guia novo.

**Em aberto**
- Guia SCA: no mapa das decisões com 5 perguntas, o círculo de cima sai um
  pouco cortado (aparece no exemplo, na tela e no relatório). Falta corrigir.
- Os guias ainda não têm um botão para voltar à tela inicial.

## Sessão 18: 21/12/2026, spec do Guia SAST

**Decisão do professor**
- A versão 1 da suíte terá mais seis guias. O SAST (Mason e Mitroff) é o
  primeiro.

**Feito**
- `08-guia-sast/spec.md`, nos moldes dos outros guias: 7 etapas em abas
  livres (questão, grupos, partes interessadas, pressupostos, avaliação,
  debate e síntese).
- Base: textos abertos (Leeuw, 2003; Chowdhury, 2021; página da Universidade
  de Cambridge; resumo de aula do capítulo de Flood e Jackson, 1991). O livro
  de 1981 e os artigos originais são pagos e não foram lidos.
- As regiões do mapa no exemplo proposto foram conferidas por programa.

**Em aberto**
- Professor aprovar a spec (o exemplo já foi escolhido por ele: garrafa
  retornável ou plástico reciclado, Sucos Boa Sombra).
- Plano e tarefas só depois da aprovação.

## Sessão 19: 21/12/2026, botão "Todos os guias" e mapa do Guia SCA

**Decisão do professor**
- Aprovou o visual da tela inicial, a correção do mapa do SCA e o botão para
  voltar à tela inicial em cada guia.

**Feito**
- Link "← Todos os guias" no alto dos sete guias. Guarda o estudo antes de
  sair e avisa se não conseguir guardar.
- Guia SCA: o mapa das decisões com 5 ou 6 perguntas ficou mais alto, e
  nenhum círculo sai cortado. Relatório de exemplo gerado de novo.
- Versões novas: SSM 2.4, SCA 1.1, CSH 1.3, VFT 1.2, Drama 1.1, SODA 1.1 e
  Robustness 1.1. Todos os testes passaram.
- `PADROES.md`, item 1: os próximos guias já nascem com o link.

Com isso, ficam resolvidos os dois pontos em aberto da tela inicial.

## Sessão 20: 21/12/2026, Guia SAST versão 1.0

**Decisão do professor**
- Aprovou a spec: "Pode começar a construir o sast".

**Feito**
- `08-guia-sast/index.html` com as 7 etapas, relatório em PDF e Word, exemplo
  da Sucos Boa Sombra e link "Todos os guias".
- Testes: 119 dos critérios de aceite e 16 de ponta a ponta, com um caso novo
  de três grupos (o lugar de uma feira livre, fictício). Todos passaram.
- Cartão e imagem na tela inicial (73 testes passaram).

**Escolhas feitas na construção, para o professor rever**
- Ao trocar de grupo nas etapas 3 a 5, aparece uma capa antes do trabalho do
  outro grupo, para ninguém ler sem querer.
- Os pressupostos críticos já vêm marcados para o debate. O grupo pode
  desmarcar ou incluir outros.
- Os pares sobre a mesma parte interessada são mostrados um a um. A resposta
  "nenhum dos dois" tira o par da lista.
- Pressuposto crítico sem acordo vai para "o que falta descobrir", mesmo que
  não tenha sido levado ao debate.

**Em aberto**
- Professor usar o guia e dizer o que mudar.
- Os textos originais são pagos e não foram lidos. O mais útil para conferir
  as etapas 4 a 6 é Mitroff, Emshoff e Kilmann (1979), DOI
  10.1287/mnsc.25.6.583.

## Sessão 21: 21/12/2026, spec do Guia VSM

**Decisão do professor**
- O VSM (Stafford Beer) é o segundo dos seis guias novos da versão 1.

**Feito**
- `09-guia-vsm/spec.md`, nos moldes dos outros guias: 7 etapas em abas
  livres, uma função do modelo por vez, com o desenho montado sozinho.
- O diagnóstico não tem nota. Cada função recebe uma palavra (falta, fraca,
  a esclarecer, funciona), e 15 sinais de alerta mostram de onde vieram.
- As situações e os sinais do exemplo proposto foram conferidos por programa.
- Base: textos abertos, listados na seção 6 da spec. Os livros de Beer são
  pagos e não foram lidos.

**Em aberto**
- Professor aprovar a spec e escolher o exemplo (proposta: rede de padarias).
- Conferir com Beer (1984), DOI 10.1057/jors.1984.2, e Pérez Ríos (2010),
  DOI 10.1108/03684921011081150, se o professor conseguir os PDFs. São pagos
  e não entram no repositório.
- Plano e tarefas só depois da aprovação.

## Sessão 22: 22/12/2026, spec do Guia Enlace Causal

**Decisão do professor**
- Os diagramas de enlace causal (Sterman, Vennix) são o terceiro dos seis
  guias novos da versão 1.

**Feito**
- `10-guia-enlace/spec.md`, nos moldes dos outros guias: 7 etapas em abas
  livres, do problema até as ações.
- A ferramenta encontra os ciclos, diz se são de reforço ou de equilíbrio e
  aponta três padrões conhecidos. Não faz simulação nem previsão.
- Os 7 ciclos e os padrões do exemplo proposto foram conferidos por programa.
- Base: textos abertos, listados na seção 6 da spec. Os livros são pagos e
  não foram lidos.

**Em aberto**
- Professor aprovar a spec e escolher o exemplo (proposta: paradas de máquina
  numa fábrica de telhas).
- Conferir com Sterman (2000), caps. 4 e 5, e Vennix (1996), cap. 6, se o
  professor tiver os livros. Não entram no repositório.
- Plano e tarefas só depois da aprovação.

## Sessão 23: 22/12/2026, Guia VSM versão 1.0

**Decisão do professor**
- Aprovou a spec, com o exemplo da rede de padarias.

**Feito**
- `09-guia-vsm/index.html` com as 7 etapas, desenho do modelo, 15 sinais de
  alerta, relatório em PDF e Word e exemplo das Padarias Pão da Praça.
- Testes: 88 dos critérios de aceite e 14 de ponta a ponta, com um caso novo
  (uma biblioteca pública, fictícia). Todos passaram.
- Cartão e imagem na tela inicial (81 testes passaram).

**Escolhas feitas na construção, para o professor rever**
- Marcar "Ninguém faz" esconde as perguntas da função, mas guarda o que já
  estava escrito.
- Um sinal que deixa de aparecer não apaga a mudança escrita para ele. A
  ferramenta avisa e só descarta com confirmação.
- A conferência final é uma pergunta para cada mudança, e não uma só para
  todas.
- Mudar uma parte principal para apoio apaga as respostas dela, com aviso.

**Em aberto**
- Professor usar o guia e dizer o que mudar.
- Conferir com Beer (1984) completo e Pérez Ríos (2010), se o professor
  conseguir os PDFs.

## Sessão 24: 22/12/2026, spec do Guia IBIS

**Decisão do professor**
- O IBIS / mapeamento de diálogo (Kunz e Rittel, Conklin) é o quarto dos seis
  guias novos da versão 1.

**Feito**
- `11-guia-ibis/spec.md`, nos moldes dos outros guias: 7 etapas em abas
  livres, da pergunta de partida até o que fica em aberto.
- O mapa se desenha sozinho, e há um modo reunião para anotar enquanto as
  pessoas falam. A ferramenta não dá nota nem conta argumentos.
- Oito sinais (C1 a C8) mostram os buracos da conversa. As ligações e os
  sinais do exemplo proposto foram conferidos por programa.
- Base: textos abertos de Conklin e outros, listados na seção 6 da spec.

**Em aberto**
- Professor aprovar a spec e escolher o exemplo (proposta: uso de IA nos
  trabalhos dos alunos).
- Conferir com Kunz e Rittel (1970), que é gratuito, mas é uma imagem
  digitalizada que não pôde ser lida daqui, e com Conklin (2006), caps. 6 e
  9, que é pago e não entra no repositório.
- Plano e tarefas só depois da aprovação.

## Sessão 25: 22/12/2026, Guia Enlace Causal versão 1.0

**Decisão do professor**
- Aprovou a spec, com o exemplo da fábrica de telhas.

**Feito**
- `10-guia-enlace/index.html` com as 7 etapas, diagrama com setas curvas que
  se desenha sozinho, ciclos com história e nome, três padrões, efeitos das
  ações, relatório em PDF e Word e exemplo da Telhas Serra do Sol.
- Testes: 124 dos critérios de aceite e 17 de ponta a ponta, com um caso novo
  (uma horta comunitária, fictícia). Todos passaram.
- Cartão e imagem na tela inicial.

**Escolhas feitas na construção, para o professor rever**
- O fator central nunca pode ser deixado "de fora por enquanto".
- Quando um ciclo com nome deixa de existir, a ferramenta avisa e guarda o que
  foi escrito. Se a seta voltar, o nome volta. Só se perde com "Descartar".
- Dá para virar o desenho da linha de cabeça para baixo, para o que está
  caindo.
- Um ciclo escolhido como alvo de uma ação não gera a lista de efeitos. A
  ferramenta pede a seta ou o fator em que a ação mexe.
- O relatório tem um capítulo só para os limites do método.

**Em aberto**
- Professor usar o guia e dizer o que mudar.
- Conferir com Sterman (2000), caps. 4 e 5, e Vennix (1996), cap. 6, se o
  professor tiver os livros. Não entram no repositório.

## Sessão 26: 22/12/2026, Guia IBIS versão 1.0

**Decisão do professor**
- Aprovou a spec, com o exemplo do uso de IA nos trabalhos dos alunos.

**Feito**
- `11-guia-ibis/index.html` com as 7 etapas sobre um só mapa, modo reunião com
  atalhos de teclado, oito sinais, registro da decisão, relatório em PDF e
  Word e exemplo completo.
- Testes: 133 dos critérios de aceite e 16 de ponta a ponta, com um caso novo
  (o terreno vazio de um bairro, fictício). Todos passaram.
- Cartão e imagem na tela inicial.

**Escolhas feitas na construção, para o professor rever**
- A ferramenta não registra quem falou, não vota e não conta argumentos.
- Um grupo pode escolher mais de uma resposta para a mesma pergunta.
- O que está no ramo de uma pergunta que "deixou de importar" não gera sinal.
- Um sinal dispensado volta se a peça mudar de situação.
- O limite é de 150 peças por mapa.
- No relatório, o mapa aparece como visão geral e depois ramo por ramo.

**Em aberto**
- Professor usar o guia e dizer o que mudar.
- Conferir com Kunz e Rittel (1970), gratuito, e com Conklin (2006), caps. 6 e
  9, se o professor tiver os textos. O livro não entra no repositório.

## Sessão 27: 22/12/2026, Guia Análise Morfológica versão 1.0

**Decisão do professor**
- Aprovou a spec, com o exemplo da moradia para estudantes.

**Feito**
- `12-guia-morfologica/index.html` com as 7 etapas, conferência de pares em
  blocos, quadro interativo de "e se?", filtro do que não se quer, combinações
  com nome, relatório em PDF e Word e exemplo completo.
- Bloco "Qual a diferença para o Guia SCA?" no Início. Na tela inicial, o "Use
  quando" do SCA foi ajustado para deixar clara a diferença entre os dois.
- Testes: 130 dos critérios de aceite e 18 de ponta a ponta, com um caso novo
  (o comércio de rua em dez anos, fictício). Todos passaram.
- Cartão e imagem na tela inicial.

**Escolhas feitas na construção, para o professor rever**
- Só o X elimina. Par com ressalva, em discussão ou em branco não elimina.
- O que é só indesejado fica fora da conferência dos pares, com botão próprio.
- Os limites são 8 partes, 7 formas por parte e 100 mil combinações.
- A lista completa das combinações só entra no relatório até 60.
- O exemplo abre a etapa 5 já com "em até 6 meses" fixo no quadro.

**Em aberto**
- Professor usar o guia e dizer o que mudar.
- Conferir com Ritchey (2006), se o professor tiver acesso ao artigo. Os livros
  de Zwicky (1969) e Ritchey (2011) são pagos e não entram no repositório.

## Sessão 28: 22/12/2026, Guia Planejamento Interativo versão 1.0

**Decisão do professor**
- Aprovou a spec, com o exemplo da cooperativa de leite.

**Feito**
- `13-guia-interativo/index.html` com as 7 etapas, projeções com limite de
  perigo, desenho idealizado com versões, quadro do caminho, conta de prazos de
  trás para frente, escada de volta, recursos por período, diário do plano,
  relatório em PDF e Word e exemplo completo.
- Bloco "Qual a diferença para os outros guias?" no Início.
- Testes: 137 dos critérios de aceite e 18 de ponta a ponta, com um caso novo
  (o mercado público de uma cidade pequena, fictício). Todos passaram.
- Cartão e imagem na tela inicial. Com este, a versão 1 da suíte tem os 13
  guias.

**Escolhas feitas na construção, para o professor rever**
- Ackoff propõe planejar de trás para frente, mas não dá uma fórmula. A conta
  de datas vem do método do caminho crítico (CPM), e o guia avisa isso.
- A projeção é simples: a mesma mudança todo ano, em valor ou em porcentagem.
- A conta de recursos não tem juros nem inflação, e a sobra de um ano não passa
  sozinha para o seguinte.
- Só os meios marcados como "escolhido" entram na conta. Os outros ficam no
  relatório, com o motivo.
- "Aqui não vão deixar" não reprova uma peça do desenho.
- O diário vazio não conta como pendência.

**Em aberto**
- Professor usar o guia e dizer o que mudar.
- Conferir com Ackoff (1981), se o professor tiver o livro. Ele é pago e não
  entra no repositório.

## Sessão 29: 25/12/2026, versão 1.0 da suíte completa

**Pedido do professor**
- Criar a versão completa, com a tela inicial que ele já aprovou.

**Feito**
- Pacote para baixar e usar sem internet (`baixar/ferramentas-sabaticas.zip`),
  montado por `inicio/montar_pacote.py`. O link fica na tela inicial, dentro de
  "Como usar". O visual da tela inicial não mudou.
- Conferência dos 13 guias com um teste novo, `inicio/testes/teste_padrao.py`.
- Ajustes de padrão: no SSM, "O que é esta etapa?" (antes "este estágio"),
  botão e página do Glossário como nos outros guias; no CSH, dois-pontos nos
  títulos dos passos e a explicação do passo 5 também antes de escolher o uso.
- Telas que passavam da largura do celular (e uma do SODA no tablet) foram
  corrigidas em 9 guias: SSM, SCA, CSH, VFT, Drama, SODA, Robustness, SAST e
  Enlace. O conteúdo e o método não mudaram.

**Escolhas para o professor rever**
- O pacote para baixar não foi pedido com essas palavras. Se não for útil,
  basta apagar a pasta `baixar/` e o link.

**Em aberto**
- Professor usar os guias novos e dizer o que mudar.
- Registro no INPI, só no final do projeto.
