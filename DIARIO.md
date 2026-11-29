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

**Falta**
- Enviar ao GitHub (acesso de escrita negado nesta sessão; alterações
  guardadas no Projeto).
- Etapa B — decidir: um modelo por definição-raiz basta? atividade de
  monitoramento criada automaticamente? Depois: plano, tarefas e código.
