# Material para o pedido de registro no INPI — Guia SSM

> Rascunho preparado em 29/11/2026. **Confirmar com o NIT da UFERSA**:
> titularidade, criadores e os códigos oficiais de campo de aplicação e
> tipo de programa (tabela do INPI).

## Identificação
- **Título do programa:** Guia SSM — Soft Systems Methodology
- **Versão:** 2.0
- **Data de criação:** 28/11/2026 (primeira versão funcional; versão 2.0
  concluída em 29/11/2026 — ver `DIARIO.md` e histórico do repositório)
- **Criador(es):** [preencher com o NIT]
- **Titular:** [a confirmar com o NIT da UFERSA]

## Linguagem
HTML; CSS; JAVA SCRIPT (no formato usado nas publicações do INPI).
Um único arquivo (`index.html`), sem bibliotecas externas, sem servidor e
sem banco de dados.

## Campo de aplicação (descrição)
Administração e engenharia de produção — estruturação de problemas
complexos e gestão de mudanças organizacionais; ensino e pesquisa em
métodos de pesquisa operacional *soft*.
**Código(s):** [escolher na tabela oficial do INPI com o NIT]

## Tipo de programa (descrição)
Aplicativo de apoio à decisão e à aprendizagem, executado no navegador.
**Código(s):** [escolher na tabela oficial do INPI com o NIT]

## Descrição técnica
O Guia SSM conduz o usuário pelos sete estágios da Soft Systems
Methodology (Checkland, 1972; 1981; Checkland e Scholes, 1990) e gera um
relatório pronto para impressão em PDF:

1. Situação não estruturada: descrição, atores (por papel), preocupações,
   conflitos e fontes.
2. Situação expressa: envio da figura rica (imagem reduzida no próprio
   navegador) e análises da intervenção, do sistema social e do político.
3. Definições-raiz por perspectiva, montadas automaticamente a partir de
   perguntas em linguagem comum (PQR, CATWOE e 3E), com avisos de
   consistência e comparação entre perspectivas.
4. Modelos conceituais: atividades e dependências, subsistema de
   monitoramento e controle e **diagrama gerado automaticamente** (SVG
   criado pelo próprio programa: camadas por dependência, ordenação para
   reduzir cruzamentos e setas longas em curva); avisos didáticos
   (regra 7 ± 2, atividades soltas, dependência circular).
5. Comparação de cada atividade com o mundo real (questionamento
   ordenado) e lista automática de candidatas a mudança.
6. Mudanças avaliadas como sistemicamente desejáveis e culturalmente
   viáveis, com situação calculada (aprovada, em debate, descartada).
7. Plano de ação para as mudanças aprovadas.

Recursos gerais: indicador de andamento por estágio; guarda automática
no armazenamento local do navegador (sem envio pela internet); salvar e
abrir arquivo `.ssm.json`; exemplo fictício completo; relatório com capa,
sumário, capítulos, figuras e tabelas numeradas, quadro de pendências,
glossário e referências com links; interface em português; explicações
para leigos em todos os passos.

Privacidade (LGPD): nenhum dado pessoal é coletado ou enviado; todo o
processamento ocorre no navegador; o nome do autor nunca é guardado
automaticamente.

Verificação: 79 testes automáticos (`teste_automatico.py`), todos aprovados
em 29/11/2026.

## Resumo digital (hash SHA-512) — valores de 29/11/2026
- **Código-fonte (`index.html`):**
  `47a7f67b65b8ad3f27aa738e0d416cb4204e9c474a54a1534c340471d58aa8c7a39eeb7689a240d48a447a061e94f101cf4b0c157ac0b556a9fa052dbc229fef`
- **Pasta `01-guia-ssm/` inteira (exceto `registro/`):**
  `facbc0583866c562ee36efd9562e4ce9ef3d5641d416e3e058b4b46ac934ae441765fa04b9bedaf6af3afe688a0f4c5d3dc81f2f9e08e6e8f3f03049f8fb2d02`

Lista completa em `hashes-29-11-2026.txt`. **Se qualquer arquivo mudar
depois desta data, rode de novo `sh registro/gerar-hash.sh` e use os
novos valores no pedido.**
