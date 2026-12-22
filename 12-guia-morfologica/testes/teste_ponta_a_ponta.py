"""Teste de ponta a ponta do Guia Análise Morfológica (Playwright).

Preenche pela tela, do zero, um caso fictício novo (os futuros possíveis do
comércio de rua de uma cidade média, com partes que ninguém controla), passa
pelas 7 etapas, gera o relatório em PDF e em Word e guarda imagens das telas.
Mostra que a ferramenta serve para qualquer assunto.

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
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]'); op = lambda x: pg.click(f'[data-op="{x}"]'); txt = lambda s: pg.inner_text(s)
    foto = lambda n: pg.screenshot(path=str(SAIDA / n), full_page=True)
    falta = lambda i: pg.evaluate(f"itensEtapa('e{i}').filter(x => !x[1]).map(x => x[0])")
    pg.goto(ARQ.as_uri()); foto("01-inicio.png")
    pg.fill("#f_titulo", "O comércio de rua de Pedra Clara em dez anos (caso fictício)"); pg.click("#btnEmBranco")

    pg.fill("#c_pergunta", "Que futuros são possíveis para o comércio de rua de Pedra Clara daqui a dez anos?"); op("uso-cenarios"); pg.fill("#c_fora", "O comércio dos distritos e a zona rural.")
    for p in ["Associação dos lojistas", "Secretaria de desenvolvimento"]: pg.fill("#part_novo", p); pg.click("#btnAdd_part")
    ok("Etapa 1 completa", "completo" in bola(pg, "e1"), falta(1)); foto("02-etapa1.png")

    ir("e2"); pg.fill("#parte_nova", "Renda das famílias\nCompras pela internet\nChegada ao centro\nUso das lojas"); pg.click("#btnAdd_parte")
    for L, q, c in [("A", "Como estará a renda das famílias?", "nao"), ("B", "Quanto se compra pela internet?", "nao"), ("C", "Como as pessoas chegam ao centro?", "parte"), ("D", "Para que servem as lojas de rua?", "sim")]: pg.fill(f"#perg_{L}", q); op(f"controle_{L}-{c}")
    ok("Etapa 2 completa", "completo" in bola(pg, "e2"), falta(2)); foto("03-etapa2.png")

    ir("e3")
    for L, t in {"A": "Cai\nFica como está\nCresce", "B": "Pouco\nMetade das compras\nQuase tudo", "C": "De carro\nDe ônibus e a pé", "D": "Vender, como hoje\nMostruário e retirada\nServiços e lazer\nFechadas"}.items():
        pg.fill(f"#nova_{L}", t); pg.click(f"#btnAdd_{L}"); op(f"cobre_{L}-sim"); op(f"exclui_{L}-nao")
    ok("Conta: 3 x 3 x 2 x 4 = 72", txt("#contaTotal") == "3 x 3 x 2 x 4 = 72 combinações", txt("#contaTotal")); ok("Etapa 3 completa", "completo" in bola(pg, "e3"), falta(3)); foto("04-etapa3.png")

    ir("e4")
    for b in ["AD", "BD", "CD"]: op(f"liga_{b}-sim")
    pg.click("#btnRestoNao")
    def bloco(marcas, i):
        pg.select_option("#bl_qual", index=i)
        for a, b, m, tipo, mot in marcas:
            pg.select_option(f"#par_{a}_{b}", m)
        for a, b, m, tipo, mot in marcas:
            if tipo: op(f"tipo_{a}_{b}-{tipo}")
            pg.fill(f"#mot_{a}_{b}", mot)
        pg.click("#btnResto"); pg.click("#modalOk"); pg.wait_for_timeout(60)
    bloco([("A1", "D3", "X", "pratica", "Sem renda, lazer é o primeiro corte"), ("A3", "D4", "X", "pratica", "Com renda em alta, alguém abre loja")], 0)
    bloco([("B3", "D1", "X", "logica", "Se quase tudo é comprado pela internet, a loja não vende como hoje"), ("B1", "D2", "X", "pratica", "Mostruário só se paga com muita venda pela internet"), ("B1", "D4", "X", "logica", "Se pouco se compra pela internet, as lojas estão abertas")], 1); foto("05-etapa4.png")
    bloco([("C1", "D3", "K", None, "Falta lugar para estacionar")], 2)
    # à mão: D1 com A(3) x B(2) x C(2) = 12; D2 com 3 x 2 x 2 = 12; D3 com 2 x 3 x 2 = 12; D4 com 2 x 2 x 2 = 8. Total 44
    ok("Etapa 4 completa", "completo" in bola(pg, "e4"), falta(4)); ir("e5"); ok("Conferido à mão: sobram 44 de 72 (61%), 38 sem ressalva", "De 72 combinações, sobraram 44 (61%)" in txt("#placar") and "ressalva: 38" in txt("#placar2"), txt("#placar") + txt("#placar2"))
    # com B3: D2 com 3 x 2 = 6; D3 com 2 x 2 = 4; D4 com 2 x 2 = 4. Total 14
    pg.click('[data-forma="B3"]'); ok("Conferido à mão: com quase tudo pela internet, restam 14 e as lojas não vendem como hoje", "restam 14 " in txt("#resta") and "de fora" in txt('[data-forma="D1"]'), txt("#resta"))
    pg.click('[data-forma="D1"]'); ok("O motivo aparece no quadro", "a loja não vende como hoje" in txt("#porque")); pg.click("#btnFechaPorque"); pg.click("#btnGuardarES"); pg.fill("#esc_1", "Se a internet dominar, a rua precisa oferecer outra coisa.")
    ids = pg.evaluate("estado.partes.map(p => p.formas.map(f => f.id))"); pg.select_option("#nq_a", ids[0][0]); pg.select_option("#nq_b", ids[3][3]); pg.fill("#nq_motivo", "É o abandono do centro"); pg.click("#btnAdd_nq"); ok("Conferido à mão: sem o indesejado, 40", "não queremos: 40" in txt("#placar2"), txt("#placar2"))
    ok("Etapa 5 completa", "completo" in bola(pg, "e5"), falta(5)); foto("06-etapa5.png")

    pg.click("#btnSoltar"); pg.click('[data-forma="A3"]'); pg.click('[data-forma="B3"]'); pg.click('[data-forma="C2"]'); pg.click('[data-guardar="A3B3C2D3"]')
    ir("e6"); pg.click("#btnNovoCombo")
    for i, f in enumerate([0, 1, 0, 0]): pg.select_option(f"#cb_2_{'ABCD'[i]}", ids[i][f])
    for n, (a, h) in enumerate([("Rua de passeio", "Compra-se pela internet, e o centro vira lugar de serviços, comida e encontro."), ("Aperto de sempre", "A renda cai, metade das compras vai para a internet, e as lojas resistem como podem.")], 1): pg.fill(f"#cb_nome_{n}", a); pg.fill(f"#cb_hist_{n}", h)
    ir("e6"); ok("As duas diferem em todas as partes", "4 de 4" in txt("#diferencas"), txt("#diferencas")); ok("Etapa 6 completa", "completo" in bola(pg, "e6"), falta(6)); foto("07-etapa6.png")

    ir("e7"); pg.fill("#c_surpresa", "O centro vazio só acontece se ninguém mudar o uso das lojas."); pg.fill("#c_impossivel", "Lojas vendendo como hoje com quase tudo comprado pela internet."); pg.fill("#c_apertado", "Serviços e lazer dependem de renda estável.")
    for x in pg.evaluate("[...document.querySelectorAll('[data-pesa]')].map(e => e.dataset.pesa)"): op(f"seguro_{x}-" + ("ns" if x == "A1_D3" else "sim"))
    pg.fill("#cf_quem_A1_D3", "Secretaria de desenvolvimento"); pg.fill("#cf_quando_A1_D3", "Em 2 meses"); op("destino-refazer"); pg.fill("#c_passo", "Repetir o quadro com os moradores."); ok("Etapa 7 completa", "completo" in bola(pg, "e7"), falta(7)); foto("08-etapa7.png")

    ir("relatorio"); pg.fill("#f_inst", "Prefeitura de Pedra Clara (fictícia)"); t = txt("#relatorio"); foto("09-relatorio.png")
    ok("Relatório sem pendências, com as 44 combinações listadas", "Não há pendências" in t and "Todas as configurações possíveis" in t and "\n44\t" in t, t[t.find("Quadro de pendências", 900):][:400])
    ok("Relatório é só do caso novo, sem nada do exemplo", not any(x in t for x in ["Serra do Juá", "moradia", "Socorro rápido"]))
    pg.pdf(path=str(SAIDA / "relatorio-teste.pdf"), prefer_css_page_size=True, format="A4", print_background=True)
    with pg.expect_download() as dl: pg.click("#btnWord")
    dl.value.save_as(SAIDA / "relatorio-teste.docx"); ok("Word íntegro", zipfile.ZipFile(SAIDA / "relatorio-teste.docx").testzip() is None)
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    dl.value.save_as(SAIDA / "estudo-teste.morfo.json")
    ok("Nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
