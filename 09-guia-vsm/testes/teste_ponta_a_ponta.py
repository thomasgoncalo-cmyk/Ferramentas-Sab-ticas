"""Teste de ponta a ponta do Guia VSM (Playwright).

Preenche pela tela, do zero, um caso fictício novo (uma biblioteca pública
com duas filiais e um ônibus), passa pelas 7 etapas, gera o relatório em PDF
e em Word e guarda imagens das telas. Mostra que a ferramenta serve para
qualquer organização, e não só para o exemplo.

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

PARTES = [("Sede", "Empréstimo e sala de estudo", "Estudantes", "Chefe da sede", "sim sim sim"), ("Filial Norte", "Empréstimo e oficinas", "Famílias do bairro", "Chefe da filial", "sim parte sim"), ("Ônibus-biblioteca", "Livros na zona rural", "Moradores do campo", "Motorista-bibliotecário", "sim nao ns")]
APOIO = [("Catalogação", "nao"), ("Limpeza", "sim")]

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}, locale="pt-BR", device_scale_factor=1.5)
    pg = ctx.new_page(); erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    op = lambda x: pg.click(f'[data-op="{x}"]')
    res = lambda: pg.evaluate("VSM_TESTE.resumo()")
    foto = lambda n: pg.screenshot(path=str(SAIDA / n), full_page=True)
    def add(pre, *l):
        for x in l: pg.fill(f"#{pre}_novo", x); pg.click(f"#btnAdd_{pre}")
    def responde(f, s):
        for k, v in zip({"s2": ["info", "ajuda"], "s3": ["recursos", "conjunto", "dia"], "s3a": ["direto", "sabem", "melhoria"], "s4": ["acompanha", "tempo", "teste"], "s5": ["mesma", "miudezas", "participam"], "al": ["chega", "ouvido", "usar"]}[f], s.split()): op(f"{f}_{k}-{v}")
    pg.goto(ARQ.as_uri()); foto("01-inicio.png")
    pg.fill("#f_titulo", "A biblioteca de Serra do Mel Novo (caso fictício)"); pg.click("#btnEmBranco")

    for k, v in {"nome": "Biblioteca Pública de Serra do Mel Novo", "desc": "Uma sede, uma filial e um ônibus com livros.", "incomoda": "O número de leitores cai há três anos.", "diz": "Levar leitura a todos.", "faz": "Guarda livros e atende quem vem até ela.", "acima": "Secretaria de Cultura do município"}.items(): pg.fill(f"#c_{k}", v)
    op("foco_bate-nao"); add("amb", "Escolas", "Leitores", "Editoras", "Câmara de vereadores"); op("modo-individual"); ok("Etapa 1 completa", "completo" in bola(pg, "e1")); foto("02-etapa1.png")

    ir("e2"); add("area", *[p[0] for p in PARTES], *[a[0] for a in APOIO])
    for i in range(1, 6): op(f"tipo_{i}-{'principal' if i < 4 else 'apoio'}"); pg.wait_for_timeout(60)
    for i, p in enumerate(PARTES, 1):
        for k, v in zip(["entrega", "para", "conduz"], p[1:4]): pg.fill(f"#p_{k}_{i}", v)
        for k, v in zip(["sozinha", "recursos", "espera"], p[4].split()): op(f"p{i}_{k}-{v}")
    for i, a in enumerate(APOIO, 1): op(f"serve_{i}-{a[1]}")
    ok("Etapa 2 completa, com situações conferidas à mão", "completo" in bola(pg, "e2") and res()["partes"] == ["funciona", "fraca", "fraca"], res()["partes"]); foto("03-etapa2.png")

    ir("e3"); add("atrito", "Livros novos ficam todos na sede"); op("atr1-p1"); op("atr1-p2"); op("atr1-p3"); op("motivo1-outro"); op("atr1_resolve-parte"); pg.fill("#atr_qual_1", "Rodízio de livros a cada três meses")
    add("quem_s2", "Rodízio de livros", "Sistema de empréstimo"); responde("s2", "sim nao"); ok("Etapa 3 completa", "completo" in bola(pg, "e3") and res()["funcoes"]["s2"] == "fraca"); foto("04-etapa3.png")

    ir("e4"); pg.click("#falta_s3"); add("quem_s3a", "Visita da secretaria"); responde("s3a", "sim sim sim"); pg.click("#auton_3 summary"); pg.fill("#au_decide_3", "O roteiro da semana"); ok("Etapa 4 completa", "completo" in bola(pg, "e4")); foto("05-etapa4.png")
    ir("e5"); add("mud", "Leitores preferem livros digitais", "Escolas pedem oficinas"); op("mud1-duas"); op("mud2-oport"); add("quem_s4", "Grupo de bibliotecárias"); responde("s4", "nao sim sim"); op("disputa-amanha"); ok("Etapa 5 completa", "completo" in bola(pg, "e5")); foto("06-etapa5.png")
    ir("e6"); add("val", "Empréstimo sempre de graça"); add("quem_s5", "Conselho da biblioteca"); responde("s5", "nao sim sim"); add("quem_al", "Telefone da secretaria"); responde("al", "sim sim ns"); ok("Etapa 6 completa", "completo" in bola(pg, "e6")); foto("07-etapa6.png")

    ir("e7"); r = res()
    ok("Etapa 7: situações conferidas à mão", r["funcoes"] == {"s2": "fraca", "s3": "falta", "s3a": "funciona", "s4": "fraca", "s5": "fraca", "al": "esclarecer"}, r["funcoes"])
    ok("Etapa 7: sinais conferidos à mão", r["sinais"] == ["A1", "A4", "A6", "A8", "A10", "A12", "A14"], r["sinais"])
    for s in r["sinais"]: op(f"sinal_{s}-" + ("nao" if s == "A10" else "sim"))
    pg.fill("#motivo_A10", "Foi só no ano do projeto do ônibus"); pg.click('[data-prior="A6"]'); pg.click('[data-prior="A12"]')
    for c, v in {"A6": ["Uma reunião mensal das três partes para repartir livros e verba", "Conselho da biblioteca", "Em 1 mês", "As três partes sabem quanto têm para gastar"], "A12": ["Oficina com as equipes para escrever para que a biblioteca existe", "Chefe da sede", "Em 2 meses", "Três pessoas de partes diferentes dizem a mesma frase"]}.items():
        for k, x in zip(["mudanca", "quem", "quando", "sinal"], v): pg.fill(f"#pl_{k}_{c}", x)
        op(f"confere_{c}-autonomia")
    ok("Etapa 7 completa", "completo" in bola(pg, "e7")); foto("08-etapa7.png")

    ir("relatorio"); pg.fill("#f_inst", "Biblioteca Pública de Serra do Mel Novo (fictícia)"); t = pg.inner_text("#relatorio"); foto("09-relatorio.png")
    ok("Relatório sem pendências", "Não há pendências" in t, t[t.find("9. Quadro"):][:400])
    ok("Relatório é só do caso novo, sem nada do exemplo", not any(x in t for x in ["Pão da Praça", "Loja", "padaria", "Fundadora", "folguista"]))
    pg.pdf(path=str(SAIDA / "relatorio-teste.pdf"), prefer_css_page_size=True, format="A4", print_background=True)
    with pg.expect_download() as dl: pg.click("#btnWord")
    dl.value.save_as(SAIDA / "relatorio-teste.docx"); ok("Word íntegro", zipfile.ZipFile(SAIDA / "relatorio-teste.docx").testzip() is None)
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    dl.value.save_as(SAIDA / "estudo-teste.vsm.json")
    ok("Nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
