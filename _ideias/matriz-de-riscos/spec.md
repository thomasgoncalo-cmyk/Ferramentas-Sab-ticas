# Spec — Matriz de Riscos (Probabilidade × Impacto)

Versão: 1.0 (rascunho para aprovação)
Data: 28/11/2026

## 1. Objetivo
Ajudar a identificar, classificar e priorizar os riscos de um projeto,
usando a matriz probabilidade × impacto e um mapa de calor.

## 2. Para quem
- Professores e alunos (ensino de gestão de projetos).
- Equipes que preparam projetos para editais de fomento e extensão.
- Gestores de projetos pequenos e médios.

## 3. O que a ferramenta faz (v1)
1. Cadastro de riscos com os campos:
   - Código (gerado automaticamente: R1, R2, ...)
   - Descrição do risco
   - Categoria (técnico, prazo, custo, pessoas, externo, outro)
   - Probabilidade (1 a 5)
   - Impacto (1 a 5)
   - Estratégia de resposta (evitar, mitigar, transferir, aceitar)
   - Ação de resposta (texto livre)
2. Cálculo automático do nível de risco = Probabilidade × Impacto (1 a 25).
3. Classificação por faixa:
   - Baixo: 1 a 4 (verde)
   - Moderado: 5 a 9 (amarelo)
   - Alto: 10 a 14 (laranja)
   - Crítico: 15 a 25 (vermelho)
4. Mapa de calor 5×5 com os códigos dos riscos dentro de cada célula.
5. Tabela de riscos ordenada do mais grave para o menos grave.
6. Editar e excluir riscos.
7. Salvar o trabalho em um arquivo no computador do usuário e reabrir
   depois (o navegador não guarda nada sozinho).
8. Imprimir ou gerar PDF pela função de impressão do navegador.
9. Botão "Carregar exemplo" com um projeto fictício.

## 4. Fora do escopo (anotado para a v2)
- Risco residual (nível depois da ação de resposta).
- Campo "responsável" (exigiria cuidado extra com nomes de pessoas).
- Riscos positivos (oportunidades).
- Escalas e faixas configuráveis (ex.: matriz 3×3).
- Exportação para planilha (CSV).

## 5. Critérios de aceite
A ferramenta está pronta quando:
- [ ] Abre com duplo clique, sem internet e sem instalar nada.
- [ ] Um risco com P=4 e I=4 aparece com nível 16, faixa "Crítico", em vermelho.
- [ ] O risco aparece na célula certa do mapa de calor.
- [ ] A tabela fica ordenada do maior para o menor nível.
- [ ] Editar ou excluir um risco atualiza o mapa e a tabela na hora.
- [ ] Um arquivo salvo e reaberto mostra exatamente os mesmos riscos.
- [ ] A impressão gera uma página legível com mapa e tabela.
- [ ] Toda a interface está em português.

## 6. Privacidade (LGPD)
- Não coleta, não envia e não armazena dados pessoais.
- Todo o processamento acontece no navegador do usuário.
- Não usa rastreadores, analytics nem bibliotecas externas.
- O arquivo salvo fica apenas no computador do usuário.
- O exemplo usa somente dados fictícios.
