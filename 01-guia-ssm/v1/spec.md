# Spec — Assistente SSM: CATWOE e Definição-Raiz

Versão: 1.0 — APROVADA em 28/11/2026 (frase-modelo aprovada; 3E opcionais;
exemplo do restaurante universitário fictício; pedido de bastante
explicação para usuários leigos)
Data: 28/11/2026

## 1. Objetivo
Apoiar a etapa de formulação de definições-raiz da Soft Systems
Methodology (SSM, Checkland), permitindo construir e comparar várias
definições-raiz, uma para cada visão de mundo, a partir do CATWOE e
da fórmula PQR.

## 2. Para quem
- Professores e alunos de PO soft / métodos de estruturação de problemas.
- Pesquisadores que aplicam SSM em estudos de caso.
- Facilitadores de oficinas com grupos de atores.

## 3. O que a ferramenta faz (v1)
1. **Situação-problema**: título e descrição curta.
2. **Várias perspectivas** (sem limite fixo), cada uma com um nome
   (ex.: "Visão do produtor", "Visão do órgão ambiental").
3. Para cada perspectiva, os campos:
   - **PQR**: P — o que fazer; Q — como (por meio de quê); R — para quê.
   - **CATWOE**:
     - C — Clientes (beneficiários ou vítimas da transformação)
     - A — Atores (quem executa as atividades)
     - T — Transformação, em dois campos: *entrada* → *saída*
     - W — Visão de mundo (o que dá sentido à transformação)
     - O — Proprietários (quem pode encerrar ou alterar o sistema)
     - E — Restrições do ambiente (o que o sistema toma como dado)
   - **Critérios 3E** (opcionais): eficácia, eficiência, efetividade.
4. **Definição-raiz gerada automaticamente** a partir dos campos, num
   modelo de frase em português, por exemplo:
   "Um sistema, de propriedade de [O] e operado por [A], para [P],
   por meio de [Q], a fim de [R], transformando [entrada] em [saída],
   em benefício de [C], com base na visão de que [W], considerando
   as restrições de [E]."
   O usuário pode editar o texto final livremente.
5. **Explicações para leigos** (requisito reforçado na aprovação):
   - Painel inicial "O que é a SSM?" com explicação curta do método,
     do que é uma definição-raiz e de onde esta etapa se encaixa.
   - Passo a passo numerado na tela (1. Situação, 2. Perspectivas,
     3. Preencher, 4. Comparar).
   - Em cada campo: uma pergunta-guia, uma explicação simples, um
     exemplo e o erro mais comum.
   - A definição-raiz gerada mostra, em cores, qual trecho veio de
     qual elemento (legenda).
   - Glossário dos termos no fim da página.
6. **Avisos didáticos**: campos vazios; transformação sem entrada ou sem
   saída; perspectiva sem W.
7. **Comparação lado a lado**: tabela com as perspectivas nas colunas e
   os elementos do CATWOE nas linhas, mais as definições-raiz.
8. Salvar o trabalho em arquivo no computador do usuário e reabrir depois.
9. Imprimir ou gerar PDF pela impressão do navegador.
10. Botão "Carregar exemplo" com uma situação fictícia (restaurante
    universitário de uma universidade fictícia, com 3 perspectivas).

## 4. Fora do escopo (anotado para a v2)
- Rich picture (figura rica).
- Modelo conceitual (atividades e dependências).
- Comparação modelo conceitual × mundo real.
- Exportação para planilha ou texto.
- Versão em outros idiomas.

## 5. Critérios de aceite
- [ ] Abre com duplo clique, sem internet e sem instalar nada.
- [ ] É possível criar, renomear e excluir perspectivas.
- [ ] Ao preencher os campos, a definição-raiz aparece e se atualiza na hora.
- [ ] A definição-raiz editada à mão não é apagada sem aviso.
- [ ] Os avisos aparecem quando T não tem entrada ou saída, e quando W está vazio.
- [ ] A tabela de comparação mostra todas as perspectivas lado a lado.
- [ ] Um arquivo salvo e reaberto mostra exatamente o mesmo conteúdo.
- [ ] A impressão gera páginas legíveis.
- [ ] Toda a interface está em português.

## 6. Privacidade (LGPD)
- Não coleta, não envia e não armazena dados pessoais.
- Todo o processamento acontece no navegador do usuário.
- Sem rastreadores, analytics ou bibliotecas externas.
- O arquivo salvo fica apenas no computador do usuário.
- Os campos são texto livre: o README orienta a descrever atores por
  papel ou grupo ("produtores", "secretaria"), não por nome de pessoas.
- O exemplo usa somente dados fictícios.
