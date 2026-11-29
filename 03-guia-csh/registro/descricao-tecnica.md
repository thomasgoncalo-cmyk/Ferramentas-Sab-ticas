# Material para o pedido de registro no INPI — Guia CSH

> Rascunho preparado em 29/11/2026. **Confirmar com o NIT da UFERSA**:
> titularidade, criadores e os códigos oficiais de campo de aplicação e
> tipo de programa (tabela do INPI).

## Identificação
- **Título do programa:** Guia CSH — Heurística Crítica de Sistemas
- **Versão:** 1.0
- **Data de criação:** 29/11/2026 (spec aprovada às 12h21; versão 1.0
  concluída no mesmo dia — ver `DIARIO.md`)
- **Criador(es):** [preencher com o NIT]
- **Titular:** [a confirmar com o NIT da UFERSA]

## Linguagem
HTML; CSS; JAVA SCRIPT (no formato usado nas publicações do INPI).
Um único arquivo (`index.html`), sem bibliotecas externas, sem servidor e
sem banco de dados.

## Campo de aplicação (descrição)
Administração, engenharia de produção e políticas públicas — estruturação
de problemas complexos, avaliação crítica de projetos e políticas, análise
de partes interessadas e de impactos sociais; ensino e pesquisa em métodos
de pesquisa operacional *soft* e pensamento sistêmico crítico.
**Código(s):** [escolher na tabela oficial do INPI com o NIT]

## Tipo de programa (descrição)
Aplicativo de apoio à decisão e à aprendizagem, executado no navegador.
**Código(s):** [escolher na tabela oficial do INPI com o NIT]

## Descrição técnica
O Guia CSH conduz o usuário pela Heurística Crítica de Sistemas (Ulrich,
1983; 1987), na forma prática de Ulrich e Reynolds (2010), e gera um
relatório pronto para impressão em PDF:

1. **O que estamos olhando, e para quê:** sistema de referência; escolha
   entre os quatro usos do método (mapeamento ideal, avaliação,
   reenquadramento, contestação); de 1 a 3 pontos de vista.
2. **Como deveria ser:** as 12 perguntas de fronteira, em 4 grupos
   (motivação, poder, conhecimento, legitimidade), no modo normativo,
   respondido primeiro conforme a recomendação dos autores.
3. **Como é:** as mesmas perguntas no modo descritivo, com a resposta
   normativa exibida como referência; nome e obrigatoriedade do passo
   ajustados automaticamente ao uso escolhido.
4. **Os modos coincidem?:** comparação pergunta a pergunta (coincidem / não
   coincidem, sem escala), registro da questão de fronteira em aberto,
   **mapa das fronteiras gerado automaticamente** (SVG criado pelo próprio
   programa, com cor e símbolo por pergunta), resumo por grupo e tabela de
   divergências entre pontos de vista.
5. **Conforme o uso:** síntese da visão; decisão sobre rever os julgamentos
   descritivos; recorte alternativo; ou argumentos de contestação, com
   modelo de frase montado a partir das respostas.

Recursos gerais: perguntas em linguagem comum com o termo de Ulrich em
selo; exemplos práticos e explicações para leigos em cada pergunta;
avisos didáticos (grupo dos afetados vazio, confusão entre decisor e
testemunha, comparação desfeita quando um modo é apagado); indicador de
andamento por passo; guarda automática no armazenamento local do
navegador (sem envio pela internet); salvar e abrir arquivo `.csh.json`
com validação do conteúdo; exemplo fictício completo; relatório com capa,
sumário, capítulos com autoria do método, figuras e tabelas numeradas,
quadro de pendências, glossário e referências com links; interface em
português; compatível com navegadores a partir de 2017.

Privacidade (LGPD): nenhum dado pessoal é coletado ou enviado; todo o
processamento ocorre no navegador; o nome do autor nunca é guardado
automaticamente.

Verificação: 100 testes automáticos (`testes/teste_etapa_a.py`, 54;
`testes/teste_etapa_b.py`, 46), todos aprovados em 29/11/2026.

## Resumo digital (hash SHA-512) — valores de 29/11/2026
- **Código-fonte (`index.html`):**
  `099a5c5bc6a5665b96441863abff8fdef6021a2f9dee2f919beaab95f0e978b6dc5f830de6e2852d993c0a68cf1988282a37ff8ab8ee0fb97ca9f2a4ec133831`
- **Pasta `03-guia-csh/` inteira (exceto `registro/`):**
  `646b8bc99d43d2ed85c31e855d31e4bdc37435f068ac56be0ad0ed50d4d2aa5bfa5f279723ee01002fe02387bb29973780965ff514bf84faf78d3558c1919c13`

Lista completa em `hashes-2026-11-29.txt`. **Se qualquer arquivo mudar
depois desta data, rode de novo `sh registro/gerar-hash.sh` e use os
novos valores no pedido.**
