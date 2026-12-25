# Guia SCA: Abordagem da Escolha Estratégica

Ferramenta que guia um grupo pela Abordagem da Escolha Estratégica
(*Strategic Choice Approach*, SCA), de John Friend e colaboradores, e gera
um relatório organizado e bem documentado, pronto para salvar em PDF ou
baixar em Word (.docx).

O método serve para decidir quando há várias decisões ligadas entre si e
muita incerteza. O resultado não é "a solução ótima", e sim um **pacote de
compromissos**: o que decidir agora, o que investigar antes e o que deixar
para depois.

Versão: 1.2 (25/12/2026): telas ajustadas ao celular.
A 1.1 é de 21/12/2026: botão "Todos os guias", para voltar à tela inicial, e mapa das decisões sem cortar os círculos. A 1.0 é de 10/12/2026.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pelo
   modo 1**. Para ver antes um estudo fictício já preenchido (coleta
   seletiva em Vila Serena), use **Carregar exemplo** no alto da página.
   O que é a SCA, como usar, autores e glossário ficam em blocos fechados
   que abrem com um clique.
3. Os 4 modos ficam no menu à esquerda e **podem ser abertos a qualquer
   momento** (a SCA vai e volta entre eles). A bolinha indica a situação:
   cinza (vazio), amarela (em andamento), verde (preenchido).
   - **Modo 1: Quais decisões temos?** (Moldar). As perguntas a responder
     (áreas de decisão), o que está ligado a quê, o mapa das decisões
     (desenhado pela ferramenta) e o foco de 2 a 4 perguntas, com sugestão
     automática.
   - **Modo 2: Quais caminhos são possíveis?** (Desenhar, a AIDA). As
     respostas possíveis de cada pergunta do foco, a tabela "o que não
     combina" (combina, não combina ou talvez) e **todos os caminhos
     possíveis, montados pela ferramenta**, com a contagem.
   - **Modo 3: Qual caminho parece melhor?** (Comparar). Critérios,
     lista curta de 2 a 5 caminhos, avaliação em palavras (de muito ruim a
     muito bom, sem pesos nem soma), frente a frente e as incertezas em
     três tipos (UE, UV e UR), cada uma com sugestão de como investigar.
   - **Modo 4: O que fazemos agora?** (Escolher). O pacote de compromissos
     em 4 colunas (decidir agora, investigar antes, deixar para depois,
     se algo der errado), com um botão que traz as incertezas do modo 3,
     responsáveis por papel, prazos e um resumo.
4. Na página **Relatório**, preencha autor (opcional), instituição e versão,
   confira a prévia e clique em **Imprimir / Salvar em PDF** ou em
   **Baixar em Word (.docx)**.

Cada modo começa com a caixa **O que é esta etapa?** e, logo abaixo, o link
**Explicação mais detalhada** (fechado), com para que serve, como fazer, um
ponto próprio do modo e o erro mais comum, com base em Friend e Hickling.
Cada passo tem **Como fazer, na prática** (exemplo de Vila Serena) e
**Saiba mais** (explicação técnica e erro comum). O arquivo
`relatorio-exemplo.pdf` mostra o relatório gerado com o exemplo.

## Guardar o trabalho
- **Automático**: o estudo é guardado sozinho no próprio navegador
  (armazenamento local), só naquele computador. Ao reabrir a página, ele volta.
- **Salvar arquivo**: baixa um arquivo `.sca.json` com todo o estudo.
  **Abrir arquivo** recupera o estudo.
- **Apagar dados deste navegador**: remove a cópia automática.

## Privacidade
- A ferramenta **não coleta e não envia** nenhum dado. A página não faz
  nenhuma conexão com a internet; os links das referências só abrem quando
  você clica.
- O estudo fica guardado **apenas no navegador do seu computador**.
- O **nome do autor** é opcional e **nunca** entra na guarda automática.
- Não há rastreadores, analytics, cookies ou bibliotecas externas.
- Responsáveis são registrados **por papel ou setor** ("Secretaria de Meio
  Ambiente"), nunca pelo nome de pessoas (LGPD).
- O exemplo e os testes usam somente dados fictícios.

## Ficha técnica
- Linguagem: HTML, CSS e JavaScript (arquivo único, sem dependências),
  compatível com navegadores a partir de 2017.
- Testes (com navegador automatizado):
  - `testes/teste_sca.py`: 115 verificações dos critérios de aceite da
    spec, inclusive a geração dos caminhos possíveis em casos de resultado
    conhecido (com zero caminhos) e 200 casos aleatórios conferidos com a
    contagem completa.
  - `testes/teste_ponta_a_ponta.py`: preenche do zero, pela tela, um caso
    fictício novo (cooperativa de castanha de caju), passa pelos 4 modos e
    gera o PDF e o Word (15 verificações).

## Referências
- LUCKMAN, J. An approach to the management of design. *Operational
  Research Quarterly*, v. 18, n. 4, p. 345-358, 1967.
  DOI: 10.1057/jors.1967.68. **(artigo original da AIDA)**
- FRIEND, J. K.; JESSOP, W. N. *Local government and strategic choice: an
  operational research approach to the processes of public planning*.
  London: Tavistock, 1969.
- FRIEND, J.; HICKLING, A. *Planning under pressure: the strategic choice
  approach*. Oxford: Pergamon, 1987. 3. ed. Oxford: Elsevier
  Butterworth-Heinemann, 2005.
- FRIEND, J. The strategic choice approach. In: ROSENHEAD, J.; MINGERS, J.
  (ed.). *Rational analysis for a problematic world revisited*. 2. ed.
  Chichester: Wiley, 2001. p. 115-149.
