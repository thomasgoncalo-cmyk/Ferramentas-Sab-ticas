"""Teste de ponta a ponta do Guia SCA (Playwright).

Preenche pela tela, do zero, um caso fictício novo (uma cooperativa de
castanha de caju), passa pelos 4 modos, gera o relatório em PDF e em Word e
guarda imagens das telas.

Uso: python teste_ponta_a_ponta.py [pasta-de-saida]
"""
import sys, pathlib, zipfile, re
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
SAIDA = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent / "saida")
SAIDA.mkdir(parents=True, exist_ok=True)
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}, locale="pt-BR")
    pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(ARQ.as_uri())
    pg.screenshot(path=str(SAIDA / "01-inicio.png"), full_page=True)

    # Início
    pg.fill("#f_titulo", "Cooperativa Caju Forte: próximos passos (caso fictício)")
    pg.click("#btnEmBranco")

    # Modo 1: perguntas, ligações e foco
    areas = [("BENEFICIAR", "Onde beneficiar a castanha?", True, True),
             ("MERCADO", "Para quem vender?", False, True),
             ("SELO", "Buscar certificação orgânica?", True, False),
             ("CAPITAL", "Como financiar o investimento?", False, False)]
    for i, (r, p, u, imp) in enumerate(areas, 1):
        pg.click("#btnAddArea"); pg.fill(f"#a_rot_{i}", r); pg.fill(f"#a_perg_{i}", p)
        if u: pg.check(f"#a_urg_{i}")
        if imp: pg.check(f"#a_imp_{i}")
    for lig in ["1-2", "2-3", "1-4", "1-3"]:
        pg.click(f'[data-lig="{lig}"]')
    ok("Sugestão de foco: BENEFICIAR, MERCADO, SELO", "BENEFICIAR, MERCADO, SELO" in pg.inner_text("#sugestaoFoco"), pg.inner_text("#sugestaoFoco"))
    pg.click("#btnSugestao")
    ok("Modo 1 completo", "completo" in pg.get_attribute('nav button[data-pagina="m1"] .bola', "class"))
    pg.screenshot(path=str(SAIDA / "02-modo1.png"), full_page=True)

    # Modo 2: respostas e o que não combina
    pg.click('nav button[data-pagina="m2"]')
    opcoes = {1: ["Unidade própria da cooperativa", "Fábrica parceira (fictícia)"],
              2: ["Feiras e mercado local", "Exportação", "Merenda escolar (compra pública)"],
              3: ["Sim, começar agora", "Não por enquanto"]}
    for na, ops in opcoes.items():
        for k, t in enumerate(ops, 1):
            pg.click(f'[data-add-op="{na}"]'); pg.fill(f"#op_{na}_{k}", t)
    pg.click('[data-cel="2.2-3.2"]')                                   # exportação sem selo: não combina
    pg.click('[data-cel="1.2-2.3"]'); pg.click('[data-cel="1.2-2.3"]')  # fábrica parceira e merenda: talvez
    pg.click('[data-cel="1.1-3.1"]'); pg.click('[data-cel="1.1-3.1"]')  # unidade própria e selo agora: talvez
    cont = pg.inner_text("#contagem")
    # 2 x 3 x 2 = 12; sem (exportação, não) saem 2 → 10; dúvidas: fábrica+merenda (2) e própria+selo (3), sem sobreposição → 5
    ok("Modo 2: 12 combinações → 10 possíveis (5 com dúvida)", "12 combinações no total → 10 possíveis (5 com dúvida)" in cont, cont)
    pg.screenshot(path=str(SAIDA / "03-modo2.png"), full_page=True)

    # Modo 3: critérios, finalistas, avaliação, frente a frente, incertezas
    pg.click('nav button[data-pagina="m3"]')
    for i, c in enumerate(["Renda para os cooperados", "Risco financeiro", "Tempo até começar"], 1):
        pg.click("#btnAddCrit"); pg.fill(f"#cr_nome_{i}", c)
    for n in [1, 3, 6]: pg.check(f"#fin_{n}")
    notas = {1: [4, 5, 3], 2: [3, 4, 2], 3: [3, 2, 4]}
    for ci, linha in notas.items():
        for j, n in enumerate([1, 3, 6]):
            pg.select_option(f"#nota_{ci}_{n}", str(linha[j]))
    pg.fill("#com_1_1", "preço melhor com o selo")
    pg.click('[data-fr="1"] [data-melhor="a"]'); pg.select_option("#conf_1", "alguma")
    pg.click('[data-fr="2"] [data-melhor="b"]'); pg.select_option("#conf_2", "certeza")
    pg.click('[data-fr="3"] [data-melhor="igual"]'); pg.select_option("#conf_3", "muita")
    pg.fill("#frConclusao", "O caminho X rende mais, mas o Y arrisca menos. Falta saber o preço da exportação.")
    incs = [("UE", "Qual o preço da castanha certificada na exportação?", "MERCADO: Para quem vender?", "alta", "Pedir cotação a duas exportadoras fictícias."),
            ("UV", "Os cooperados aceitam mais risco em troca de mais renda?", "", "alta", ""),
            ("UR", "O banco vai liberar a linha de crédito rural este ano?", "CAPITAL: Como financiar o investimento?", "media", "Reunião com a agência fictícia.")]
    for i, (t, d, a, imp, como) in enumerate(incs, 1):
        pg.click("#btnAddInc"); pg.click(f'[data-inc="{i}"] [data-tipo="{t}"]'); pg.fill(f"#inc_desc_{i}", d)
        if a: pg.select_option(f"#inc_area_{i}", label=a)
        pg.select_option(f"#inc_imp_{i}", imp)
        if como: pg.fill(f"#inc_como_{i}", como)
    ok("Modo 3 completo", "completo" in pg.get_attribute('nav button[data-pagina="m3"] .bola', "class"))
    pg.screenshot(path=str(SAIDA / "04-modo3.png"), full_page=True)

    # Modo 4: pacote de compromissos
    pg.click('nav button[data-pagina="m4"]')
    ok("Resumo antes: 2 incertezas altas sem investigação", pg.inner_text("#resAltas b") == "2")
    pg.click("#btnPuxar")
    ok("Incertezas trazidas: 0 altas sem investigação", pg.inner_text("#resAltas b") == "0")
    # linhas: 1 BENEFICIAR, 2 MERCADO, 3 SELO, 4 CAPITAL, 5 Geral
    pg.fill("#pk_agora_1", "Reformar a unidade própria para a safra de 2027.")
    pg.fill("#pk_contingencia_1", "Se a reforma atrasar, beneficiar na fábrica parceira.")
    pg.fill("#pk_agora_2", "Manter as feiras e entrar na compra pública da merenda.")
    pg.fill("#pk_depois_2", "Decidir sobre a exportação com a cotação em mãos.")
    pg.fill("#pk_rever_2", "2027-04-15")
    pg.fill("#pk_depois_3", "Decidir pela certificação depois da cotação.")
    pg.fill("#pk_rever_3", "2027-04-15")
    for r, resp, prazo in [(1, "Diretoria de produção da cooperativa", "8 meses"), (2, "Diretoria comercial", "3 meses"),
                           (3, "Assembleia da cooperativa", "abril de 2027"), (4, "Diretoria financeira", "60 dias"), (5, "Diretoria", "próxima assembleia")]:
        if pg.locator(f"#pk_resp_{r}").count():
            pg.fill(f"#pk_resp_{r}", resp); pg.fill(f"#pk_prazo_{r}", prazo)
    ok("Modo 4 completo", "completo" in pg.get_attribute('nav button[data-pagina="m4"] .bola', "class"))
    ok("Resumo: 2 agora, 2 depois", pg.inner_text("#resAgora b") == "2" and pg.inner_text("#resDepois b") == "2")
    pg.screenshot(path=str(SAIDA / "05-modo4.png"), full_page=True)

    # Relatório
    pg.click('nav button[data-pagina="relatorio"]')
    pg.fill("#f_autor", "Equipe fictícia de extensão")
    pg.fill("#f_inst", "Universidade do Sertão Imaginário (fictícia)")
    rel = pg.inner_text("#relatorio")
    ok("Relatório sem pendências", "Não há pendências." in rel)
    ok("Relatório traz o caso digitado", all(x in rel for x in ["Cooperativa Caju Forte", "Exportação", "Pedir cotação", "Revisitar em: 15/04/2027"]))
    pg.screenshot(path=str(SAIDA / "06-relatorio-tela.png"), full_page=False)
    pg.emulate_media(media="print")
    pg.pdf(path=str(SAIDA / "relatorio-caju.pdf"), format="A4", print_background=True)
    pg.emulate_media(media="screen")
    tam = (SAIDA / "relatorio-caju.pdf").stat().st_size
    ok("PDF gerado", tam > 20000, tam)
    with pg.expect_download() as dlw:
        pg.click("#btnWord")
    destino = SAIDA / "relatorio-caju.docx"
    dlw.value.save_as(str(destino))
    z = zipfile.ZipFile(destino); doc = z.read("word/document.xml").decode("utf-8")
    ok("Word: títulos, tabelas e figuras", 'w:val="Heading1"' in doc and doc.count("<w:tbl>") >= 8 and len([n for n in z.namelist() if n.startswith("word/media/")]) == 2)
    ok("Word: autor na capa e texto do caso", "Equipe fictícia de extensão" in doc and "Fábrica parceira" in doc)
    with pg.expect_download() as dl:
        pg.click("#btnSalvar")
    dl.value.save_as(str(SAIDA / "estudo-caju.sca.json"))
    ok("Nenhuma conexão externa", not externos, externos)
    ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados:
    print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados. Arquivos em {SAIDA}")
sys.exit(1 if falhas else 0)
