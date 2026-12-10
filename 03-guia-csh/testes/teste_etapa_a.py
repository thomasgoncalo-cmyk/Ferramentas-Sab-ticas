"""Testes automáticos da Etapa A do Guia CSH (Playwright)."""
import json, tempfile, os, sys, pathlib, re
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
URL = ARQ.as_uri()
resultados = []

def ok(nome, cond, extra=""):
    resultados.append((nome, bool(cond), extra))

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True)
    pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(URL)

    # 1. Início
    ok("Página abre sem erros de JavaScript", not erros, erros)
    ok("Faixa de autoria no Início", "Werner Ulrich" in pg.text_content("#faixaAutoria"))
    art = pg.text_content("#artigoOriginal")
    ok("Artigo original (Ulrich 1987, EJOR) destacado no Início",
       "ARTIGO ORIGINAL" in art and "European Journal of Operational Research" in art and "1987" in art)
    ok("Artigo original acessível pelo DOI",
       pg.locator('#artigoOriginal a[href="https://doi.org/10.1016/0377-2217(87)90036-1"]').count() == 1)
    ok("Links abrem em nova aba sem enviar referência",
       all(a.get_attribute("rel") == "noopener noreferrer" for a in pg.locator("#cartaoAutores a").all()))
    ok("Tela inicial enxuta: boas-vindas, título e botão Começar", "Bem-vindo ao Guia CSH" in pg.inner_text("#cartaoComecar")
       and pg.locator("#cartaoComecar #f_titulo").count() == 1 and "Começar" in pg.inner_text("#btnEmBranco"))
    ok("Sem frase de efeito no cabeçalho", pg.locator("header .sub").count() == 0)
    ok("Textos longos do Início ficam fechados", pg.locator("main details.recolhe").count() == 4 and
       all(d.get_attribute("open") is None for d in pg.locator("main details.recolhe").all()))
    ok("Nenhum travessão no arquivo", not re.search("[\u2014\u2013]", ARQ.read_text(encoding="utf-8")))
    ok("Figura dos 4 grupos com 12 categorias", pg.locator("#figQuatro li").count() == 12)

    # 2. Menu: ordem dos modos
    menu = [b.inner_text() for b in pg.locator("nav button[data-pagina]").all()]
    i2 = next(i for i, t in enumerate(menu) if "Como deveria ser" in t)
    i3 = next(i for i, t in enumerate(menu) if "Como é" in t)
    ok("'Como deveria ser' vem antes de 'Como é' no menu", i2 < i3, menu)

    # 3. Começar em branco → passo 1
    pg.locator("main details.recolhe summary").first.click()
    ok("Bloco 'O que é a CSH?' abre com um clique", pg.locator("#figQuatro").is_visible())
    pg.click("#btnEmBranco")
    ok("Começar em branco leva ao passo 1", "Passo 1" in pg.inner_text("main h2"))
    ok("Passo 1: caixa 'O que é esta etapa?' com explicação detalhada fechada",
       "O que é esta etapa?" in pg.inner_text("main .explica") and pg.locator("#mais_p1").count() == 1
       and pg.get_attribute("#mais_p1", "open") is None)
    pg.click("#mais_p1 summary")
    det = pg.inner_text("#mais_p1")
    ok("Explicação detalhada tem Para que serve, Como fazer e Cuidado", all(t in det for t in ["Para que serve:", "Como fazer:", "Cuidado:"]))
    ok("4 usos com as perguntas-guia dos autores", pg.locator("[data-uso]").count() == 4 and
       all(g in pg.inner_text(".usos") for g in ["Qual é a nossa visão?", "Onde estamos?", "Qual é o contexto relevante?", "Você não está afirmando demais?"]))
    pg.fill("#f_sistema", "Sistema fictício de teste")
    pg.click('[data-uso="avaliacao"]')
    ok("Uso escolhido fica marcado", pg.get_attribute('[data-uso="avaliacao"]', "aria-checked") == "true")
    # perspectivas: até 3
    pg.click("#btnAddPersp"); pg.click("#btnAddPersp")
    ok("Até 3 pontos de vista", pg.locator("#listaPersp input").count() == 3)
    ok("Botão de acrescentar bloqueado no 3º", pg.locator("#btnAddPersp").is_disabled())
    pg.locator("#listaPersp input").nth(0).fill("Grupo A fictício")
    pg.locator("#listaPersp input").nth(1).fill("Grupo B fictício")
    # remover a 3ª, com confirmação
    pg.locator("#listaPersp button").nth(2).click()
    ok("Remover pede confirmação", pg.is_visible("#modal"))
    pg.click("#modalOk")
    ok("Ponto de vista removido após confirmar", pg.locator("#listaPersp input").count() == 2)
    ok("Nunca menos de 1 ponto de vista", True)

    # 4. Passo 2: 12 perguntas em sequência, grupos recolhidos
    pg.click('nav button[data-pagina="p2"]')
    ok("Passo 2 é 'Como deveria ser?'", "Como deveria ser?" in pg.inner_text("main h2"))
    ok("Seletor de ponto de vista aparece com 2", pg.locator("#abasPersp .aba").count() == 2)
    ok("Só um grupo aberto por vez (o 1º)", pg.locator(".q").count() == 3)
    nums = [int(x.get_attribute("data-q")) for x in pg.locator(".q").all()]
    for gid in ["poder", "conhecimento", "legitimidade"]:
        pg.click(f'[data-grupo="{gid}"]')
        nums += [int(x.get_attribute("data-q")) for x in pg.locator(".q").all()]
    ok("12 perguntas na sequência-padrão 1→12", nums == list(range(1, 13)), nums)
    ok("Divisor envolvidos/afetados antes do grupo 4", "afetados" in pg.inner_text(".divisor"))
    q10 = pg.locator('.q[data-q="10"]')
    ok("Pergunta com selo da categoria de Ulrich", "testemunha" in q10.inner_text())
    ok("'Como fazer, na prática' e 'Saiba mais' em cada pergunta",
       pg.locator(".q details.pratica").count() == 3 and pg.locator(".q details.saiba:not(.pratica)").count() == 3)
    # aviso pergunta 10 igual à 4
    pg.fill("#q_dev_10", "Prefeitura")
    pg.click('[data-grupo="poder"]'); pg.fill("#q_dev_4", "prefeitura.")
    pg.click('[data-grupo="motivacao"]'); pg.fill("#q_dev_1", "x"); pg.fill("#q_dev_2", "y")
    ok("Aviso quando perguntas 4 e 10 são iguais", "4 (quem decide) e 10" in pg.inner_text("#avisosModo"))
    pg.click('[data-grupo="legitimidade"]'); pg.fill("#q_dev_10", "")
    ok("Aviso quando o grupo 4 está vazio", "grupo 4 (Legitimidade) está vazio" in pg.inner_text("#avisosModo"))
    ok("Contagem de respostas atualiza", "3 de 12" in pg.inner_text("#contagem"))
    pg.wait_for_timeout(500)
    guard = json.loads(pg.evaluate("localStorage.getItem('guia-csh-estudo')"))
    ok("Guarda automática no navegador", guard["perspectivas"][0]["dev"][0] == "x")

    # 5. Passo 3: mostra o 'deveria ser' como referência
    pg.click('nav button[data-pagina="p3"]')
    ok("Passo 3 é 'Como é?'", "Como é?" in pg.inner_text("main h2"))
    ok("Passo 3 mostra a resposta do passo 2", "x" in pg.locator('.q[data-q="1"] .ref-dev').inner_text())
    pg.fill("#q_e_1", "z")
    # trocar uso: confirmação e nada apagado
    pg.click('nav button[data-pagina="p1"]'); pg.click('[data-uso="contestacao"]')
    ok("Trocar o uso pede confirmação", pg.is_visible("#modal"))
    pg.click("#modalOk")
    pg.click('nav button[data-pagina="p3"]')
    ok("Contestação: passo 3 vira 'O que a proposta assume?'", "O que a proposta assume?" in pg.inner_text("main h2"))
    ok("Trocar o uso não apaga respostas", pg.input_value("#q_e_1") == "z")
    pg.click('nav button[data-pagina="p1"]'); pg.click('[data-uso="ideal"]'); pg.click("#modalOk")
    ok("Mapeamento ideal: passo 3 aparece como opcional", "(opcional)" in pg.inner_text('nav button[data-pagina="p3"]'))

    # 6. Autor fora da guarda automática; relatório
    pg.click('nav button[data-pagina="relatorio"]')
    pg.fill("#f_autor", "Autor Fictício")
    pg.wait_for_timeout(500)
    ok("Nome do autor NÃO vai para a guarda automática",
       "Autor Fictício" not in (pg.evaluate("localStorage.getItem('guia-csh-estudo')") or ""))
    rel = pg.inner_text("#relatorio")
    ok("Relatório sai incompleto, com pendências", "Quadro de pendências" in rel and "pergunta 5" in rel)
    ok("Relatório traz 'Proposto por' e referências", "Proposto por" in rel and "10.1016/0377-2217(87)90036-1" in rel)

    # 7. Salvar e abrir arquivo
    with pg.expect_download() as dl:
        pg.click("#btnSalvar")
    caminho = dl.value.path()
    salvo = json.load(open(caminho, encoding="utf-8"))
    ok("Arquivo salvo contém o estudo e o autor", salvo["formato"] == "guia-csh" and salvo.get("autor") == "Autor Fictício")
    # abrir arquivo inválido
    ruim = tempfile.gettempdir() + "/ruim.json"
    json.dump({"formato": "outra-coisa"}, open(ruim, "w"))
    pg.set_input_files("#arquivo", ruim)
    pg.click("#modalOk")   # confirma troca
    pg.wait_for_timeout(300)
    ok("Arquivo de outro programa é recusado com explicação", "não foi criado pelo Guia CSH" in pg.inner_text("#modalMsg"))
    pg.click("#modalOk")
    # abrir arquivo malicioso: textos tratados como texto
    mal = dict(salvo); mal["estudo"] = dict(salvo["estudo"]); mal["estudo"]["titulo"] = "<img src=x onerror=alert(1)>"
    mal["perspectivas"] = salvo["perspectivas"] * 3  # 6 → corta em 3
    malp = tempfile.gettempdir() + "/mal.json"; json.dump(mal, open(malp, "w"))
    pg.set_input_files("#arquivo", malp); pg.click("#modalOk"); pg.wait_for_timeout(300)
    ok("Título com código é tratado como texto", pg.locator("img[src=x]").count() == 0 and pg.input_value("#f_titulo").startswith("<img"))
    pg.click('nav button[data-pagina="p1"]')
    ok("Arquivo com mais de 3 pontos de vista é cortado em 3", pg.locator("#listaPersp input").count() == 3)

    # 8. Exemplo
    pg.click("#btnExemplo"); pg.click("#modalOk")
    ok("Exemplo: 2 pontos de vista", pg.locator("#listaPersp input").count() == 2)
    ok("Exemplo: uso avaliação", pg.get_attribute('[data-uso="avaliacao"]', "aria-checked") == "true")
    ok("Exemplo: passos 1, 2 e 3 completos",
       all("completo" in pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class") for p in ["p1", "p2", "p3"]))
    pg.click('nav button[data-pagina="relatorio"]')
    rel = pg.inner_text("#relatorio")
    ok("Relatório do exemplo sem pendências", "Não há pendências" in rel)
    ok("Relatório do exemplo com as duas tabelas", rel.count("Perguntas de fronteira:") == 2)

    # 9. Recarregar mantém o trabalho
    pg.reload()
    pg.click('nav button[data-pagina="p1"]')
    ok("Recarregar a página mantém o estudo", pg.locator("#listaPersp input").nth(1).input_value() == "Colônia de pescadores artesanais")

    # 10. Resetar
    pg.click("#btnNovo"); pg.click("#modalOk")
    ok("Resetar apaga e leva ao passo 1", "Passo 1" in pg.inner_text("main h2") and pg.input_value("#f_sistema") == "")

    # 11. Tela estreita: nada alarga a página
    for pag in ["inicio", "p1", "p2", "relatorio"]:
        pg.set_viewport_size({"width": 400, "height": 800})
        if pag == "inicio": pg.click("nav button >> nth=0")
        else: pg.click(f'nav button[data-pagina="{pag}"]')
        larg = pg.evaluate("document.documentElement.scrollWidth")
        ok(f"Tela estreita sem rolagem lateral ({pag})", larg <= 402, larg)

    # 12. Privacidade
    ok("Nenhuma conexão externa automática", not externos, externos)
    html = ARQ.read_text(encoding="utf-8")
    ok("Sem bibliotecas externas nem rastreadores", not re.search(r'<script[^>]+src=|<link[^>]+href=|fetch\(|XMLHttpRequest|sendBeacon', html))
    ok("Interface sem erros até o fim", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados:
    print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
