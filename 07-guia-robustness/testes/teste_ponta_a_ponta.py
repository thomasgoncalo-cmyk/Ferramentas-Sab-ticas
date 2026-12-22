"""Teste de ponta a ponta do Guia Robustness Analysis (Playwright).

Preenche pela tela, do zero, um caso fictício novo (a água de uma
cooperativa de frutas), passa pelas 7 etapas, gera o relatório em PDF e em
Word e guarda imagens das telas. Mostra que a ferramenta serve para
qualquer caso, e não só para o exemplo.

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

PASSOS = [("Furar um poço profundo", "Um poço de 200 metros, com bomba própria.", "Toda a reserva da cooperativa."),
          ("Fazer cisternas e reuso", "Guardar água da chuva e reaproveitar a da lavagem das frutas.", "Metade da reserva."),
          ("Esperar a adutora", "Manter tudo como está até a obra chegar.", "Nada agora, mas o pomar fica em risco.")]
FUTUROS = [("Anos de seca", "As chuvas caem pela metade por vários anos, e a obra da adutora para."),
           ("A adutora chega", "A obra termina em três anos, e a água fica barata.")]
CHEGADAS = ["Pomar irrigado só com o poço", "Pomar menor, com reuso", "Pomar ligado à adutora", "Frutas que pedem pouca água", "Parte do pomar perdida"]
COMP = {1: "snn", 2: "nss", 3: "sss", 4: "nss", 5: "sns"}          # por chegada: passos 1, 2 e 3
NOTAS = {1: "d b mr mb r", 2: "r b mb b r"}                         # por futuro: chegadas 1 a 5

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}, locale="pt-BR", device_scale_factor=2)
    pg = ctx.new_page(); erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    foto = lambda n: pg.screenshot(path=str(SAIDA / n), full_page=True)
    pg.goto(ARQ.as_uri()); foto("01-inicio.png")
    pg.fill("#f_titulo", "Água para a Cooperativa Vale do Umbuzeiro (caso fictício)"); pg.click("#btnEmBranco")

    pg.fill("#c_decisao", "A água do açude não dá mais para o pomar. Precisamos decidir de onde virá a água."); pg.fill("#c_horizonte", "daqui a 6 anos")
    for x in ["Quanto vai chover", "Se a adutora vai ficar pronta"]: pg.fill("#inc_novo", x); pg.click("#btnAdd_inc")
    pg.click("#serve_incerto_sim"); pg.click("#serve_partes_sim")
    for x in ["Diretoria da cooperativa", "Produtores"]: pg.fill("#part_novo", x); pg.click("#btnAdd_part")
    ok("Etapa 1 completa", "completo" in bola(pg, "e1")); foto("02-etapa1.png")

    ir("e2")
    for i, (n, d, c) in enumerate(PASSOS, 1): pg.fill("#pas_novo", n); pg.click("#btnAdd_pas"); pg.fill(f"#pas_desc_{i}", d); pg.fill(f"#pas_compromete_{i}", c)
    ok("Etapa 2 completa", "completo" in bola(pg, "e2")); foto("03-etapa2.png")

    ir("e3")
    for i, (n, d) in enumerate(FUTUROS, 1): pg.fill("#fut_novo", n); pg.click("#btnAdd_fut"); pg.fill(f"#fut_desc_{i}", d)
    ok("Etapa 3 completa", "completo" in bola(pg, "e3")); foto("04-etapa3.png")

    ir("e4")
    for x in CHEGADAS: pg.fill("#che_novo", x); pg.click("#btnAdd_che")
    for c in COMP:
        for x in COMP[c]: pg.click("#comp_sim" if x == "s" else "#comp_nao")
    ok("Etapa 4 completa, pelas perguntas", "completo" in bola(pg, "e4") and pg.locator("#avisosE4").count() == 0); foto("05-etapa4.png")

    ir("e5")
    for f, l in NOTAS.items():
        pg.click(f'[data-futuro="F{f}"]')
        for c, n in enumerate(l.split(), 1): pg.click(f'[data-nota="{c}-{n}"]')
    pg.click('[data-futuro="F1"]'); pg.fill("#porque_1", "Ninguém sabe se o poço aguenta a seca.")
    ok("Etapa 5 completa", "completo" in bola(pg, "e5")); foto("06-etapa5.png")

    ir("e6"); a = pg.evaluate("ROB_TESTE.analise()")
    ok("Etapa 6: contas conferidas à mão", a["rob"] == {"P1F1": [0, 2], "P1F2": [1, 3], "P2F1": [2, 2], "P2F2": [3, 3], "P3F1": [2, 2], "P3F2": [3, 3]}
       and a["deb"] == {"P1F1": [2, 2], "P1F2": [2, 2], "P2F1": [1, 2], "P2F2": [0, 2], "P3F1": [2, 2], "P3F2": [1, 2]}, a)
    ok("Etapa 6: esperar perde para as cisternas", a["dominados"] == {"P1": ["P2", "P3"], "P3": ["P2"]}, a["dominados"])
    pg.click('[data-conta="rob-P2-F2"]'); pg.fill("#c_leitura", "Cisternas e esperar deixam os mesmos caminhos bons, mas esperar ainda pode acabar com parte do pomar perdida.")
    ok("Etapa 6 completa", "completo" in bola(pg, "e6")); foto("07-etapa6.png")

    ir("e7"); pg.click('[data-escolha="P2"]'); pg.fill("#c_porque", "Mantém todas as chegadas boas e usa só metade da reserva.")
    ok("Etapa 7: só uma chegada ruim continua possível", pg.locator('[id^="cuidado_"]').count() == 1); pg.fill("#cuidado_3", "Não ampliar o pomar contando com a adutora antes de a obra terminar.")
    pg.fill("#sinal_novo", "Avanço da obra da adutora"); pg.click("#btnAdd_sinal"); pg.select_option("#sinal_fut_1", label="F2 A adutora chega"); pg.fill("#sinal_quem_1", "Diretoria da cooperativa"); pg.fill("#sinal_quando_1", "a cada 3 meses")
    pg.fill("#c_rever", "Depois da próxima estação de chuvas"); ok("Etapa 7 completa", "completo" in bola(pg, "e7")); foto("08-etapa7.png")

    ir("relatorio"); pg.fill("#f_inst", "Cooperativa Vale do Umbuzeiro (fictícia)"); t = pg.inner_text("#relatorio"); foto("09-relatorio.png")
    ok("Relatório sem pendências", "Não há pendências" in t)
    ok("Relatório é só do caso novo, sem nada do exemplo", not any(x in t for x in ["Rota Clara", "caminhões", "diesel"]))
    pg.pdf(path=str(SAIDA / "relatorio-teste.pdf"), prefer_css_page_size=True, format="A4", print_background=True)
    with pg.expect_download() as dl: pg.click("#btnWord")
    dl.value.save_as(SAIDA / "relatorio-teste.docx"); ok("Word íntegro", zipfile.ZipFile(SAIDA / "relatorio-teste.docx").testzip() is None)
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    dl.value.save_as(SAIDA / "estudo-teste.robustez.json")
    ok("Nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
