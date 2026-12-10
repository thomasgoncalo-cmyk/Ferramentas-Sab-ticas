"""Testes automáticos da Etapa B do Guia CSH (Playwright)."""
import json, tempfile, sys, pathlib, re
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
URL = ARQ.as_uri()
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True)
    pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(URL)
    menu = pg.inner_text("nav")
    ok("Passos 4 e 5 disponíveis (sem 'em breve')", "Etapa B" not in menu and "em breve" not in pg.inner_text("main"))

    # ---- estudo em branco ----
    pg.click("#btnEmBranco")
    pg.fill("#f_sistema", "Sistema fictício"); pg.click('[data-uso="avaliacao"]')
    pg.click('nav button[data-pagina="p4"]')
    ok("Passo 4 sem dados avisa para responder os passos 2 e 3", "Responda os passos 2 e 3" in pg.inner_text("#resumoP4"))
    ok("Mapa das fronteiras com 12 quadradinhos", pg.locator("#mapaP4 svg rect[stroke-width='2']").count() == 12)
    ok("Sem dados, nenhum botão de comparação", pg.locator('[data-acao="sim"]').count() == 0)
    # responde q1 nos dois modos e q2 só no 'deveria ser'
    pg.click('nav button[data-pagina="p2"]'); pg.fill("#q_dev_1", "Deveria A"); pg.fill("#q_dev_2", "Deveria B")
    pg.click('nav button[data-pagina="p3"]'); pg.fill("#q_e_1", "É A")
    pg.click('nav button[data-pagina="p4"]')
    ok("Comparação só aparece com os dois modos", pg.locator('[data-q="1"] [data-acao="nao"]').count() == 1 and pg.locator('[data-q="2"] [data-acao="nao"]').count() == 0)
    ok("Pergunta com um modo só explica o que falta", "responda esta pergunta nos dois modos" in pg.locator('[data-q="2"]').inner_text())
    pg.click('[data-q="1"] [data-acao="nao"]')
    ok("'Não coincidem' abre o campo da questão em aberto", pg.locator("#ab_1").count() == 1)
    ok("Cartão fica vermelho", "nao" in pg.get_attribute('[data-q="1"]', "class"))
    ok("Mapa mostra ≠", "≠" in pg.inner_html("#mapaP4"))
    ok("Resumo conta 1 questão em aberto", "1 questão em aberto" in pg.inner_text("#contagemP4"))
    pg.fill("#ab_1", "Questão fictícia em aberto")
    pg.click('[data-q="1"] [data-acao="nao"]')
    ok("Clicar de novo desfaz a marcação", pg.locator("#ab_1").count() == 0 and "a comparar" in pg.inner_text("#contagemP4"))
    pg.click('[data-q="1"] [data-acao="sim"]')
    ok("'Coincidem' deixa o cartão verde", "sim" in pg.get_attribute('[data-q="1"]', "class") and "=" in pg.inner_html("#mapaP4"))
    ok("Sem escala nem pontuação (só dois botões)", pg.locator('[data-q="1"] button.escolha').count() == 2)
    # apagar um modo zera a comparação
    pg.click('nav button[data-pagina="p3"]'); pg.fill("#q_e_1", "")
    ok("Apagar um modo avisa que a comparação voltou a vazio", "voltou a “sem resposta”" in pg.inner_text("#avisoLocal"))
    pg.wait_for_timeout(400)
    est = json.loads(pg.evaluate("localStorage.getItem('guia-csh-estudo')"))
    ok("Comparação zerada no estudo guardado", est["perspectivas"][0]["coincide"][0] is None)
    pg.fill("#q_e_1", "É A de novo")
    pg.click('nav button[data-pagina="p4"]'); pg.click('[data-q="1"] [data-acao="nao"]'); pg.fill("#ab_1", "Aberto 1")

    # ---- passo 5: os 4 usos ----
    pg.click('nav button[data-pagina="p5"]')
    ok("Passo 5 leva o nome do uso", "Avaliar a situação atual" in pg.inner_text("main h2") and "5. Avaliar" in pg.inner_text("nav"))
    ok("Avaliação: questão em aberto com 3 opções", pg.locator('[data-q="1"] [data-rev]').count() == 3)
    pg.click('[data-q="1"] [data-rev="discussao"]')
    ok("Avaliação: opção fica marcada", pg.get_attribute('[data-q="1"] [data-rev="discussao"]', "aria-pressed") == "true")
    ok("Passo 5 completo na avaliação", "completo" in pg.get_attribute('nav button[data-pagina="p5"] .bola', "class"))
    pg.click('nav button[data-pagina="p1"]'); pg.click('[data-uso="reenquadramento"]'); pg.click("#modalOk")
    pg.click('nav button[data-pagina="p5"]')
    ok("Reenquadramento: recorte alternativo e o que mudaria", pg.locator("#rc_1").count() == 1 and pg.locator("#ef_1").count() == 1)
    pg.click('nav button[data-pagina="p1"]'); pg.click('[data-uso="contestacao"]'); pg.click("#modalOk")
    pg.click('nav button[data-pagina="p5"]')
    pg.click('[data-modelo="1"]')
    arg = pg.input_value("#ar_1")
    ok("Contestação: modelo de frase usa as respostas", "A proposta assume que É A de novo" in arg and "deveria A" in arg)
    ok("Contestação: 'Saiba mais' sobre o emprego polêmico", "emprego polêmico" in pg.inner_text("main"))
    pg.click('nav button[data-pagina="p1"]'); pg.click('[data-uso="ideal"]'); pg.click("#modalOk")
    pg.click('nav button[data-pagina="p5"]')
    ok("Mapeamento ideal: síntese da visão", pg.locator("#f_visao").count() == 1)
    pg.fill("#f_visao", "Visão fictícia")
    pg.click('nav button[data-pagina="p1"]'); pg.click('[data-uso="avaliacao"]'); pg.click("#modalOk")
    pg.click('nav button[data-pagina="p5"]')
    ok("Trocar de uso não apaga o que foi feito", pg.get_attribute('[data-q="1"] [data-rev="discussao"]', "aria-pressed") == "true")
    ok("Só 1 ponto de vista: sem tabela entre pontos de vista", pg.click('nav button[data-pagina="p4"]') or pg.locator("#entrePersp").count() == 0)

    # ---- exemplo completo ----
    pg.click("#btnExemplo"); pg.click("#modalOk")
    ok("Exemplo: passos 1 a 5 completos",
       all("completo" in pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class") for p in ["p1","p2","p3","p4","p5"]))
    pg.click('nav button[data-pagina="p4"]')
    svg = pg.inner_html("#mapaP4")
    ok("Exemplo (porto): 2 coincidem e 10 em aberto", "10 questões em aberto" in pg.inner_text("#contagemP4") and "2 coincidem" in pg.inner_text("#contagemP4"))
    ok("Tabela entre pontos de vista com 12 linhas", pg.locator("#entrePersp tbody tr").count() == 12)
    ok("Divergências marcadas no exemplo", "11 perguntas marcadas" in pg.inner_text("#contaDiv"))
    pg.locator("#div_2").check()
    ok("Marcar divergência atualiza a contagem", "12 perguntas marcadas" in pg.inner_text("#contaDiv"))
    pg.locator("#abasPersp .aba").nth(1).click()
    ok("Exemplo (pescadores): 12 em aberto", "12 questões em aberto" in pg.inner_text("#contagemP4"))
    pg.click('nav button[data-pagina="relatorio"]')
    rel = pg.inner_text("#relatorio")
    ok("Relatório: capítulos 4 e 5", "4. Os modos coincidem?" in rel and "5. Conforme o uso: avaliar a situação atual" in rel)
    ok("Relatório: mapas das fronteiras como figuras numeradas", "Figura 1: Mapa das fronteiras" in rel and "Figura 2: Mapa das fronteiras" in rel)
    ok("Relatório: tabelas de questões em aberto", rel.count("Questões de fronteira em aberto:") == 2)
    ok("Relatório: entre pontos de vista", "Entre pontos de vista" in rel)
    ok("Relatório: decisões da avaliação", "Rever o “é”?" in rel and "Em discussão" in rel)
    ok("Relatório do exemplo sem pendências", "Não há pendências." in rel)
    ok("Relatório: mapa em SVG dentro do PDF", pg.locator("#relatorio svg").count() == 2)

    # ---- relatório em Word (.docx) ----
    import zipfile
    with pg.expect_download() as dlw:
        pg.click("#btnWord")
    ok("Word: nome do arquivo termina em -relatorio.docx", dlw.value.suggested_filename.endswith("-relatorio.docx"), dlw.value.suggested_filename)
    zw = zipfile.ZipFile(dlw.value.path())
    docw = zw.read("word/document.xml").decode("utf-8")
    ok("Word: arquivo zip íntegro", zw.testzip() is None)
    ok("Word: títulos com estilos Título 1 e Título 2", 'w:val="Heading1"' in docw and 'w:val="Heading2"' in docw)
    ok("Word: tabelas de verdade", docw.count("<w:tbl>") == pg.locator("#relatorio table").count(), docw.count("<w:tbl>"))
    ok("Word: os 2 mapas das fronteiras como imagens", len([n for n in zw.namelist() if n.startswith("word/media/")]) == 2)
    ok("Word: legendas com o estilo Legenda", 'w:val="Caption"' in docw and "Figura 2: Mapa das fronteiras" in docw)
    ok("Word: sem travessões", "\u2014" not in docw and "\u2013" not in docw)

    # ---- arquivo: ida e volta ----
    with pg.expect_download() as dl:
        pg.click("#btnSalvar")
    salvo = json.load(open(dl.value.path(), encoding="utf-8"))
    p0 = salvo["perspectivas"][0]
    ok("Arquivo guarda comparação, avaliação e divergências",
       p0["coincide"][1] is True and p0["coincide"][0] is False and p0["revisar"][3] == "discussao" and salvo["divergem"][1] is True)
    salvo["perspectivas"][0]["revisar"][0] = "<script>"
    salvo["perspectivas"][0]["coincide"][2] = "talvez"
    caminho = tempfile.gettempdir() + "/b.json"; json.dump(salvo, open(caminho, "w"))
    pg.set_input_files("#arquivo", caminho); pg.click("#modalOk"); pg.wait_for_timeout(300)
    est = json.loads(pg.evaluate("localStorage.getItem('guia-csh-estudo')"))
    ok("Valores inválidos no arquivo são descartados",
       est["perspectivas"][0]["revisar"][0] == "" and est["perspectivas"][0]["coincide"][2] is None)
    ok("Arquivo reaberto mantém as divergências", est["divergem"][1] is True)

    # ---- tela estreita ----
    pg.click("#btnExemplo"); pg.click("#modalOk")
    pg.set_viewport_size({"width": 400, "height": 800})
    for pag in ["p4", "p5", "relatorio"]:
        pg.click(f'nav button[data-pagina="{pag}"]')
        larg = pg.evaluate("document.documentElement.scrollWidth")
        ok(f"Tela estreita sem rolagem lateral ({pag})", larg <= 402, larg)

    ok("Nenhuma conexão externa automática", not externos, externos)
    ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados:
    print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
