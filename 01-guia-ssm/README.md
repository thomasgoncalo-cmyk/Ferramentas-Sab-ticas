# Guia SSM: Soft Systems Methodology

Ferramenta que guia a aplicação da Soft Systems Methodology (SSM, Peter
Checkland), estágio por estágio, e gera um relatório organizado e bem
documentado, pronto para salvar em PDF ou baixar em Word (.docx).

Versão: 2.5 (25/12/2026): glossário também num botão do alto, "O que é esta etapa?" como nos outros guias e telas ajustadas ao celular.
A 2.4 é de 21/12/2026: botão "Todos os guias", para voltar à tela inicial. A 2.3 é de 10/12/2026: botão “Baixar em Word (.docx)” no relatório, com títulos, tabelas e figuras prontos para copiar para artigos e teses. A 2.2 (10/12/2026) trouxe: tela inicial enxuta, “Explicação mais detalhada” em cada estágio e textos sem travessões. A 2.1 (29/11/2026) trouxe os 7 estágios, o editor de figura rica e o relatório.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox
   ou Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo.
3. Siga os estágios pelo menu à esquerda. A bolinha indica a situação:
   cinza (vazio), amarela (em andamento), verde (completo).
   - **Estágio 1**: descrição da situação, atores (por papel) com o que cada
     um quer e o que o preocupa, preocupações gerais, conflitos e fontes.
   - **Estágio 2**: figura rica: desenhe no **editor** da própria página
     (86 elementos em 9 grupos, com busca, setas, caneta livre, texto, cores, desfazer/refazer,
     modelos prontos, "Trazer atores do Estágio 1", conferência da figura,
     modo apresentação, baixar PNG) ou envie a foto de um desenho
     feito à mão, e as análises 1 (intervenção), 2 (sistema social) e
     3 (sistema político).
   - **Estágio 3**: uma definição-raiz por perspectiva (dá para criar as
     perspectivas a partir dos atores do Estágio 1), em 6 passos com
     perguntas simples (PQR, CATWOE e 3E), e a comparação entre perspectivas.
   - **Estágio 4**: um modelo conceitual por definição-raiz: atividades,
     dependências, monitoramento e controle (M1 a M3) e diagrama automático.
   - **Estágio 5**: comparação de cada atividade com o mundo real
     (existe? como? quem? como é avaliada?) e lista de candidatas a mudança.
   - **Estágio 6**: propostas de mudança, avaliadas como desejáveis e
     viáveis (aprovada, em debate ou descartada).
   - **Estágio 7**: plano de ação para as mudanças aprovadas (o quê,
     responsável por papel, prazo).
4. Na página **Relatório**, preencha autor (opcional), instituição e versão,
   confira a prévia e clique em **Imprimir / Salvar em PDF**. Na janela de
   impressão, escolha “Salvar como PDF”.

Na dúvida, clique em **Carregar exemplo** (restaurante universitário de
uma universidade fictícia). Todo campo tem “Saiba mais” com explicação,
exemplo e erro comum. O arquivo `relatorio-exemplo.pdf` mostra o
relatório gerado com o exemplo.

## Guardar o trabalho
- **Automático**: o estudo é guardado sozinho no próprio navegador
  (armazenamento local), só naquele computador. Ao reabrir a página, ele volta.
- **Salvar arquivo**: baixa um arquivo `.ssm.json` com todo o estudo
  (inclusive a figura rica). Use como cópia de segurança ou para levar a
  outro computador; **Abrir arquivo** recupera o estudo.
- **Apagar dados deste navegador**: remove a cópia automática.

## Privacidade
- A ferramenta **não coleta e não envia** nenhum dado. Todo o processamento
  acontece no seu navegador; a página não faz nenhuma conexão com a internet.
- O estudo fica guardado **apenas no navegador do seu computador**, com aviso
  visível na tela e o botão “Apagar dados deste navegador”.
- O **nome do autor** é opcional e **nunca** entra na guarda automática:
  aparece só no relatório e no arquivo que você decidir salvar.
- Não há rastreadores, analytics, cookies ou bibliotecas externas.
- Os campos são texto livre: descreva atores, clientes e donos por
  **papel ou grupo** (“nutricionista”, “estudantes”), nunca pelo nome de pessoas.
- O exemplo incluído usa somente dados fictícios.
- Os links para as obras originais (página Início e relatório) só abrem
  quando você clica neles; a ferramenta nunca se conecta sozinha.
- Em computadores compartilhados, use “Apagar dados deste navegador” ao terminar.

## Ficha técnica
- Linguagem: HTML, CSS e JavaScript (arquivo único, sem dependências).
- Testes: `teste_automatico.py` (140 verificações com navegador automatizado).
- A versão 1 (só definições-raiz) está guardada na pasta `v1/`.

## Referências
- Checkland, P. *Systems Thinking, Systems Practice*. Wiley, 1981.
- Checkland, P.; Scholes, J. *Soft Systems Methodology in Action*. Wiley, 1990.
- Checkland, P.; Poulter, J. *Learning for Action*. Wiley, 2006.

## Autoria do método

A Soft Systems Methodology foi criada por **Peter Checkland** e colaboradores
(Universidade de Lancaster). Este guia apenas organiza a aplicação do método.
Fontes originais (com links na própria ferramenta e no relatório):

- CHECKLAND, P. B. Towards a systems-based methodology for real-world problem
  solving. *Journal of Systems Engineering*, v. 3, n. 2, p. 87–116, 1972.
- SMYTH, D. S.; CHECKLAND, P. B. Using a systems approach: the structure of
  root definitions. *Journal of Applied Systems Analysis*, v. 5, n. 1, p. 75–83, 1976.
- CHECKLAND, P. *Systems Thinking, Systems Practice*. Chichester: Wiley, 1981.
- CHECKLAND, P.; SCHOLES, J. *Soft Systems Methodology in Action*. Chichester: Wiley, 1990.
- CHECKLAND, P.; POULTER, J. *Learning for Action*. Chichester: Wiley, 2006.
- CHECKLAND, P. Soft systems methodology: a thirty year retrospective.
  *Systems Research and Behavioral Science*, v. 17, n. S1, p. S11–S58, 2000.
  https://doi.org/10.1002/1099-1743(200011)17:1+%3C::AID-SRES374%3E3.0.CO;2-O
