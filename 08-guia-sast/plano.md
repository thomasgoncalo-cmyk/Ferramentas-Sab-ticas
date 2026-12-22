# Plano: 08 · Guia SAST (Levantamento e Teste de Pressupostos Estratégicos)

## Em uma frase
Um único arquivo `index.html`, que roda no navegador. Ele tem sete abas
livres (as 7 etapas do SAST), deixa cada grupo trabalhar sem ver os outros,
desenha o mapa de importância e certeza e monta um relatório pronto para
virar PDF ou Word. A "casca" vem do Guia Robustness Analysis, já testado.

## O que vem pronto das outras ferramentas
- Guarda automática no *armazenamento local* do navegador (um "armário" que
  só existe naquele computador). O nome do autor nunca vai para lá.
- Salvar e abrir arquivo (`.sast.json`), caixas de confirmação, abas livres
  com bolinha de situação, mensagem de erro na tela, link "Todos os guias".
- Relatório em A4 para PDF e o gerador de Word de `_comum/gerador-word.js`.
- Início enxuto e "Explicação mais detalhada", seguindo o `PADROES.md`.

## Como as informações ficam organizadas
O estudo tem quatro listas: **caminhos** (os planos em disputa), **grupos**,
**partes interessadas** e **pressupostos**. Cada item tem uma identidade
fixa, que não muda quando o nome ou a ordem mudam. Cada pressuposto pertence
a um grupo e fala de uma parte interessada. Os rótulos (A1, B2) seguem a
letra do grupo e a ordem da lista.

## Como funcionam as partes "inteligentes"

### Vez de cada grupo
Nas etapas 3 a 5, a tela mostra o trabalho de um grupo só. Ao trocar de
grupo, aparece uma capa, para ninguém ler o que é do outro.

### Aviso de tarefa
Quando o texto começa com um verbo de fazer ("treinar a equipe"), a
ferramenta avisa que aquilo parece uma tarefa, e não um pressuposto. É só um
aviso: a pessoa pode deixar como está.

### Regiões do mapa
Importância e certeza têm quatro respostas em palavras. A combinação das duas
diz a região: crítico, firme, secundário duvidoso ou secundário certo. Não há
soma nem média.

### Pontos de choque
A ferramenta mostra, um por vez, pares de pressupostos de grupos diferentes
sobre a mesma parte interessada. Quem decide se dizem o contrário, o mesmo ou
nenhum dos dois é o grupo.

### Mapa conjunto
Um desenho em *SVG* (formato que fica nítido no PDF). Cada linha entre dois
pressupostos é testada com várias curvas, e fica a que cobre menos rótulos.

## Relatório
Capa, sumário, um capítulo por etapa, pendências, glossário e referências. A
regra do mapa sai escrita por extenso.

## Testes
Um "robô" (o programa *Playwright*, que abre a página num navegador de
verdade e clica sozinho) confere os critérios de aceite. Outro teste preenche
um caso novo do zero, com três grupos.

## Etapas
- **A**: estrutura, Início, etapas 1, 2 e 3.
- **B**: etapas 4 e 5 (pressupostos, teste do contrário, mapa de cada grupo).
- **C**: etapas 6 e 7, relatório completo, exemplo e revisão final.
