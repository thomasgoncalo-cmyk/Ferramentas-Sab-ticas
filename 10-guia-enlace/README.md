# Guia Enlace Causal: diagramas da dinâmica de sistemas

Ferramenta que guia a construção de um diagrama de enlace causal (*causal loop
diagram*), o desenho que mostra por que um problema continua, piora ou volta,
e gera um relatório organizado e bem documentado, pronto para salvar em PDF ou
baixar em Word (.docx). Segue as orientações de John Sterman para o desenho e
de Jac Vennix para o trabalho em grupo.

O usuário diz que fatores aumentam ou diminuem e como um muda o outro. A
ferramenta desenha o diagrama sozinha, encontra os ciclos, conta a história de
cada um e aponta três padrões conhecidos.

Serve para **qualquer problema que mude com o tempo**. Nada vem preenchido; a
fábrica de telhas é só um exemplo. Não faz simulação nem previsão.

Versão: 1.1 (25/12/2026): telas ajustadas ao celular.
A 1.0 é de 22/12/2026.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pela
   etapa 1**. Para ver antes um estudo fictício já preenchido (Telhas Serra do
   Sol), use **Carregar exemplo** no alto da página; **Resetar** volta ao
   estudo em branco.
3. As 7 etapas ficam no menu à esquerda e **podem ser abertas a qualquer
   momento**. A bolinha indica a situação: cinza (vazio), amarela (em
   andamento), verde (preenchido).
   - **Etapa 1:** o problema, o fator central e o que já foi tentado.
   - **Etapa 2:** o desenho da linha no tempo, o que se teme e o que se deseja.
   - **Etapa 3:** os fatores que aumentam ou diminuem.
   - **Etapa 4:** as setas: o que muda o quê, em que sentido e se demora.
   - **Etapa 5:** os ciclos, com a história e o nome de cada um.
   - **Etapa 6:** a explicação do grupo e os padrões conhecidos.
   - **Etapa 7:** as ações, o que mais elas provocam e o que fica combinado.
4. No diagrama, clique num fator para ver o que está ligado a ele. Arraste as
   caixas para outra arrumação, ou use **Arrumar sozinho**.
5. Em cada etapa, a caixa **O que é esta etapa?** resume a etapa e o link
   **Explicação mais detalhada** traz para que serve, como fazer, o ponto
   próprio da etapa e o cuidado mais importante.
6. Ao final, abra **Relatório** e clique em **Imprimir / Salvar em PDF** ou
   **Baixar em Word (.docx)**. O arquivo `relatorio-exemplo.pdf` mostra o
   relatório gerado com o exemplo.

## Regras da ferramenta
| O quê | Regra |
|---|---|
| Ciclo de reforço (R) | Número par de setas de menos, ou nenhuma |
| Ciclo de equilíbrio (B) | Número ímpar de setas de menos |
| Efeitos de uma ação | Segue as setas a partir do ponto escolhido, troca o sentido a cada sinal de menos e não repete fator |

Os três padrões (conserto que falha, transferir o fardo e limite ao sucesso)
são da literatura. As regras que os reconhecem são da ferramenta e estão
escritas na tela (etapa 6) e no relatório. Não há nota nem ordem automática
de ações.

## Privacidade
- Nada é coletado nem enviado: tudo acontece no navegador.
- O estudo é guardado automaticamente só neste navegador (botão "Apagar
  dados deste navegador" para remover) e no arquivo `.enlace.json` que você
  decidir salvar. O nome do autor nunca é guardado automaticamente.
- Registre participantes e responsáveis por papel ("Chefe da manutenção"),
  nunca pelo nome.
- O exemplo e os testes usam somente dados fictícios.

## Testes
- `testes/teste_enlace.py`: critérios de aceite da spec (124 testes). Os
  ciclos, os padrões e os efeitos são conferidos por contas feitas fora da
  página, em 150 diagramas sorteados.
- `testes/teste_ponta_a_ponta.py [pasta]`: um caso novo digitado do zero (uma
  horta comunitária, fictícia), com as telas e os relatórios guardados na
  pasta (17 testes).

## Fontes
Os livros de Sterman (2000), Vennix (1996) e Senge (1990) são pagos e não
foram lidos. O guia foi feito a partir de textos abertos dos mesmos autores e
de outros. A lista está na página Início ("Autores e textos originais do
método"), no relatório e na seção 6 da `spec.md`, que diz o que foi e o que
não foi lido.
