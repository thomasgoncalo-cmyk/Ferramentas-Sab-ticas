"""Teste de ponta a ponta do Guia IBIS (Playwright).

Preenche pela tela, do zero, um caso fictício novo (uma associação de bairro
que discute o que fazer com um terreno vazio), parte dele no modo reunião,
passa pelas 7 etapas, gera o relatório em PDF e em Word e guarda imagens das
telas. Mostra que a ferramenta serve para qualquer discussão.

Uso: python teste_ponta_a_ponta.py [pasta-de-saida]
"""
import sys, pathlib, zipfile
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
SAIDA = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent / "saida")
SAIDA.mkdir(parents=True, exist_ok=True)
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))
def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}, locale="pt-BR", device_scale_factor=1.5)
    pg = ctx.new_page(); pg.set_default_timeout(8000); erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    op = lambda x: pg.click(f'[data-op="{x}"]')
    est = lambda: pg.evaluate("JSON.parse(JSON.stringify(IBIS_TESTE.estado()))")
    sin = lambda: pg.evaluate("IBIS_TESTE.sinais()")
    foto = lambda n: pg.screenshot(path=str(SAIDA / n), full_page=True)
    def add(pre, *l):
        for x in l: pg.fill(f"#{pre}_novo", x); pg.click(f"#btnAdd_{pre}")
    def mapa():
        e = est()["pecas"]; c = {p["id"]: p["t"] + str(p["n"]) for p in e}
        return {c[p["id"]]: c.get(p["pai"], "raiz") for p in e}
    pg.goto(ARQ.as_uri()); foto("01-inicio.png")
    pg.fill("#f_titulo", "O terreno vazio da Vila Esperança (caso fictício)"); pg.click("#btnEmBranco")

    pg.fill("#c_assunto", "O terreno ao lado do posto está abandonado há anos."); add("raiz", "Devemos fazer uma horta ou vender o terreno?")
    pg.click('[data-abrir="P1"]'); pg.fill("#ab_perg", "O que devemos fazer com o terreno vazio?"); pg.fill("#ab_sol", "Horta comunitária\nVender o terreno"); pg.click("#modalOk"); pg.wait_for_timeout(80)
    add("part", "Diretoria da associação", "Moradores", "Posto de saúde"); op("modo-reuniao"); op("serve_aberta-sim"); op("serve_conversa-sim")
    ok("Etapa 1 completa", "completo" in bola(pg, "e1"), bola(pg, "e1")); foto("02-etapa1.png")

    ir("e2"); pg.click('[data-tipo="criterio"]'); add("perg", "O que uma boa solução precisa garantir?"); pg.click('[data-tipo="quem"]'); add("perg", "Quem mais usa a rua do terreno?")
    ok("Etapa 2 completa", "completo" in bola(pg, "e2"), bola(pg, "e2")); foto("03-etapa2.png")

    pg.click("#btnReuniao"); K = pg.keyboard; pg.focus("#rn_txt")
    for x in ["@P2 ! Servir a todas as idades", "@P2 ! Caber no que a associação arrecada", "@P3 ! Crianças da escola", "@R1 + Já há moradores com mudas", "@R1 - Falta água no terreno", "@A2 ? Quanto custa ligar a água?", "@R2 + Paga as dívidas da associação", "@R2 - Não volta mais", "@P1 ! Quadra de esportes", "# E a iluminação da rua?"]:
        if x.startswith("@"): a, x = x.split(" ", 1); K.type(a + " ")
        K.type(x); K.press("Enter")
    pg.wait_for_timeout(100); pg.screenshot(path=str(SAIDA / "04-modo-reuniao.png")); K.press("Escape")
    ok("Modo reunião: as 14 peças e ligações conferidas à mão", mapa() == {"P1": "raiz", "R1": "P1", "R2": "P1", "P2": "P1", "P3": "P1", "R3": "P2", "R4": "P2", "R5": "P3", "A1": "R1", "A2": "R1", "P4": "A2", "A3": "R2", "A4": "R2", "R6": "P1"}, mapa())
    ir("e3"); ok("Etapa 3 preenchida", "vazio" not in bola(pg, "e3")); foto("05-etapa3.png")
    ir("e4"); pg.select_option("#r4_qual", label="R6. Quadra de esportes"); pg.fill("#arg_novo_pro", "A escola não tem quadra"); pg.click("#btnAdd_pro")
    pg.select_option("#orig_A5", "dado"); pg.fill("#fonte_A5", "Direção da escola"); ok("Etapa 4 preenchida", "vazio" not in bola(pg, "e4")); foto("06-etapa4.png")

    ir("e5"); ok("Sinais conferidos à mão, antes de decidir", sin() == ["C1 P4", "C4 R6", "C8"], sin())
    for c in ["R1", "R2", "P2", "P3", "R6"]:
        pg.click(f"#ramo_{c} summary") if not pg.evaluate(f"document.querySelector('#ramo_{c}').open") else None
        op(f"val_{c}-certo")
    pg.click('[data-encaixar="1"]') if pg.locator('[data-encaixar="1"]').count() else pg.locator("[data-encaixar]").first.click()
    pg.select_option("#en_t", "P"); pg.click("#modalOk"); pg.wait_for_timeout(80); ok("Nota encaixada como pergunta", mapa().get("P5") == "P1" and est()["notas"] == [], mapa())
    ir("e2"); pg.select_option("#tipo_P5", label="O que é verdade?"); ir("e5"); op("val_P5-certo") if pg.locator('[data-op="val_P5-certo"]').is_visible() else (pg.click("#ramo_P5 summary"), op("val_P5-certo")); foto("07-etapa5.png")

    ir("e6")
    for k in pg.evaluate("[...document.querySelectorAll('[data-op^=\"pronto_\"][data-op$=\"-sim\"]')].map(e => e.dataset.op)"): op(k)
    pg.select_option("#p6_qual", label="P1. O que devemos fazer com o terreno vazio?"); op("dec_R1-esc"); op("dec_R2-desc"); op("dec_R6-desc"); op("sit_P1-resp")
    for k, v in {"motivo": "Serve a todas as idades e custa pouco para começar.", "objecoes": "A falta de água ainda precisa ser resolvida.", "quem": "Assembleia de moradores", "rever": "A ligação de água custar mais do que há em caixa"}.items(): pg.fill(f"#d_{k}", v)
    for q in ["P2", "P3"]:
        pg.select_option("#p6_qual", next(p["id"] for p in est()["pecas"] if p["t"] + str(p["n"]) == q)); op(f"sit_{q}-resp")
    pg.select_option("#p6_qual", next(p["id"] for p in est()["pecas"] if p["t"] == "P" and p["n"] == 5)); op("sit_P5-adiada")
    ok("Etapa 6 completa", "completo" in bola(pg, "e6"), pg.evaluate("itensEtapa ? JSON.stringify(itensEtapa('e6')) : ''") if "completo" not in bola(pg, "e6") else ""); foto("08-etapa6.png")
    ok("Sinais depois de decidir: a escolha depende de uma dúvida", sin() == ["C1 P4", "C4 R6", "C5 R1"], sin())

    ir("e7"); pg.select_option("#como_P4", "dado"); pg.fill("#ab_P4_quem", "Diretoria da associação"); pg.fill("#ab_P4_quando", "Em 2 semanas")
    pg.select_option("#como_P5", index=1); pg.fill("#ab_P5_quem", "Moradores"); pg.fill("#ab_P5_quando", "Na próxima assembleia")
    pg.fill("#es_R1_passo", "Limpar o terreno num mutirão"); pg.fill("#es_R1_quem", "Moradores"); pg.fill("#es_R1_quando", "Em 1 mês"); pg.fill("#c_volta", "Quando chegar o orçamento da água."); op("confere-sim")
    ok("Etapa 7 completa", "completo" in bola(pg, "e7"), bola(pg, "e7")); foto("09-etapa7.png")
    ok("Todas as etapas completas", all("completo" in bola(pg, f"e{i}") for i in range(1, 8)), [bola(pg, f"e{i}") for i in range(1, 8)])

    ir("relatorio"); pg.fill("#f_inst", "Associação de Moradores da Vila Esperança (fictícia)"); t = pg.inner_text("#relatorio"); foto("10-relatorio.png")
    ok("Relatório sem pendências", "Não há pendências" in t, t[t.find("9. Quadro"):][:500])
    ok("Relatório é só do caso novo, sem nada do exemplo", not any(x in t for x in ["Vale do Sereno", "trabalhos dos alunos", "Colegiado", "Proibir"]))
    pg.pdf(path=str(SAIDA / "relatorio-teste.pdf"), prefer_css_page_size=True, format="A4", print_background=True)
    with pg.expect_download() as dl: pg.click("#btnWord")
    dl.value.save_as(SAIDA / "relatorio-teste.docx"); ok("Word íntegro", zipfile.ZipFile(SAIDA / "relatorio-teste.docx").testzip() is None)
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    dl.value.save_as(SAIDA / "estudo-teste.ibis.json")
    ok("Nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
