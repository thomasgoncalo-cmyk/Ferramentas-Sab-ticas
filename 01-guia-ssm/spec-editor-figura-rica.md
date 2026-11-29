# Spec — Editor de figura rica (Guia SSM, Estágio 2)

Aprovada pelo professor em 29/11/2026 (09h40), na versão completa.

## O que faz
No Estágio 2, a figura rica pode ser **desenhada na própria página**, além de
enviada como foto. O desenho fica guardado junto com o estudo e continua
editável depois.

## Para quem
Quem aplica a SSM (professor, estudantes, equipes), sem experiência em
programas de desenho.

## Funcionalidades
1. Área de desenho (1200 × 800) com fundo de papel.
2. Biblioteca com 86 elementos em 9 grupos, com caixa "Procurar elemento":
   Pessoas (incl. trabalhador, estudante, idoso, multidão); Relações e
   comunicação (acordo, reunião, reivindicação, mensagem, celular, elo, ideia,
   meta, aprovação, rejeição); Organizações e lugares (incl. hospital, cidade,
   feira); Cadeias produtivas (lavoura, fazenda, trator, gado, grãos, salina,
   armazém, consumidor, pesca); Logística e transporte (caminhão, navio, avião,
   trem, pacote, contêiner, rota, local); Energia e meio ambiente (árvore, água,
   sol, energia solar e eólica, gota, fogo, poluição, reciclagem); Ideias e
   sentimentos; Recursos e regras (incl. indicador, cronograma, restrição,
   solução, manutenção, capacitação); Limites e textos (nuvem, caixa,
   fronteira, agrupamento, nota adesiva, círculo, seta larga, texto livre).
   (Ampliada de 43 para 86 elementos a pedido do professor, 10h.)
3. Ligações: seta, seta dupla, influência (tracejada) e linha, com texto.
4. Caneta à mão livre.
5. Selecionar, mover (mouse, toque ou setas do teclado), mudar o tamanho,
   duplicar, trazer à frente, enviar para trás, apagar.
6. Texto em cada elemento (abaixo do símbolo ou dentro dos balões/caixas),
   com tamanho ajustável.
7. 7 cores e 3 espessuras de traço.
8. Desfazer / refazer (botões e Ctrl+Z / Ctrl+Y).
9. "Trazer atores do Estágio 1": cria um boneco por ator, com balão de
   pensamento contendo a preocupação dele.
10. Baixar a figura como imagem PNG.
11. A figura entra no relatório/PDF como Figura 1.
12. Enviar foto continua possível (desenho e foto se substituem, com aviso).

13. (10h06) Modelos prontos — cadeia produtiva, serviço público, projeto —
    oferecidos só quando o desenho está vazio; lista "Conferir a figura"
    (pessoas, estrutura, processos, o que pensam, conflitos, observador),
    recolhida numa linha; modo apresentação em tela cheia (editor e Estágio 2).
    No Estágio 3, "Criar perspectivas a partir dos atores" (só aparece quando
    há ator sem perspectiva). Princípio: não poluir a tela; pensar no leigo.

## Critérios de aceite
- O exemplo fictício (restaurante) é uma figura feita no editor e pode ser editada.
- Desfazer volta o último passo; refazer o recupera.
- Salvar e reabrir o arquivo traz a figura intacta e editável.
- A figura aparece no relatório e no PDF.
- Arquivos antigos (com foto) continuam abrindo.
- Funciona sem internet; nada é enviado (LGPD); textos do desenho são tratados
  como texto, nunca como código.

## Plano (como será feita)
- O desenho é guardado como uma **lista de elementos** (tipo, posição, tamanho,
  cor, texto). A partir dessa lista o programa gera uma imagem vetorial (SVG,
  formato de imagem feito de formas, que não perde qualidade ao ampliar), usada
  na tela, no relatório e no PDF.
- Os símbolos são desenhos próprios, feitos em código (sem bibliotecas externas).
- O editor abre numa janela sobre a página, com biblioteca à esquerda, área de
  desenho no centro e propriedades embaixo.

## Tarefas
1. Biblioteca de símbolos e desenho da figura a partir da lista.
2. Janela do editor: ferramentas, seleção, mover, tamanho, caneta, ligações.
3. Texto, cores, espessuras, camadas, duplicar, apagar, desfazer/refazer.
4. "Trazer atores do Estágio 1" e "Baixar PNG".
5. Integração com Estágio 2, arquivo, guarda automática e relatório.
6. Exemplo fictício refeito no editor.
7. Testes automáticos e conferência visual.

## Fica para depois
Ligações que acompanham os elementos ao movê-los; várias figuras por estudo;
importar ícones próprios.
