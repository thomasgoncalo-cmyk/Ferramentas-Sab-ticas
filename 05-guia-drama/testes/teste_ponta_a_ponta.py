"""Teste de ponta a ponta do Guia Drama Theory: um caso novo, digitado do zero
(coleta seletiva no município fictício de Vila Nova), com as telas e os
relatórios guardados na pasta indicada.
Uso: python teste_ponta_a_ponta.py [pasta-de-saida]"""
import sys, json, pathlib, zipfile, tempfile
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
SAIDA = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()); SAIDA.mkdir(parents=True, exist_ok=True)
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    pg = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}).new_page()
    erros = []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.goto(ARQ.as_uri())
    def foto(nome): pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(250); pg.screenshot(path=str(SAIDA / nome), full_page=True)
    def ir(p): pg.click(f'nav button[data-pagina="{p}"]')
    def bola(p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")

    pg.fill("#f_titulo", "Coleta seletiva em Vila Nova (caso fictício)")
    foto("01-inicio.png")
    pg.click("#btnEmBranco")
    pg.fill("#c_episodio", "A cooperativa de catadores ameaça parar a triagem se a Prefeitura não pagar por tonelada. A Prefeitura estuda passar a coleta seletiva para a empresa de limpeza urbana.")
    pg.fill("#c_momento", "A votação do orçamento municipal, no fim do mês.")
    pg.click("#c_fase_aquecimento")
    ok("Etapa 1 preenchida", "completo" in bola("e1"))
    foto("02-etapa1.png")

    ir("e2")
    for nome, quer in [("Cooperativa de Catadores", "ser paga pelo serviço ambiental"), ("Prefeitura", "cumprir a lei de resíduos sem estourar o orçamento"), ("Empresa de Limpeza Urbana", "ampliar o contrato")]:
        pg.fill("#pers_novo", nome); pg.click("#btnAddPers")
    for i, q in enumerate(["ser paga pelo serviço ambiental", "cumprir a lei de resíduos sem estourar o orçamento", "ampliar o contrato"], 1): pg.fill(f"#pers_quer_{i}", q)
    pg.fill("#c_afetados", "Moradores; catadores autônomos; aterro sanitário")
    ip = pg.locator("#c_vista")
    ok("Etapa 2 com 3 personagens", "completo" in bola("e2"))
    foto("03-etapa2.png")

    ir("e1"); pg.select_option("#c_vista", label="Cooperativa de Catadores")
    ir("e3")
    for N, ops in [(1, ["Parar a triagem?", "Aceitar o pagamento por tonelada abaixo do pedido?"]), (2, ["Pagar por tonelada triada?", "Contratar a empresa para a coleta seletiva?"]), (3, ["Assumir a coleta seletiva?"])]:
        for o in ops: pg.fill(f"#opc_novo_{N}", o); pg.click(f"#btnAddOpc_{N}")
    ok("Etapa 3 com 5 opções", "completo" in bola("e3") and pg.locator("table.quadro tbody tr").count() == 8)
    foto("04-etapa3.png")

    ir("e4")
    # opções: 1 parar triagem (C), 2 aceitar abaixo (C), 3 pagar tonelada (P), 4 contratar empresa (P), 5 assumir (E)
    P = {1: ["n", "n", "s", "n", "n"], 2: ["n", "s", "n", "?", "?"], 3: ["?", "?", "n", "s", "s"]}
    for N, ms in P.items():
        for K, m in enumerate(ms, 1): pg.select_option(f"#pos_{N}_{K}", m)
    pg.click("#btnRascunho")
    pg.select_option("#fut_1", "s"); pg.select_option("#fut_2", "n"); pg.select_option("#fut_4", "s")
    ok("Etapa 4 completa e com confronto", "completo" in bola("e4") and "Há confronto" in pg.inner_text("#acordo"))
    foto("05-etapa4.png")

    ir("e5")
    # Cooperativa: própria > futuro ameaçado > Prefeitura > Empresa
    pg.click("#desce_1_2"); pg.click("#okPref_1")
    # Prefeitura: própria > Cooperativa > futuro ameaçado > Empresa (paga mais, mas evita a briga)
    pg.click("#okPref_2")
    pg.click("#okPref_3")
    pg.select_option("#duv_2_1", "consegue") if pg.locator("#duv_2_1").count() else None
    ok("Etapa 5 completa", "completo" in bola("e5"))
    foto("06-etapa5.png")

    ir("e6")
    n = pg.locator(".dil-card[data-chave]").count()
    ok("Etapa 6: a ferramenta sugere dilemas", n >= 2, pg.evaluate("DRAMA_TESTE.dilemas()"))
    for i in range(1, n + 1): pg.click(f"#dilSim_{i}" if i < n else f"#dilNao_{i}")
    ok("Etapa 6 completa (todos confirmados ou descartados)", "completo" in bola("e6"))
    foto("07-etapa6.png")

    ir("e7")
    k = pg.locator(".dil-card[id^=sai_]").count()
    for i in range(1, k + 1): pg.click(f"#saida_{i}_1")
    pg.fill("#plano_acoes", "Propor pagamento por tonelada em etapas, com meta de triagem e apoio do Ministério Público como mediador.")
    pg.fill("#plano_msg", "À Prefeitura: o custo de parar a triagem é maior no aterro. À Empresa: a cooperativa pode ser parceira na triagem.")
    pg.fill("#plano_sinais", "A pauta da votação do orçamento; reuniões da Prefeitura com a Empresa.")
    pg.fill("#conclusao", "A ameaça de parar a triagem pesa pouco enquanto a Prefeitura acredita que a Empresa assume o serviço. A saída mais promissora é tornar a cooperativa parte da solução.")
    ok("Etapa 7 completa", "completo" in bola("e7"))
    pg.click("#btnNovaCena")
    ir("e3"); pg.fill("#opc_novo_2", "Pagar por tonelada em etapas, com meta?"); pg.click("#btnAddOpc_2")
    ir("e4"); pg.select_option("#pos_1_6", "s"); pg.select_option("#pos_2_6", "s"); pg.select_option("#pos_3_6", "?"); pg.select_option("#fut_6", "n")
    pg.select_option("#pos_1_3", "?"); pg.select_option("#pos_2_2", "?")
    ir("e7"); pg.fill("#cenaNome", "Cena 2: pagamento em etapas")
    ok("Nova cena com comparação", pg.locator("#comparar_1 td.mudou").count() >= 1)
    foto("08-etapa7.png")

    ir("relatorio")
    pg.fill("#f_autor", "Equipe de teste")
    foto("09-relatorio-tela.png")
    (SAIDA / "relatorio-caso.pdf").write_bytes(pg.pdf(format="A4", print_background=True))
    with pg.expect_download() as d: pg.click("#btnWord")
    d.value.save_as(SAIDA / "relatorio-caso.docx")
    z = zipfile.ZipFile(SAIDA / "relatorio-caso.docx"); doc = z.read("word/document.xml").decode("utf-8")
    ok("Relatório em Word com tabelas e títulos", doc.count("<w:tbl>") >= 8 and 'w:val="Heading1"' in doc)
    ok("Relatório traz as duas cenas", "Cena 2: pagamento em etapas" in pg.inner_text("#relatorio"))
    with pg.expect_download() as d: pg.click("#btnSalvar")
    d.value.save_as(SAIDA / "estudo-caso.drama.json")
    dados = json.loads((SAIDA / "estudo-caso.drama.json").read_text(encoding="utf-8"))
    ok("Arquivo do estudo salvo com 2 cenas e o autor", len(dados["cenas"]) == 2 and dados.get("autor") == "Equipe de teste")
    ok("Sem erros no console", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados:
    print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados. Arquivos em {SAIDA}")
