# Ferramentas Sabáticas

Pequenas ferramentas para Engenharia de Produção (MCDA, logística, gestão
de projetos, sustentabilidade e PO soft), desenvolvidas aos sábados com
Spec Driven Development (spec → plano → tarefas → código → entrega).

Cada ferramenta é um único arquivo `index.html`: roda no navegador, sem
servidor, sem login, sem banco de dados e sem enviar dados para fora.

**Para usar:** abra
https://thomasgoncalo-cmyk.github.io/Ferramentas-Sab-ticas/ e escolha o guia.
A tela inicial diz para que serve cada um e mostra um exemplo do resultado.
Para usar sem internet, baixe o pacote
[`baixar/ferramentas-sabaticas.zip`](baixar/ferramentas-sabaticas.zip), extraia
a pasta e abra o `index.html` com dois cliques.

**Versão da suíte:** 1.0 (25/12/2026), com 13 guias e a tela inicial.

## Ferramentas
| Pasta | Ferramenta | Situação |
|---|---|---|
| `01-guia-ssm/` | Guia SSM: Soft Systems Methodology (7 estágios + relatório em PDF e Word) | Versão 2.5 pronta |
| `02-guia-sca/` | Guia SCA: Abordagem da Escolha Estratégica (Friend e Hickling; 4 modos + relatório em PDF e Word) | Versão 1.2 pronta (116 + 15 testes) |
| `03-guia-csh/` | Guia CSH: Heurística Crítica de Sistemas (Ulrich; 5 passos + relatório em PDF e Word) | Versão 1.4 pronta (113 testes) |
| `04-guia-vft/` | Guia VFT: Pensamento Focado em Valores (Keeney; 7 etapas + relatório em PDF e Word) | Versão 1.3 pronta (92 + 18 testes) |
| `05-guia-drama/` | Guia Drama Theory: Teoria do Drama e Análise de Confrontos (Howard e Bryant; 7 etapas + relatório em PDF e Word) | Versão 1.2 pronta (84 + 13 testes) |
| `06-guia-soda/` | Guia SODA: mapas cognitivos (Eden e Ackermann; 7 etapas + relatório em PDF e Word) | Versão 1.2 pronta (129 + 17 testes) |
| `07-guia-robustness/` | Guia Robustness Analysis: Análise de Robustez (Rosenhead; 7 etapas + relatório em PDF e Word) | Versão 1.2 pronta (107 + 15 testes) |
| `08-guia-sast/` | Guia SAST: Levantamento e Teste de Pressupostos Estratégicos (Mason e Mitroff; 7 etapas + relatório em PDF e Word) | Versão 1.1 pronta (119 + 16 testes) |
| `09-guia-vsm/` | Guia VSM: Modelo do Sistema Viável (Beer; 7 etapas + relatório em PDF e Word) | Versão 1.0 pronta (88 + 14 testes) |
| `10-guia-enlace/` | Guia Enlace Causal: diagramas da dinâmica de sistemas (Sterman e Vennix; 7 etapas + relatório em PDF e Word) | Versão 1.1 pronta (124 + 17 testes) |
| `11-guia-ibis/` | Guia IBIS: mapa de questões e mapeamento de diálogo (Kunz, Rittel e Conklin; 7 etapas + relatório em PDF e Word) | Versão 1.0 pronta (133 + 16 testes) |
| `12-guia-morfologica/` | Guia Análise Morfológica: combinações possíveis (Zwicky e Ritchey; 7 etapas + relatório em PDF e Word) | Versão 1.0 pronta (130 + 18 testes) |
| `13-guia-interativo/` | Guia Planejamento Interativo: do desenho até hoje (Ackoff; 7 etapas + relatório em PDF e Word) | Versão 1.0 pronta (137 + 18 testes) |

A tela inicial é o `index.html` da raiz, com as imagens e o teste em `inicio/`.
Para incluir um guia novo nela, siga o item 6 do `PADROES.md`.
Cada guia fica na própria pasta e pode ser mudado sozinho. Depois de qualquer
mudança, siga o item 7 do `PADROES.md` para atualizar o pacote de baixar.

## Ideias na fila
- `_ideias/matriz-de-riscos/`: Matriz de riscos (spec pronta)

## Padrões para todas as ferramentas
Valem para as ferramentas atuais e para as próximas. Detalhes em
`PADROES.md`.
- Tela inicial enxuta: boas-vindas curtas, título do estudo e botão
  "Começar". Textos longos ficam fechados e abrem com um clique.
- Em cada etapa: caixa curta "O que é esta etapa?" e, embaixo, o link
  "Explicação mais detalhada" (fechado).
- Nenhum travessão nos textos.

## Histórico
Ver `DIARIO.md`.

## Privacidade
Nenhuma ferramenta coleta ou envia dados. Todo o processamento acontece no
navegador do usuário. Detalhes no README de cada ferramenta.
