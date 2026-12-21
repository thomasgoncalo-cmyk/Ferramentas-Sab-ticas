"""Teste de ponta a ponta do Guia VFT (Playwright).

Preenche pela tela, do zero, um caso fictício novo (uma cooperativa de
castanha de caju), passa pelas 7 etapas, gera o relatório em PDF e em Word
e guarda imagens das telas.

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
    ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}, locale="pt-BR")
    pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(ARQ.as_uri())
    pg.screenshot(path=str(SAIDA / "01-inicio.png"), full_page=True)

    # Início
    pg.fill("#f_titulo", "Cooperativa Caju Forte: renda dos cooperados (caso fictício)")
    pg.click("#btnEmBranco")

    # Etapa 1: contexto
    pg.click("#c_tipo_oportunidade")
    pg.fill("#c_inicial", "Vender a castanha para outro atravessador?")
    pg.fill("#c_decisao", "Como aumentar a renda dos cooperados de forma duradoura?")
    pg.fill("#c_decisores", "Assembleia da cooperativa; Diretoria")
    pg.fill("#c_afetados", "Famílias cooperadas; jovens da comunidade; compradores")
    pg.fill("#est_novo", "Ser referência em castanha sustentável no estado"); pg.click("#btnAddEst")
    ok("Etapa 1 completa", "completo" in bola(pg, "e1"))
    pg.screenshot(path=str(SAIDA / "02-etapa1.png"), full_page=True)

    # Etapa 2: valores e objetivos
    pg.click('nav button[data-pagina="e2"]')
    pg.fill("#v_novo", "Preço baixo da castanha in natura"); pg.click("#btnAddValor")
    respostas = {1: "Renda estável o ano todo", 3: "Jovens deixando o campo", 4: "Perder a safra por falta de armazenamento",
                 6: "Compradores querem qualidade constante", 8: "Cuidar da caatinga"}
    for n, t in respostas.items():
        pg.click(f'[data-perg="{n}"]'); pg.fill("#v_resp", t); pg.click("#btnAddResp")
    objs = ["Aumentar o preço recebido pela castanha", "Aumentar a renda dos cooperados", "Manter os jovens na cooperativa",
            "Reduzir as perdas pós-colheita", "Garantir qualidade constante do produto", "Conservar a caatinga"]
    for i, t in enumerate(objs, 1): pg.fill(f"#obj_v_{i}", t)
    ok("Etapa 2: 6 valores → 6 objetivos", "6 valor(es) anotado(s) → 6 objetivo(s) escrito(s)" in pg.inner_text("#contaValores"))
    ok("Etapa 2 completa", "completo" in bola(pg, "e2"))
    pg.screenshot(path=str(SAIDA / "03-etapa2.png"), full_page=True)

    # Etapa 3: fins e meios
    pg.click('nav button[data-pagina="e3"]')
    for k in [2, 3, 6]: pg.click(f'[data-fim="{k}"]')
    for k, alvos in [(1, [2]), (4, [2]), (5, [1])]:
        pg.click(f'[data-meio="{k}"]')
        for a in alvos: pg.click(f'[data-ajuda="{k}-{a}"]')
    ok("Etapa 3 completa (3 fins, 3 meios)", "completo" in bola(pg, "e3") and "fins): 3" in pg.inner_text("#resumoFM") and "meios: 3" in pg.inner_text("#resumoFM"))
    pg.screenshot(path=str(SAIDA / "04-etapa3.png"), full_page=True)

    # Etapa 4: hierarquia e rede
    pg.click('nav button[data-pagina="e4"]')
    pg.fill("#f_geral", "Uma cooperativa forte, com renda boa e duradoura")
    pg.fill("#sub_2", "Aumentar a renda média por família"); pg.click('[data-add-sub="2"]')
    pg.fill("#sub_2", "Reduzir a variação da renda entre safras"); pg.click('[data-add-sub="2"]')
    for p in ["essencial", "controlavel", "completo", "mensuravel", "operacional", "semRepeticao", "conciso", "compreensivel"]: pg.check(f"#prop_{p}")
    ok("Hierarquia com 5 fins e rede com 3 meios", pg.locator("#figHier .no-fim").count() == 5 and pg.locator("#figRede .no-meio").count() == 3)
    ok("Etapa 4 completa", "completo" in bola(pg, "e4"))
    pg.screenshot(path=str(SAIDA / "05-etapa4.png"), full_page=True)

    # Etapa 5: medidas (fins da ponta: 7, 8, 3 e 6)
    pg.click('nav button[data-pagina="e5"]')
    ok("Etapa 5: 4 objetivos da ponta", pg.locator("[data-medida]").count() == 4)
    medidas = [(7, "Renda média mensal da cooperativa por família", "R$ por mês", "natural", "400", "1200", "mais"),
               (8, "Diferença entre a melhor e a pior safra", "% da renda", "natural", "60%", "15%", "menos"),
               (3, "Jovens de 18 a 29 anos associados", "pessoas", "natural", "5", "40", "mais"),
               (6, "Estado da caatinga nas propriedades", "nível", "construida", "nível 1", "nível 3", "mais")]
    for k, nome, un, tipo, pior, melhor, sent in medidas:
        pg.fill(f"#m_nome_{k}", nome); pg.fill(f"#m_unid_{k}", un); pg.click(f'[data-mtipo="{k}-{tipo}"]')
        pg.fill(f"#m_pior_{k}", pior); pg.fill(f"#m_melhor_{k}", melhor); pg.select_option(f"#m_sent_{k}", sent)
    for j, t in enumerate(["Desmatamento avançando", "Área estável", "Área em recuperação"], 1): pg.fill(f"#m_niv_6_{j}", t)
    ok("Etapa 5 completa", "completo" in bola(pg, "e5"))
    pg.screenshot(path=str(SAIDA / "06-etapa5.png"), full_page=True)

    # Etapa 6: alternativas e oportunidades
    pg.click('nav button[data-pagina="e6"]')
    pg.fill("#alt_mesa", "Vender para outro atravessador"); pg.click("#btnAddMesa")
    for k, t in [(7, "Beneficiar a castanha na própria cooperativa"), (8, "Fundo de reserva para safras ruins"), (3, "Programa de jovens gestores"),
                 (6, "Manejo do cajueiro sem desmatar"), (4, "Armazém comunitário")]:
        pg.fill(f"#ideia_{k}", t); pg.click(f'[data-add-ideia="{k}"]')
    pg.check("#comb_2"); pg.check("#comb_6"); pg.fill("#comb_nome", "Beneficiamento próprio com armazém comunitário"); pg.click("#btnJuntar")
    for n in [1, 3, 4]: pg.check(f"#final_{n}")
    pg.fill("#alt_desc_7", "Pequena unidade de beneficiamento e armazém, com apoio de edital fictício.")
    pg.fill("#op_est_1", "Buscar selo de origem para a castanha da região"); pg.click('[data-add-op="1"]')
    ok("Etapa 6 completa (4 na lista final)", "completo" in bola(pg, "e6") and "4 na lista final" in pg.inner_text("#contaFinal"))
    pg.screenshot(path=str(SAIDA / "07-etapa6.png"), full_page=True)

    # Etapa 7: consequências (alternativas 1, 3, 4 e 7; objetivos 2 (de cima), 7, 8, 3, 6)
    pg.click('nav button[data-pagina="e7"]')
    notas = {1: [3, 3, 2, 1, 3], 3: [4, 3, 5, 3, 3], 4: [3, 3, 3, 5, 4], 7: [5, 5, 4, 4, 3]}
    textos = {(7, 7): "de R$ 600 para cerca de R$ 1.000", (1, 7): "cerca de R$ 650", (3, 8): "de 50% para cerca de 20%", (4, 3): "cerca de 30 jovens"}
    for A, ns in notas.items():
        for K, n in zip([2, 7, 8, 3, 6], ns):
            pg.select_option(f"#cq_n_{A}_{K}", str(n))
            if (A, K) in textos: pg.fill(f"#cq_t_{A}_{K}", textos[(A, K)])
    pg.fill("#melhor_7", "Incluir os jovens na gestão da unidade, para ganhar também em permanência dos jovens.")
    pg.fill("#conclusao", "O beneficiamento próprio com armazém é o mais forte em renda. O fundo de reserva é o melhor para a estabilidade. O grupo vai estudar a combinação dos dois, com os jovens na gestão.")
    ok("Etapa 7 completa", "completo" in bola(pg, "e7"))
    ok("Tabela com 4 alternativas e 5 objetivos (1 de cima)", pg.locator("#tabCons tbody tr").count() == 5 and pg.locator("#tabCons thead th").count() == 5)
    pg.screenshot(path=str(SAIDA / "08-etapa7.png"), full_page=True)

    # Relatório
    pg.click('nav button[data-pagina="relatorio"]')
    pg.fill("#f_autor", "Equipe fictícia de extensão")
    pg.fill("#f_inst", "Universidade do Sertão Imaginário (fictícia)")
    rel = pg.inner_text("#relatorio")
    ok("Relatório sem pendências", "Não há pendências." in rel)
    ok("Relatório traz o caso digitado", all(x in rel for x in ["Cooperativa Caju Forte", "Conservar a caatinga", "Área em recuperação", "Buscar selo de origem", "de R$ 600 para cerca de R$ 1.000"]))
    pg.screenshot(path=str(SAIDA / "09-relatorio-tela.png"), full_page=False)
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
    ok("Word: títulos, tabelas e 3 figuras", 'w:val="Heading1"' in doc and doc.count("<w:tbl>") >= 8 and len([n for n in z.namelist() if n.startswith("word/media/")]) == 3)
    ok("Word: autor na capa e texto do caso", "Equipe fictícia de extensão" in doc and "Fundo de reserva para safras ruins" in doc)
    with pg.expect_download() as dl:
        pg.click("#btnSalvar")
    dl.value.save_as(str(SAIDA / "estudo-caju.vft.json"))
    ok("Nenhuma conexão externa", not externos, externos)
    ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados:
    print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados. Arquivos em {SAIDA}")
sys.exit(1 if falhas else 0)
