"""Teste de ponta a ponta do Guia SODA (Playwright).

Preenche pela tela, do zero, um caso fictício novo (a falta de água num
assentamento rural), passa pelas 7 etapas, gera o relatório em PDF e em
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

FALAS = {1: """poço seca no verão ... poço com água o ano todo
comprar água de carro-pipa ... usar a água do poço
gastar o dinheiro da roça com água ... investir na roça
famílias vão embora ... famílias ficam na terra""",
2: """todos tiram água na mesma hora ... uso combinado por horário
bomba quebra toda hora ... bomba em bom estado
famílias deixam de pagar a taxa ... taxa em dia
falta dinheiro para o conserto ... reserva para consertos
fazer uma escala de uso da água ... cada um por si""",
3: """perfurar outro poço ... cuidar do poço atual
as pessoas acabam indo morar na cidade
instalar cisternas nas casas ... depender só do poço
ter água boa o ano inteiro ... racionamento
esvaziar o assentamento ... comunidade viva
treinar dois moradores para cuidar da bomba ... chamar técnico de fora"""}
SETAS = "1>2 1-13 2>3 3>4 3>7 4>14 5>1 5>6 6>2 6-13 7>8 8>6 9-5 10-1 10>8 11>14 12-2 12>13 15-6"

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}, locale="pt-BR", device_scale_factor=2)
    pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    foto = lambda n: pg.screenshot(path=str(SAIDA / n), full_page=True)
    pg.goto(ARQ.as_uri()); foto("01-inicio.png")
    pg.fill("#f_titulo", "Falta de água no assentamento Pedra Clara (caso fictício)"); pg.click("#btnEmBranco")

    # Etapa 1
    pg.fill("#c_questao", "Todo verão falta água no assentamento, e as famílias começam a ir embora.")
    for x in ["Famílias", "Associação de moradores", "Prefeitura"]: pg.fill("#part_novo", x); pg.click("#btnAddPart")
    pg.click("#col_reuniao"); pg.fill("#c_coletaObs", "Uma reunião de duas horas na sede da associação.")
    ok("Etapa 1 completa", "completo" in bola(pg, "e1")); foto("02-etapa1.png")

    # Etapa 2
    ir("e2")
    for n, t in FALAS.items(): pg.click(f'[data-fala="{n}"]'); pg.fill("#novas", t); pg.click("#btnAddIdeias")
    ok("Etapa 2 completa, com 15 ideias", "completo" in bola(pg, "e2") and "15 ideias" in pg.inner_text("#contaIdeias")); foto("03-etapa2.png")

    # Etapa 3: tudo pela escada de perguntas
    ir("e3"); I = pg.evaluate("Object.fromEntries(SODA_TESTE.estado().ideias.map(o => [o.num, o.id]))")
    for s in SETAS.split():
        neg = "-" in s; a, b = s.replace("-", ">").split(">")
        if pg.input_value("#escada_sel") != I[a]: pg.select_option("#escada_sel", I[a])
        pg.select_option("#esc_sobe", I[b])
        if neg: pg.click("#esc_neg_sobe")
        pg.click("#esc_add_sobe"); pg.wait_for_timeout(20)
        if pg.is_visible("#modal"): pg.click("#modalOk"); pg.wait_for_timeout(20)
    ok("Etapa 3 completa, com 19 ligações", "completo" in bola(pg, "e3") and pg.evaluate("SODA_TESTE.estado().ligacoes.length") == 19); foto("04-etapa3.png")

    # Etapa 4
    ir("e4"); pg.select_option("#jun_a", I["4"]); pg.select_option("#jun_b", I["11"]); pg.click("#jun_fica_1")
    ok("Etapa 4: ideias juntadas", "indo morar na cidade" in pg.inner_text("#juntadas"))
    for x in ["Água e bomba", "Vida das famílias"]: pg.fill("#tema_novo", x); pg.click("#btnAddTema")
    for n in ["1", "2", "5", "6", "8", "9", "10", "12", "13", "15"]: pg.select_option(f"#tema_de_{n}", label="T1: Água e bomba")
    for n in ["3", "4", "7", "14"]: pg.select_option(f"#tema_de_{n}", label="T2: Vida das famílias")
    ok("Etapa 4 completa", "completo" in bola(pg, "e4")); foto("05-etapa4.png")

    # Etapa 5
    ir("e5")
    for n, p in {"13": "objetivo", "14": "objetivo", "1": "questao", "6": "questao", "9": "opcao", "10": "opcao", "12": "opcao", "15": "opcao"}.items(): pg.select_option(f"#papel_{n}", p)
    pg.select_option("#evitar_14", "1"); ok("Etapa 5 completa", "completo" in bola(pg, "e5")); foto("06-etapa5.png")

    # Etapa 6: um círculo (6 > 2 > 3 > 7 > 8 > 6) e um dilema (outro poço: mais água, menos dinheiro para o conserto)
    ir("e6"); a = pg.evaluate("SODA_TESTE.analise()")
    ok("Etapa 6: um círculo de cinco ideias que se reforça", len(a["circulos"]["lista"]) == 1 and len(a["circulos"]["lista"][0]["ids"]) == 5 and a["circulos"]["lista"][0]["reforca"])
    ok("Etapa 6: o dilema é perfurar outro poço", a["dilemas"] == [I["10"]], a["dilemas"])
    pg.click('[data-existe="1"]'); pg.click('[data-tipo-circulo="1-vicioso"]')
    pg.fill("#lei_circulos", "A bomba quebra, a água fica cara, a taxa não é paga e não sobra dinheiro para a bomba.")
    pg.fill("#lei_dilemas", "O poço novo traz água, mas leva o dinheiro que consertaria a bomba.")
    ok("Etapa 6 completa", "completo" in bola(pg, "e6")); foto("07-etapa6.png")

    # Etapa 7
    ir("e7"); ok("Etapa 7: explica o efeito sobre o objetivo a evitar", "14. esvaziar o assentamento (ajuda a evitar)" in pg.inner_text("#conteudo"))
    pg.check("#acao_9"); pg.check("#acao_15"); pg.check("#acao_10")
    for n, ap in {"9": ["ressalva", "sim", "sim"], "15": ["sim", "sim", "sim"], "10": ["sim", "nao", "ressalva"]}.items():
        for i, x in enumerate(ap, 1): pg.click(f'[data-apoio="{n}-{i}-{x}"]')
    pg.fill("#motivo_9_1", "O horário precisa respeitar quem tem criança pequena."); pg.fill("#motivo_10_2", "Antes é preciso cuidar da bomba que já existe.")
    for n, (p, r, d) in {"9": ("Combinar os horários na próxima reunião", "Associação de moradores", "maio"), "15": ("Escolher os dois moradores", "Associação de moradores", "junho")}.items():
        pg.fill(f"#passo_{n}", p); pg.fill(f"#resp_{n}", r); pg.fill(f"#prazo_{n}", d)
    pg.fill("#c_aprendeu", "O problema não é só falta de chuva. A bomba quebrada e a taxa atrasada puxam uma à outra.")
    ok("Etapa 7 completa", "completo" in bola(pg, "e7")); foto("08-etapa7.png")

    # Relatório
    ir("relatorio"); pg.fill("#f_inst", "Associação Pedra Clara (fictícia)"); t = pg.inner_text("#relatorio"); foto("09-relatorio.png")
    ok("Relatório sem pendências", "Não há pendências" in t)
    ok("Relatório é só do caso novo, sem nada do exemplo", not any(x in t for x in ["Acácias", "Pacientes", "madrugar"]))
    ok("Relatório mostra o objetivo a evitar", "esvaziar o assentamento ... comunidade viva (a evitar)" in t)
    pg.pdf(path=str(SAIDA / "relatorio-teste.pdf"), prefer_css_page_size=True, format="A4", print_background=True)
    with pg.expect_download() as dl: pg.click("#btnWord")
    dl.value.save_as(SAIDA / "relatorio-teste.docx"); ok("Word íntegro", zipfile.ZipFile(SAIDA / "relatorio-teste.docx").testzip() is None)
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    dl.value.save_as(SAIDA / "estudo-teste.soda.json")
    ok("Nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
