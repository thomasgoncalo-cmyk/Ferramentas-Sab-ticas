# Guia VSM: Modelo do Sistema Viável

Ferramenta que guia o diagnóstico de uma organização pelo VSM (*Viable System
Model*), modelo de Stafford Beer, e gera um relatório organizado e bem
documentado, pronto para salvar em PDF ou baixar em Word (.docx).

O modelo diz que toda organização que se mantém viva e se adapta cumpre cinco
funções: fazer, combinar, cuidar do todo hoje, olhar para fora e para a
frente, e saber quem é. O guia examina uma por vez, com perguntas comuns,
desenha o modelo sozinho e aponta sinais de alerta.

Serve para **qualquer organização**. Nada vem preenchido; a rede de padarias é
só um exemplo.

Versão: 1.0 (22/12/2026).

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pela
   etapa 1**. Para ver antes um estudo fictício já preenchido (Padarias Pão da
   Praça), use **Carregar exemplo** no alto da página; **Resetar** volta ao
   estudo em branco.
3. As 7 etapas ficam no menu à esquerda e **podem ser abertas a qualquer
   momento**. A bolinha indica a situação: cinza (vazio), amarela (em
   andamento), verde (preenchido).
   - **Etapa 1:** a organização em exame e o que ela faz de verdade.
   - **Etapa 2:** as partes principais e as áreas de apoio.
   - **Etapa 3:** onde as partes se atrapalham e que combinados existem.
   - **Etapa 4:** quem cuida do conjunto e quem confere o trabalho de perto.
   - **Etapa 5:** o que muda lá fora e se o futuro tem vez.
   - **Etapa 6:** a identidade, a palavra final e o alarme.
   - **Etapa 7:** o desenho do modelo, os sinais de alerta e o que mudar.
4. Para olhar dentro de uma parte, use **Criar um estudo desta parte**
   (etapa 2). O estudo atual é salvo em arquivo antes.
5. Em cada etapa, a caixa **O que é esta etapa?** resume a etapa e o link
   **Explicação mais detalhada** traz para que serve, como fazer, o ponto
   próprio da etapa e o cuidado mais importante.
6. Ao final, abra **Relatório** e clique em **Imprimir / Salvar em PDF** ou
   **Baixar em Word (.docx)**. O arquivo `relatorio-exemplo.pdf` mostra o
   relatório gerado com o exemplo.

## Como a ferramenta define a situação de cada função
| Situação | Quando |
|---|---|
| Falta | Foi marcado "Ninguém faz" ou "Não existe" |
| Fraca | Alguma resposta é "não" ou "em parte" |
| A esclarecer | Não há "não" nem "em parte", mas alguma resposta é "não sei" ou está em branco |
| Funciona | Todas as respostas são "sim" |

Não há nota, soma nem porcentagem. A regra, a redação das perguntas e os nomes
dos 15 sinais de alerta são próprios da ferramenta, a partir da literatura, e
isso está escrito na tela e no relatório.

## Privacidade
- Nada é coletado nem enviado: tudo acontece no navegador.
- O estudo é guardado automaticamente só neste navegador (botão "Apagar
  dados deste navegador" para remover) e no arquivo `.vsm.json` que você
  decidir salvar. O nome do autor nunca é guardado automaticamente.
- Registre responsáveis por papel ("Gerente da loja"), nunca pelo nome.
- O exemplo e os testes usam somente dados fictícios.

## Testes
- `testes/teste_vsm.py`: critérios de aceite da spec (88 testes).
- `testes/teste_ponta_a_ponta.py [pasta]`: um caso novo digitado do zero (uma
  biblioteca pública, fictícia), com as telas e os relatórios guardados na
  pasta (14 testes).

## Fontes
Os livros de Beer são pagos e não foram lidos. O guia foi feito a partir de
textos abertos. A lista completa, com o que foi e o que não foi lido, está na
página Início ("Autores e textos originais do método") e no relatório.
