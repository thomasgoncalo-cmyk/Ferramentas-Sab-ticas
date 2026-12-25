# Guia SAST: Levantamento e Teste de Pressupostos Estratégicos

Ferramenta que guia grupos com opiniões opostas pelo SAST (*Strategic
Assumption Surfacing and Testing*), método de Richard O. Mason e Ian I.
Mitroff, e gera um relatório organizado e bem documentado, pronto para salvar
em PDF ou baixar em Word (.docx).

O método serve quando um grupo está dividido entre planos diferentes. Em vez
de discutir quem tem razão, cada lado põe na mesa o que está **dando como
certo sem dizer** (os pressupostos), marca o que é importante e duvidoso, e
todos debatem isso até chegar a um caminho melhor.

Serve para **qualquer decisão** desse tipo. Nada vem preenchido; o caso da
garrafa retornável é só um exemplo.

Versão: 1.1 (25/12/2026): telas ajustadas ao celular.
A 1.0 é de 21/12/2026.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pela
   etapa 1**. Para ver antes um estudo fictício já preenchido (Sucos Boa
   Sombra), use **Carregar exemplo** no alto da página; **Resetar** volta ao
   estudo em branco.
3. As 7 etapas ficam no menu à esquerda e **podem ser abertas a qualquer
   momento**. A bolinha indica a situação: cinza (vazio), amarela (em
   andamento), verde (preenchido).
   - **Etapa 1:** a questão, os caminhos em disputa e se o método serve.
   - **Etapa 2:** os grupos, um para cada caminho.
   - **Etapa 3:** quem pode fazer o plano dar certo ou errado.
   - **Etapa 4:** o que cada grupo está dando como certo sobre essas pessoas.
   - **Etapa 5:** quanto cada pressuposto importa e quanta certeza há. O mapa
     sai sozinho.
   - **Etapa 6:** o debate, com os pontos de choque e o mapa de todos juntos.
   - **Etapa 7:** o que todos aceitam, o novo caminho e o que falta descobrir.
4. Nas etapas 3 a 5, os grupos se revezam na mesma tela, e um não vê o
   trabalho do outro. Se preferirem, cada grupo anota no papel e alguém digita.
5. Em cada etapa, a caixa **O que é esta etapa?** resume a etapa e o link
   **Explicação mais detalhada** traz para que serve, como fazer, o ponto
   próprio da etapa e o cuidado mais importante.
6. Ao final, abra **Relatório** e clique em **Imprimir / Salvar em PDF** ou
   **Baixar em Word (.docx)**. O arquivo `relatorio-exemplo.pdf` mostra o
   relatório gerado com o exemplo.

## Como a ferramenta monta o mapa
| Região | Quando |
|---|---|
| Críticos | Importa muito ou é decisivo, e a certeza é pouca ou quase nenhuma. São o centro do debate. |
| Firmes | Importa muito ou é decisivo, e a certeza é boa ou quase total. |
| Secundários duvidosos | Importa pouco, e a certeza é pouca. |
| Secundários certos | Importa pouco, e a certeza é boa. |

Se o contrário do pressuposto não mudaria o plano, ele sai do mapa e do
debate. Não há soma, média nem vencedor. As quatro respostas em palavras, os
nomes das regiões e as linhas dos pontos de choque são próprios da
ferramenta, e isso está escrito na tela e no relatório.

## Privacidade
- Nada é coletado nem enviado: tudo acontece no navegador.
- O estudo é guardado automaticamente só neste navegador (botão "Apagar
  dados deste navegador" para remover) e no arquivo `.sast.json` que você
  decidir salvar. O nome do autor nunca é guardado automaticamente.
- Registre participantes e responsáveis por papel ("Gerente de produção"),
  nunca pelo nome de pessoas.
- O exemplo e os testes usam somente dados fictícios.

## Testes
- `testes/teste_sast.py`: critérios de aceite da spec (119 testes).
- `testes/teste_ponta_a_ponta.py [pasta]`: um caso novo digitado do zero (o
  lugar de uma feira livre, com três grupos, fictício), com as telas e os
  relatórios guardados na pasta (16 testes).

## Fontes
Os textos originais de Mason e Mitroff são pagos e não foram lidos. O guia foi
feito a partir de textos abertos que descrevem o método. A lista completa está
na página Início ("autores e textos originais") e no relatório.
- LEEUW, F. L. Reconstructing program theories: methods available and problems
  to be solved. *American Journal of Evaluation*, v. 24, n. 1, p. 5-20, 2003.
- CHOWDHURY, R. Applying VSM, SSM, and SAST for problem-structuring and
  problem-solving in health systems. *Systemist*, v. 42, n. 2, p. 92-131, 2021.
- INSTITUTE FOR MANUFACTURING. *Strategic assumptions surfacing and testing*.
  Cambridge: University of Cambridge.
- MASON, R. O.; MITROFF, I. I. *Challenging strategic planning assumptions:
  theory, cases, and techniques*. New York: Wiley, 1981 (obra original, não
  consultada).
