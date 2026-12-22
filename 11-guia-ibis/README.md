# Guia IBIS: Mapa de Questões

Ferramenta que organiza uma discussão difícil num mapa de perguntas, respostas
e argumentos, e gera um relatório pronto para salvar em PDF ou baixar em Word
(.docx). O método é o IBIS (*Issue-Based Information System*), de Werner Kunz
e Horst Rittel (1970), levado às reuniões por Jeff Conklin com o nome de
mapeamento de diálogo (*Dialogue Mapping*).

Serve para **qualquer discussão**. Nada vem preenchido; o caso do uso de
inteligência artificial nos trabalhos dos alunos é só um exemplo fictício.

Versão: 1.0 (22/12/2026).

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pela
   etapa 1**. Para ver antes um estudo já preenchido, use **Carregar exemplo**
   no alto da página; **Resetar** volta ao estudo em branco.
3. As 7 etapas ficam no menu à esquerda e **podem ser abertas a qualquer
   momento**. A bolinha indica a situação: cinza (vazio), amarela (em
   andamento), verde (preenchido).
   - **Etapa 1:** o assunto e a pergunta de partida.
   - **Etapa 2:** as outras perguntas, em sete tipos.
   - **Etapa 3:** as respostas possíveis.
   - **Etapa 4:** os argumentos a favor e contra.
   - **Etapa 5:** o mapa, a conferência com o grupo e os sinais.
   - **Etapa 6:** o que foi decidido e por quê.
   - **Etapa 7:** o que ficou em aberto e os primeiros passos.
4. Numa reunião, use o botão **Modo reunião**: o mapa ocupa a tela e uma só
   linha anota tudo, sem precisar do mouse. Comece a frase com `?` (pergunta),
   `!` (resposta), `+` (a favor), `-` (contra) ou `#` (nota sem lugar). Para
   ligar a outra peça, escreva o código dela, por exemplo `@R2`.
5. Em cada etapa, a caixa **O que é esta etapa?** resume a etapa e o link
   **Explicação mais detalhada** traz para que serve, como fazer, o ponto
   próprio da etapa e o cuidado mais importante.
6. Ao final, abra **Relatório** e clique em **Imprimir / Salvar em PDF** ou
   **Baixar em Word (.docx)**. O arquivo `relatorio-exemplo.pdf` mostra o
   relatório gerado com o exemplo.

## Os sinais (lembretes, e não erros)
| Sinal | Aparece quando |
|---|---|
| C1 Pergunta sem resposta | A pergunta está em aberto e não tem resposta |
| C2 Só uma resposta | Uma pergunta "o que fazer" ou "como fazer" tem uma só resposta |
| C3 Resposta sem argumento | Uma resposta a essas perguntas não tem argumento |
| C4 Só um lado | A resposta só tem argumentos a favor, ou só contra |
| C5 Escolha com dúvida | No ramo da resposta escolhida há pergunta em aberto |
| C6 Sem critério | Não há pergunta "o que é importante?" |
| C7 Sem "quem" | Não há pergunta "quem?" |
| C8 Nota sem lugar | Há notas que ainda não entraram no mapa |

Não há nota, votação, soma de argumentos nem registro de quem falou. Os sinais
são próprios da ferramenta, e isso está escrito na tela e no relatório.

## Privacidade
- Nada é coletado nem enviado: tudo acontece no navegador.
- O estudo é guardado automaticamente só neste navegador (botão "Apagar
  dados deste navegador" para remover) e no arquivo `.ibis.json` que você
  decidir salvar. O nome do autor nunca é guardado automaticamente.
- Registre participantes por papel ("Coordenador do curso"), nunca pelo nome.
- O exemplo e os testes usam somente dados fictícios.

## Testes
- `testes/teste_ibis.py`: critérios de aceite da spec (133 testes).
- `testes/teste_ponta_a_ponta.py [pasta]`: um caso novo digitado do zero (o
  terreno vazio de um bairro, fictício), com as telas e os relatórios
  guardados na pasta (16 testes).

## Fontes
O guia foi feito a partir de textos abertos. O livro de Conklin (2006) é pago
e não foi lido. Kunz e Rittel (1970) é gratuito, mas a cópia é uma imagem
digitalizada que não pôde ser lida. A lista completa está na página Início
("Autores e textos originais do método") e no relatório.
