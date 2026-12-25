# Guia CSH: Heurística Crítica de Sistemas

Ferramenta que guia a aplicação da Heurística Crítica de Sistemas
(*Critical Systems Heuristics*, CSH, de Werner Ulrich), passo a passo, e
gera um relatório organizado e bem documentado, pronto para salvar em PDF
ou baixar em Word (.docx).

O método torna visíveis as escolhas que todo projeto faz sem dizer: a quem
ele serve, quem decide, que conhecimento conta e quem fala pelos afetados.

Versão: 1.4 (25/12/2026): títulos dos passos com dois-pontos, explicação do passo 5 sempre visível e telas ajustadas ao celular.
A 1.3 é de 21/12/2026: botão "Todos os guias", para voltar à tela inicial. A 1.2 é de 10/12/2026: botão “Baixar em Word (.docx)” no relatório. A 1.1 é de 10/12/2026 e a 1.0, de 29/11/2026.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pelo
   passo 1**. Para ver antes um estudo fictício já preenchido (Enseada Azul),
   use **Carregar exemplo** no alto da página. O que é a CSH, como usar,
   autores e glossário ficam em blocos fechados que abrem com um clique.
3. Siga os passos pelo menu à esquerda. A bolinha indica a situação:
   cinza (vazio), amarela (em andamento), verde (completo).
   - **Passo 1: O que estamos olhando, e para quê?** O sistema em análise,
     o uso do método (construir uma visão, avaliar, repensar o recorte ou
     contestar uma proposta) e de 1 a 3 pontos de vista.
   - **Passo 2: Como deveria ser?** As 12 perguntas de Ulrich no modo ideal
     (os autores recomendam começar por ele).
   - **Passo 3: Como é?** As mesmas 12 perguntas descrevendo a realidade
     (no uso “contestar”, o que a proposta assume).
   - **Passo 4: Os modos coincidem?** Para cada pergunta, “coincidem” ou
     “não coincidem”; quando não coincidem, a questão de fronteira em aberto.
     Um mapa colorido mostra onde estão as diferenças. Com mais de um ponto de
     vista, as respostas aparecem lado a lado.
   - **Passo 5: Conforme o uso.** Síntese da visão, decisão sobre rever o
     “é”, recorte alternativo ou argumentos de contestação (com modelo de frase).
4. Na página **Relatório**, preencha autor (opcional), instituição e versão,
   confira a prévia e clique em **Imprimir / Salvar em PDF**. Na janela de
   impressão, escolha “Salvar como PDF”.

Cada passo começa com a caixa **O que é esta etapa?** e, logo abaixo, o link
**Explicação mais detalhada** (fechado), com para que serve, como fazer, um
ponto próprio do passo e o erro mais comum, com base em Ulrich.
Cada pergunta tem **Como fazer, na prática** (exemplo) e **Saiba mais**
(explicação, tradução fiel da pergunta de Ulrich, termo original e erro
comum). O **Glossário** (botão “?”) explica todos os termos. O arquivo
`relatorio-exemplo.pdf` mostra o relatório gerado com o exemplo.

## Guardar o trabalho
- **Automático**: o estudo é guardado sozinho no próprio navegador
  (armazenamento local), só naquele computador. Ao reabrir a página, ele volta.
- **Salvar arquivo**: baixa um arquivo `.csh.json` com todo o estudo. Use como
  cópia de segurança ou para levar a outro computador; **Abrir arquivo**
  recupera o estudo.
- **Apagar dados deste navegador**: remove a cópia automática.

## Privacidade
- A ferramenta **não coleta e não envia** nenhum dado. Todo o processamento
  acontece no seu navegador; a página não faz nenhuma conexão com a internet.
  Os links para as referências só abrem quando você clica.
- O estudo fica guardado **apenas no navegador do seu computador**, com aviso
  visível na tela e o botão “Apagar dados deste navegador”.
- O **nome do autor** é opcional e **nunca** entra na guarda automática:
  aparece só no relatório e no arquivo que você decidir salvar.
- Não há rastreadores, analytics, cookies ou bibliotecas externas.
- Os campos são texto livre: descreva envolvidos e afetados por **papel ou
  grupo** (“pescadores artesanais”, “autoridade portuária”), nunca pelo nome
  de pessoas. Isso é especialmente importante aqui, porque o método trata de
  conflitos e de grupos vulneráveis.
- O exemplo incluído usa somente dados fictícios.
- Em computadores compartilhados, use “Apagar dados deste navegador” ao terminar.

## Ficha técnica
- Linguagem: HTML, CSS e JavaScript (arquivo único, sem dependências),
  compatível com navegadores a partir de 2017.
- Testes: `testes/teste_etapa_a.py` (60 verificações) e
  `testes/teste_etapa_b.py` (53 verificações), com navegador automatizado.
- As perguntas em português e suas traduções foram elaboradas para esta
  ferramenta a partir de Ulrich e Reynolds (2010).

## Referências
- ULRICH, W. *Critical heuristics of social planning: a new approach to
  practical philosophy*. Bern: Haupt, 1983 (reimpr. Wiley, 1994).
- ULRICH, W. Critical heuristics of social systems design. *European Journal
  of Operational Research*, v. 31, n. 3, p. 276-283, 1987.
  DOI: 10.1016/0377-2217(87)90036-1. **(artigo original)**
- ULRICH, W.; REYNOLDS, M. Critical systems heuristics. In: REYNOLDS, M.;
  HOLWELL, S. (ed.). *Systems approaches to managing change: a practical
  guide*. London: Springer, 2010. p. 243-292. DOI: 10.1007/978-1-84882-809-4_6.
- ULRICH, W.; REYNOLDS, M. Critical systems heuristics: the idea and practice
  of boundary critique. In: REYNOLDS, M.; HOLWELL, S. (ed.). *Systems
  approaches to making change: a practical guide*. 2. ed. London: Springer, 2020.
- HUTCHESON, M.; MORTON, A.; BLAIR, S. Critical systems heuristics: a
  systematic review. *Systemic Practice and Action Research*, 2023.
  DOI: 10.1007/s11213-023-09665-9.
