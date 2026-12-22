"""Teste de ponta a ponta do Guia SAST (Playwright).

Preenche pela tela, do zero, um caso fictício novo com três grupos (o lugar
de uma feira livre), passa pelas 7 etapas, gera o relatório em PDF e em Word
e guarda imagens das telas. Mostra que a ferramenta serve para qualquer
caso, e não só para o exemplo.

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

CAMINHOS = [("Manter a feira na rua", "Tudo continua na rua principal, com mais limpeza."), ("Levar a feira para o galpão", "Reformar o galpão antigo do trem e mudar a feira para lá."), ("Dividir em duas feiras", "Uma feira menor na rua e outra num bairro novo, em dias diferentes.")]
GRUPOS = [("Rua", "interesse", ["Feirantes antigos", "Moradores que compram a pé"], "A feira na rua é tradição e fica perto de todos."),
          ("Galpão", "area", ["Vigilância sanitária", "Setor de trânsito"], "No galpão há água, sombra e banheiro, e a rua fica livre."),
          ("Duas feiras", "tempo", ["Associação do bairro novo", "Feirantes jovens"], "A cidade cresceu, e um bairro inteiro ficou longe da feira.")]
# parte, pressuposto, contrário, importância, certeza
PRES = [[("Fregueses", "só compram se a feira for perto", "sim", 4, 3), ("Lojistas da rua", "gostam do movimento da feira", "sim", 3, 2), ("Prefeitura", "limpa a rua no mesmo dia", "sim", 3, 1)],
        [("Clientes da feira", "vão até o galpão se houver ônibus", "sim", 4, 1), ("Feirantes", "aceitam pagar uma taxa pequena", "sim", 4, 2), ("Prefeitura", "termina a reforma em um ano", "sim", 4, 1), ("Imprensa", "fala bem da mudança", "nao", 0, 0)],
        [("Fregueses", "passam a comprar na feira mais próxima", "sim", 4, 2), ("Feirantes", "conseguem trabalhar em dois lugares", "sim", 4, 1), ("Lojistas da rua", "não ligam para a feira", "sim", 2, 2)]]
MUDA = {"A1": ("fica", "sim"), "A2": ("fica", "sim"), "A3": ("fica", "nao"), "B1": ("vão até o galpão se houver ônibus e estacionamento", "nao"), "B2": ("aceitam pagar uma taxa se houver água e banheiro", "sim"),
        "B3": ("sai",), "C1": ("fica", "sim"), "C2": ("conseguem trabalhar em dois lugares se os dias forem diferentes", "sim")}

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}, locale="pt-BR", device_scale_factor=1.5)
    pg = ctx.new_page(); erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    op = lambda x: pg.click(f'[data-op="{x}"]')
    res = lambda: pg.evaluate("SAST_TESTE.resumo()")
    foto = lambda n: pg.screenshot(path=str(SAIDA / n), full_page=True)
    def add(pre, x): pg.fill(f"#{pre}_novo", x); pg.click(f"#btnAdd_{pre}")
    def vez(L):
        pg.click(f'[data-grupo="{L}"]')
        if pg.locator("#btnVez").count(): pg.click("#btnVez")
    pg.goto(ARQ.as_uri()); foto("01-inicio.png")
    pg.fill("#f_titulo", "O lugar da feira livre de Alto do Juá (caso fictício)"); pg.click("#btnEmBranco")

    pg.fill("#c_questao", "A feira cresceu e fecha a rua principal toda semana. Onde ela deve ficar?")
    for i, (n, d) in enumerate(CAMINHOS, 1): add("cam", n); pg.fill(f"#cam_desc_{i}", d)
    op("modo-grupo"); op("serve_opostas-sim"); op("serve_livres-sim"); ok("Etapa 1 completa", "completo" in bola(pg, "e1")); foto("02-etapa1.png")

    ir("e2"); ks = []
    for i, (n, u, m, _) in enumerate(GRUPOS):
        L = "ABC"[i]; add("gr", n); ks = ks or pg.evaluate("SAST_TESTE.estado().caminhos.map(c => c.id)"); op(f"cam_{L}-{ks[i]}"); op(f"uniao_{L}-{u}")
        for x in m: add(f"memb{L}", x)
    ok("Etapa 2 completa e sem avisos", "completo" in bola(pg, "e2") and pg.locator("#avisosE2").count() == 0); foto("03-etapa2.png")

    ir("e3")
    for i, l in enumerate(PRES):
        vez("ABC"[i])
        for x in l: add("parte", x[0])
    ok("Etapa 3 completa", "completo" in bola(pg, "e3")); foto("04-etapa3.png")

    ir("e4")
    for i, l in enumerate(PRES):
        L = "ABC"[i]; vez(L)
        for j, x in enumerate(l, 1): pg.fill(f"#novo_sobre_{j}", x[1]); pg.click(f"#btnAdd_sobre_{j}"); op(f"contrario_{L}{j}-{x[2]}")
    vez("B"); ok("Etapa 4 completa", "completo" in bola(pg, "e4")); foto("05-etapa4.png")

    ir("e5")
    for i, l in enumerate(PRES):
        L = "ABC"[i]; vez(L)
        for j, x in enumerate(l, 1):
            if x[3]: op(f"imp_{L}{j}-{x[3]}"); op(f"cer_{L}{j}-{x[4]}")
    vez("A"); pg.click('[data-levar="A1"]'); ok("Etapa 5 completa", "completo" in bola(pg, "e5")); foto("06-etapa5.png")
    r = res(); ok("Etapa 5: regiões conferidas à mão", r["regioes"] == {"A1": "firme", "A2": "critico", "A3": "critico", "B1": "critico", "B2": "critico", "B3": "critico", "B4": "fora", "C1": "critico", "C2": "critico", "C3": "duvidoso"}, r["regioes"])

    ir("e6")
    for i, g in enumerate(GRUPOS): pg.fill(f"#c_caso_{'ABC'[i]}", g[3])
    pg.click("#juntarPartes summary"); pg.select_option("#sel_f1", label="Fregueses"); pg.select_option("#sel_f2", label="Clientes da feira"); pg.click("#btnJuntar")
    resp = {"A1-B1": "contra", "A1-C1": "mesmo", "A3-B3": "nada", "B1-C1": "nada", "B2-C2": "nada"}; ok("Etapa 6: pares sugeridos conferidos à mão", sorted(res()["sugestoes"]) == sorted(resp), res()["sugestoes"])
    while res()["sugestoes"]: pg.click("#sug_" + resp[res()["sugestoes"][0]])
    ok("Etapa 6: críticos por parte interessada", {k: len(v) for k, v in res()["criticos"].items()} == {"Fregueses / Clientes da feira": 2, "Prefeitura": 2, "Feirantes": 2, "Lojistas da rua": 1}, res()["criticos"])
    pg.fill("#c_q1", "O grupo do galpão conta com o ônibus. O da rua acha que ninguém troca a feira perto de casa."); pg.fill("#c_q2", "Prefeitura, feirantes e fregueses pesam em quase todos os planos."); pg.fill("#c_q3", "Todos acham a distância decisiva. Só a certeza muda.")
    for m, t in [("A-B1", "Hoje não há ônibus até o galpão."), ("B-A3", "A limpeza atrasa toda semana."), ("C-B3", "A reforma já foi adiada antes.")]: pg.click(f'[data-incomoda="{m}"]'); pg.fill("#inc_" + m.replace("-", "_"), t)
    for k, v in MUDA.items():
        if v[0] in ("fica", "sai"): op(f"acao_{k}-{v[0]}")
        else: op(f"acao_{k}-muda"); pg.fill(f"#novo_{k}", v[-2])
        if v[0] != "sai": op(f"aceito_{k}-{v[-1]}")
    ok("Etapa 6 completa", "completo" in bola(pg, "e6")); foto("07-etapa6.png")

    ir("e7"); ok("Etapa 7: aceitos e o que falta descobrir", res()["aceitos"] == ["A1", "A2", "B2", "C1", "C2"] and res()["descobrir"] == ["A3", "B1"], res())
    op("nasce-sim"); pg.fill("#c_novoNome", "Duas feiras com estrutura"); pg.fill("#c_novoDesc", "Uma feira menor na rua e outra no bairro novo, em dias diferentes, as duas com água e banheiro.")
    for L, t in zip("ABC", ["A feira continua perto de quem compra a pé.", "Água, banheiro e uma taxa pequena.", "Uma feira no bairro novo."]): pg.fill(f"#c_aprov_{L}", t)
    pg.fill("#c_novoAlem", "Leva a estrutura até a feira, em vez de levar a feira até o galpão.")
    for k, p, c, q, d in [("A3", "Quanto custa limpar no mesmo dia?", "Pedido ao setor de limpeza", "Setor de trânsito", "em 1 mês"), ("B1", "Quantos fregueses usariam um ônibus?", "Entrevistas na feira", "Associação do bairro novo", "em 2 meses")]:
        for a, b in zip(["pergunta", "como", "quem", "quando"], [p, c, q, d]): pg.fill(f"#desc_{k}_{a}", b)
    pg.fill("#sinal_C2", "Feirantes faltam a um dos dias"); ok("Etapa 7 completa", "completo" in bola(pg, "e7")); foto("08-etapa7.png")

    ir("relatorio"); pg.fill("#f_inst", "Prefeitura de Alto do Juá (fictícia)"); t = pg.inner_text("#relatorio"); foto("09-relatorio.png")
    ok("Relatório sem pendências", "Não há pendências" in t, t[t.find("9. Quadro"):][:400])
    ok("Relatório é só do caso novo, sem nada do exemplo", not any(x in t for x in ["Boa Sombra", "garrafa", "vidro", "plástico"]))
    pg.pdf(path=str(SAIDA / "relatorio-teste.pdf"), prefer_css_page_size=True, format="A4", print_background=True)
    with pg.expect_download() as dl: pg.click("#btnWord")
    dl.value.save_as(SAIDA / "relatorio-teste.docx"); ok("Word íntegro", zipfile.ZipFile(SAIDA / "relatorio-teste.docx").testzip() is None)
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    dl.value.save_as(SAIDA / "estudo-teste.sast.json")
    ok("Nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
