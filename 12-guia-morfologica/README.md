# Guia Análise Morfológica: combinações possíveis

Ferramenta que ajuda a enxergar todas as formas que um problema ou uma solução
pode ter e a tirar as impossíveis. Gera um relatório pronto para salvar em PDF
ou baixar em Word (.docx). O método é a Análise Morfológica Geral (*General
Morphological Analysis*), de Fritz Zwicky (1969), desenvolvida por Tom Ritchey.

Serve para **qualquer assunto**. Nada vem preenchido; o caso da moradia para
estudantes é só um exemplo fictício.

Versão: 1.0 (22/12/2026).

## Qual a diferença para o Guia SCA?
A Análise Morfológica pergunta **"que formas isto pode ter?"**. O SCA pergunta
**"o que nós decidimos, e quando?"**. Na Análise Morfológica entram também
partes que ninguém controla, e o resultado é um quadro do que é possível. No
SCA entram decisões, e o resultado é um pacote do que fazer agora, investigar
ou deixar para depois. A comparação completa está na página Início.

## Como usar
1. Abra o arquivo `index.html` com dois cliques (Chrome, Edge, Firefox ou
   Safari). Não precisa de internet nem de instalação.
2. Na página **Início**, dê um título ao estudo e clique em **Começar pela
   etapa 1**. Para ver antes um estudo já preenchido, use **Carregar exemplo**
   no alto da página; **Resetar** volta ao estudo em branco.
3. As 7 etapas ficam no menu à esquerda e **podem ser abertas a qualquer
   momento**. A bolinha indica a situação: cinza (vazio), amarela (em
   andamento), verde (preenchido).
   - **Etapa 1:** a pergunta e os limites do estudo.
   - **Etapa 2:** as partes do assunto.
   - **Etapa 3:** as formas de cada parte, que montam o quadro.
   - **Etapa 4:** os pares de formas que não podem existir juntos.
   - **Etapa 5:** o que sobra, com o quadro que responde a "e se?".
   - **Etapa 6:** poucas combinações com nome, bem diferentes entre si.
   - **Etapa 7:** o que o grupo aprendeu e o que ainda precisa conferir.
4. Ao final, abra **Relatório** e clique em **Imprimir / Salvar em PDF** ou
   **Baixar em Word (.docx)**. O arquivo `relatorio-exemplo.pdf` mostra o
   relatório gerado com o exemplo.

## As marcas dos pares
| Marca | Quer dizer | Elimina combinações? |
|---|---|---|
| - | Pode | Não |
| K | Pode, com ressalva | Não |
| X | Não pode | Sim |
| ? | Em discussão | Não |

O que é possível, mas o grupo não aceita, fica à parte, com um botão para ligar
e desligar. Não há nota, peso nem ordem de preferência.

Limites: 8 partes, 7 formas por parte e 100 mil combinações.

## Privacidade
- Nada é coletado nem enviado: tudo acontece no navegador.
- O estudo é guardado automaticamente só neste navegador (botão "Apagar
  dados deste navegador" para remover) e no arquivo `.morfo.json` que você
  decidir salvar. O nome do autor nunca é guardado automaticamente.
- Registre participantes por papel ("Bibliotecária"), nunca pelo nome.
- O exemplo e os testes usam somente dados fictícios.

## Testes
- `testes/teste_morfologica.py`: critérios de aceite da spec (130 testes).
- `testes/teste_ponta_a_ponta.py [pasta]`: um caso novo digitado do zero (o
  futuro do comércio de rua de uma cidade, fictício), com as telas e os
  relatórios guardados na pasta (18 testes).

## Fontes
O guia foi feito a partir de textos abertos de Ritchey, Johansen e Silva. Os
livros de Zwicky (1969) e de Ritchey (2011) são pagos e não foram lidos. A
lista completa está na página Início ("Autores e textos originais do método") e
no relatório.
