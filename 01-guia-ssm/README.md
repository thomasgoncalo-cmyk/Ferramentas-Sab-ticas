# Guia SSM — Soft Systems Methodology

Ferramenta que guia a aplicação da Soft Systems Methodology (SSM, Peter
Checkland), estágio por estágio, e gera um relatório organizado e bem
documentado, pronto para salvar em PDF.

Versão: 2.0 — Etapa A (28/11/2026): estágios 1, 2 e 3 + relatório.
Próximas etapas: B (estágios 4 e 5), C (estágios 6 e 7); v3 com editor
de figura rica.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox
   ou Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo.
3. Siga os estágios pelo menu à esquerda. A bolinha indica a situação:
   cinza (vazio), amarela (em andamento), verde (completo).
   - **Estágio 1**: descrição da situação, atores (por papel), preocupações,
     conflitos e fontes de informação.
   - **Estágio 2**: figura rica (envie a foto de um desenho) e as análises
     1 (intervenção), 2 (sistema social) e 3 (sistema político).
   - **Estágio 3**: uma definição-raiz por perspectiva, com CATWOE, PQR e 3E,
     e a tabela de comparação.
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
- Em computadores compartilhados, use “Apagar dados deste navegador” ao terminar.

## Ficha técnica
- Linguagem: HTML, CSS e JavaScript (arquivo único, sem dependências).
- Testes: `teste_automatico.py` (39 verificações com navegador automatizado).
- A versão 1 (só definições-raiz) está guardada na pasta `v1/`.

## Referências
- Checkland, P. *Systems Thinking, Systems Practice*. Wiley, 1981.
- Checkland, P.; Scholes, J. *Soft Systems Methodology in Action*. Wiley, 1990.
- Checkland, P.; Poulter, J. *Learning for Action*. Wiley, 2006.
