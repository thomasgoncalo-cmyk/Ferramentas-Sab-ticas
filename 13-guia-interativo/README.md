# Guia Planejamento Interativo: do desenho até hoje

Ferramenta que ajuda um grupo a desenhar a organização que gostaria de ter hoje
e a planejar de trás para frente, do desenho até o primeiro passo. Gera um
relatório pronto para salvar em PDF ou baixar em Word (.docx). O método é o
Planejamento Interativo (*Interactive Planning*), de Russell L. Ackoff (1981),
com o desenho idealizado (*idealized design*).

Serve para **qualquer assunto**: uma empresa, um setor, um curso, um serviço
público, uma associação. Nada vem preenchido; o caso da cooperativa de leite é
só um exemplo fictício.

Versão: 1.0 (22/12/2026).

## O ponto principal do método
O desenho é do que o grupo colocaria no lugar **hoje**, e não daqui a dez anos.
Ele só pode usar tecnologia que já existe e precisa conseguir funcionar no
mundo de hoje. Não precisa ser aceito hoje: abrir o caminho é o trabalho das
etapas seguintes. A comparação com os outros guias está na página Início.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pela
   etapa 1**. Para ver antes um estudo já preenchido, use **Carregar exemplo**
   no alto da página; **Resetar** volta ao estudo em branco.
3. As 7 etapas ficam no menu à esquerda e **podem ser abertas a qualquer
   momento**. A bolinha indica a situação: cinza (vazio), amarela (em
   andamento), verde (preenchido).
   - **Etapa 1:** o que temos hoje, quem é afetado e que números importam.
   - **Etapa 2:** para onde vai se nada mudar.
   - **Etapa 3:** o desenho, como se tudo começasse do zero.
   - **Etapa 4:** o que falta para chegar ao desenho, com prazo.
   - **Etapa 5:** os meios, e até quando cada um precisa começar.
   - **Etapa 6:** os recursos, período a período.
   - **Etapa 7:** quem faz, o que se espera e o diário do plano.
4. Ao final, abra **Relatório** e clique em **Imprimir / Salvar em PDF** ou
   **Baixar em Word (.docx)**. O arquivo `relatorio-exemplo.pdf` mostra o
   relatório gerado com o exemplo.

## As contas que o guia faz
- **Projeções:** a mesma mudança todo ano, em valor ou em porcentagem, com o ano
  em que um limite de perigo é cruzado. Não é uma previsão.
- **Prazos:** do prazo de cada lacuna para trás, até quando cada meio precisa
  começar, quanta folga tem e quem manda no prazo. É a conta do método do
  caminho crítico (CPM). Ackoff propõe pensar do fim para o começo, mas não dá
  uma fórmula.
- **Recursos:** o que se precisa, o que se tem e a diferença em cada período,
  antes e depois dos ajustes. Não inclui juros nem inflação.

Limites: 25 peças do desenho, 25 lacunas, 30 meios, 8 recursos e 6 períodos.

## Privacidade
- Nada é coletado nem enviado: tudo acontece no navegador.
- O estudo é guardado automaticamente só neste navegador (botão "Apagar
  dados deste navegador" para remover) e no arquivo `.interativo.json` que você
  decidir salvar. O nome do autor nunca é guardado automaticamente.
- Registre afetados e responsáveis por papel ("Gerente da coleta"), nunca pelo
  nome.
- O exemplo e os testes usam somente dados fictícios.

## Testes
- `testes/teste_interativo.py`: critérios de aceite da spec (137 testes).
- `testes/teste_ponta_a_ponta.py [pasta]`: um caso novo digitado do zero (o
  mercado público de uma cidade pequena, fictício), com as telas e os
  relatórios guardados na pasta (18 testes).

## Fontes
O guia foi feito a partir de textos abertos: o resumo do método que Ackoff
escreveu em 2001, o artigo dele de 1993, a amostra gratuita do livro de 2006 e
a tese de Arêas (2011). O livro de 1981 é pago e não foi lido. A lista completa
está na página Início ("Autores e textos originais do método") e no relatório.
