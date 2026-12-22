"""Testes automáticos do Guia Robustness Analysis (Playwright): critérios de aceite da spec."""
import json, tempfile, sys, pathlib, random, re, time, zipfile
from fractions import Fraction as F
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

fonte = ARQ.read_text(encoding="utf-8")
ok("24: arquivo sem travessões (os dois caracteres)", "\u2014" not in fonte and "\u2013" not in fonte)
ok("18: arquivo único, sem scripts ou estilos externos", not re.search(r'<script[^>]+src=|<link[^>]+stylesheet', fonte))
ok("18: sem recursos de linguagem posteriores a 2017 (?. e ??)", not re.search(r'[\w)\]]\?\.[a-zA-Z(\[]| \?\? ', fonte))
comum = ARQ.parent.parent / "_comum" / "gerador-word.js"
if comum.exists(): ok("Gerador de Word igual ao de _comum", comum.read_text(encoding="utf-8").strip() in fonte)

def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")

def estudo(comp, notas):
    """Estudo pequeno. comp: uma linha por passo com s, n ou ? por chegada. notas: uma lista por futuro (mb b r mr d ?)."""
    nc = len(comp[0]); d = {"formato": "guia-robustez", "versao": 1, "comp": {}, "notas": {}}
    d["passos"] = [{"id": f"p{i}", "nome": f"passo {i}"} for i in range(1, len(comp) + 1)]
    d["futuros"] = [{"id": f"f{i}", "nome": f"futuro {i}"} for i in range(1, len(notas) + 1)]
    d["chegadas"] = [{"id": f"c{i}", "nome": f"chegada {i}"} for i in range(1, nc + 1)]
    for i, l in enumerate(comp, 1):
        for j, x in enumerate(l, 1):
            if x != "?": d["comp"][f"p{i}|c{j}"] = {"s": "sim", "n": "nao"}[x]
    for i, l in enumerate(notas, 1):
        for j, x in enumerate(l.split(), 1):
            if x != "?": d["notas"][f"c{j}|f{i}"] = {"n": x, "porque": ""}
    return d

def conta(comp, notas):
    """A mesma conta da ferramenta, escrita de outro jeito e fora da página."""
    r = {"rob": {}, "deb": {}, "dominados": {}, "doisLados": {}, "melhores": {}}
    P = range(1, len(comp) + 1); N = [l.split() for l in notas]; Fs = range(1, len(N) + 1)
    for p in P:
        for f in Fs:
            for m, s in (("rob", ("b", "mb")), ("deb", ("r", "mr"))):
                l = [j for j, x in enumerate(N[f - 1]) if x in s]
                r[m][f"P{p}F{f}"] = [sum(comp[p - 1][j] == "s" for j in l), len(l)]
    v = lambda m, p, f: F(*r[m][f"P{p}F{f}"]) if r[m][f"P{p}F{f}"][1] else None
    def vetor(p): return [x for f in Fs for x in ((v("rob", p, f) or 0), -(v("deb", p, f) or 0))]
    for p in P:
        q = [f"P{q}" for q in P if vetor(q) != vetor(p) and all(a >= b for a, b in zip(vetor(q), vetor(p)))]
        if q: r["dominados"][f"P{p}"] = q
    dif = {}
    for f in Fs:
        R = {p: v("rob", p, f) for p in P}; D = {p: v("deb", p, f) for p in P}
        if None in R.values(): continue
        dif[f] = max(R.values()) - min(R.values())
        r["melhores"][f"F{f}"] = [f"P{p}" for p in P if R[p] == max(R.values())] if max(R.values()) else []
        if dif[f] and None not in D.values() and max(D.values()) > min(D.values()):
            for p in P:
                if R[p] == max(R.values()) and D[p] == max(D.values()): r["doisLados"].setdefault(f"P{p}", []).append(f"F{f}")
    r["separa"] = None
    if len(dif) > 1 and len(comp) > 1: r["separa"] = [f"F{f}" for f in dif if dif[f] == max(dif.values())]
    return r

with sync_playwright() as pw:
    nav = pw.chromium.launch(); ctx = nav.new_context(accept_downloads=True); pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(ARQ.as_uri())
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    est = lambda: pg.evaluate("JSON.parse(JSON.stringify(ROB_TESTE.estado()))")
    ana = lambda: pg.evaluate("ROB_TESTE.analise()")
    def por(d): pg.evaluate("d => ROB_TESTE.por(d)", d)
    def confere(comp, notas):
        por(estudo(comp, notas)); a, c = ana(), conta(comp, notas); a["separa"] = a["separa"] and a["separa"]["fs"]
        return [k for k in c if a[k] != c[k]], a

    # ---- 23 e 22: tela inicial ----
    ok("23: Início com os blocos extras fechados", pg.evaluate("[...document.querySelectorAll('#conteudo details')].every(d => !d.open)") and pg.locator("#conteudo details.recolhe").count() == 4)
    ok("23: boas-vindas, título e Começar", pg.inner_text("#cartaoComecar h2") == "Bem-vindo ao Guia Robustness Analysis" and pg.locator("#f_titulo").count() == 1 and "Começar" in pg.inner_text("#btnEmBranco"))
    ok("23: cabeçalho sem frase de efeito", pg.locator("header p").count() == 0)
    ok("1: estudo novo em branco", est()["passos"] == [] and est()["decisao"] == "")
    pg.click("#cartaoAutores summary"); aut = pg.inner_text("#cartaoAutores")
    ok("22: texto-base e demais obras", "keeping your options open" in pg.inner_text("#livroBase") and all(x in aut for x in ["GUPTA", "ELTON", "KORNBLUTH", "WONG", "NAMEN", "BEST"]))
    dois = ["10.1287/mnsc.15.2.B18", "10.1057/jors.1972.72", "10.1016/0305-0483(75)90006-7", "10.1057/jors.1980.60", "10.1057/jors.1986.81", "10.1057/palgrave.jors.2600868", "10.1590/S0101-74382010000200002"]
    ok("22: DOI dos artigos", all(pg.locator(f'#cartaoAutores a[href="https://doi.org/{d}"]').count() == 1 for d in dois))
    pg.click("#sobreROB summary"); ok("22: faixa de autoria e figura", "Jonathan Rosenhead" in pg.inner_text("#faixaAutoria") and pg.locator("#figRob svg").count() == 1)

    # ---- 1, 21 e 23: etapas livres ----
    for i in range(1, 8):
        ir(f"e{i}"); txt = pg.evaluate(f"document.querySelector('#mais_e{i}').textContent")
        ok(f"1 e 23: etapa {i} abre vazia, com a caixa curta e a explicação fechada", "O que é esta etapa?" in pg.inner_text(".explica") and "vazio" in bola(pg, f"e{i}")
           and not pg.evaluate(f"document.querySelector('#mais_e{i}').open") and all(x in txt for x in ["Para que serve:", "Como fazer:", "Cuidado:"]) and pg.locator(f"#mais_e{i} p").count() == 4)
    ir("relatorio"); t = pg.inner_text("#relatorio")
    ok("16: relatório vazio sai e lista as pendências", "Pendências por etapa" in t and "Pelo menos 1 futuro" in t and "undefined" not in t and "NaN" not in t)
    with pg.expect_download() as dl0: pg.click("#btnWord")
    ok("16: Word do estudo vazio", zipfile.ZipFile(dl0.value.path()).testzip() is None)

    # ---- etapa 1 ----
    ir("e1"); pg.fill("#c_decisao", "Onde abrir a segunda loja?"); pg.fill("#c_horizonte", "2031")
    pg.fill("#inc_novo", "o movimento do centro"); pg.keyboard.press("Enter"); pg.fill("#part_novo", "Sócios"); pg.click("#btnAdd_part")
    pg.click("#serve_incerto_nao"); ok("Etapa 1: 'não' explica e sugere outro guia", "Guia VFT" in pg.inner_text("#aviso_incerto")); pg.click("#serve_incerto_sim")
    pg.click("#serve_partes_nao"); ok("Etapa 1: sem decisão por partes, sugere o SCA", "Guia SCA" in pg.inner_text("#aviso_partes")); pg.click("#serve_partes_sim")
    ok("Etapa 1 completa e sem aviso", "completo" in bola(pg, "e1") and pg.locator("#conteudo .avisos").count() == 0)

    # ---- 2: cadastrar, editar, reordenar, apagar ----
    ir("e2")
    for x in ["Alugar no centro", "Vender pela internet", "Esperar"]: pg.fill("#pas_novo", x); pg.click("#btnAdd_pas")
    pg.fill("#pas_desc_1", "Contrato de um ano"); pg.fill("#pas_compromete_1", "a reserva")
    ok("2: cadastrar passos com descrição", [p["nome"] for p in est()["passos"]] == ["Alugar no centro", "Vender pela internet", "Esperar"] and est()["passos"][0]["compromete"] == "a reserva")
    ir("e3"); ok("Etapa 3: as incertezas voltam como ajuda", "o movimento do centro" in pg.inner_text("#listaIncertezas"))
    pg.fill("#fut_novo", "Centro cheio"); pg.click("#btnAdd_fut"); ok("Etapa 3: avisa quando há só um futuro", pg.locator("#avisoUmFuturo").count() == 1)
    pg.fill("#fut_novo", "Centro vazio"); pg.click("#btnAdd_fut"); ok("Etapa 3: o aviso some", pg.locator("#avisoUmFuturo").count() == 0)
    pg.fill("#fut_desc_1", "a"); pg.fill("#fut_desc_2", "b"); ok("Etapa 3 completa", "completo" in bola(pg, "e3"))
    ir("e4")
    for x in ["Duas lojas", "Só internet"]: pg.fill("#che_novo", x); pg.click("#btnAdd_che")

    # ---- 4: compatibilidade por perguntas e no quadro ----
    ok("4: a primeira pergunta aparece", "Alugar no centro" in pg.inner_text("#perguntaComp") and "Duas lojas" in pg.inner_text("#perguntaComp"))
    for x in ["sim", "nao", "sim", "sim", "sim", "sim"]: pg.click(f"#comp_{x}")
    por_perguntas = est()["comp"]; ok("4: perguntas respondidas em ordem", pg.locator("#compPronto").count() == 1 and list(por_perguntas.values()) == ["sim", "nao", "sim", "sim", "sim", "sim"], por_perguntas)
    for x in ["P1-C1", "P2-C1", "P3-C1", "P1-C2", "P2-C2", "P3-C2"]: pg.click(f'[data-comp="{x}"]') if x == "P2-C1" else [pg.click(f'[data-comp="{x}"]') for _ in range(2)]
    ok("4: o quadro passa por sim, não e vazio", est()["comp"] == {}, est()["comp"])
    for x, n in {"P1-C1": 1, "P2-C1": 2, "P3-C1": 1, "P1-C2": 1, "P2-C2": 1, "P3-C2": 1}.items():
        for _ in range(n): pg.click(f'[data-comp="{x}"]')
    ok("4: quadro e perguntas dão o mesmo resultado", est()["comp"] == por_perguntas)

    # ---- 5: desenho ----
    ok("5: uma linha por 'sim'", pg.locator("#figCaminhos path[data-linha]").count() == 5)
    pg.click('#figCaminhos g[data-passo="P2"]'); ok("5: clicar no passo destaca", "deixa abertas 1 de 2" in pg.inner_text("#resumoPasso") and pg.get_attribute('[data-ver="P2"]', "aria-pressed") == "true" and pg.locator('#figCaminhos path[stroke-width="3"]').count() == 1)
    pg.click('[data-comp="P2-C1"]'); pg.click('[data-comp="P2-C1"]'); ok("5: o desenho acompanha a mudança", pg.locator("#figCaminhos path[data-linha]").count() == 6); pg.click('[data-comp="P2-C1"]')

    # ---- 6 e 9: notas ----
    ir("e5"); ok("6: contador", "0 de 4 notas" in pg.inner_text("#contaNotas")); pg.click('[data-nota="1-mb"]'); pg.click('[data-nota="2-d"]')
    ok("6: mostra um futuro por vez", pg.locator("#focoFuturo").count() == 1 and "Centro cheio" in pg.inner_text("#focoFuturo") and pg.locator("[data-nota-de]").count() == 2)
    pg.fill("#porque_1", "movimento garantido"); pg.click("#btnProxFuturo"); ok("6: segue para o próximo futuro", "Centro vazio" in pg.inner_text("#focoFuturo") and "2 de 4 notas" in pg.inner_text("#contaNotas"))
    ir("e6"); ok("9: aviso de resultado parcial e de dúvida", "2 notas" in pg.inner_text("#avisoParcial") and "1 nota está" in pg.inner_text("#avisoDuvidas"))
    ir("e5"); pg.click('[data-futuro="F2"]'); pg.click('[data-nota="1-r"]'); pg.click('[data-nota="2-mr"]'); ok("Etapa 5 completa", "completo" in bola(pg, "e5"))
    pg.click('[data-cel="C1-F1"]'); ok("6: clicar no quadro volta à nota", "Centro cheio" in pg.inner_text("#focoFuturo") and pg.input_value("#porque_1") == "movimento garantido")

    # ---- 8 ----
    ir("e6"); ok("8: futuro sem chegada boa mostra '-' e explica", pg.locator('[data-conta="rob-P1-F2"]').count() == 0 and "nenhuma chegada é boa" in pg.inner_text("#avisoSemBoa") and "NaN" not in pg.inner_text("#conteudo"))
    ok("8: futuro sem chegada ruim mostra '-'", pg.locator('[data-conta="deb-P1-F1"]').count() == 0 and "0 de 0" not in pg.inner_text("#conteudo"))

    # ---- 3 e 2: renomear e reordenar mantêm tudo ----
    e = est(); ir("e2"); pg.fill("#pas_nome_1", "Alugar na avenida"); pg.click('[data-desce="P1"]')
    d = est(); ok("3 e 2: mudar nome e ordem não apaga marcações", d["comp"] == e["comp"] and d["notas"] == e["notas"] and [p["nome"] for p in d["passos"]] == ["Vender pela internet", "Alugar na avenida", "Esperar"])
    pg.click('[data-sobe="P2"]')

    # ---- 13 e 14 ----
    ir("e7"); pg.click('[data-escolha="P2"]'); ok("13: lista o que fica aberto e o que se fecha", "C2 Só internet" in pg.inner_text("#ficaAberto") and "C1 Duas lojas" in pg.inner_text("#ficaFechado"))
    ok("Etapa 7: pede cuidado só para as ruins que continuam possíveis", pg.locator("#cuidado_2").count() == 1 and pg.locator("#cuidado_1").count() == 0); pg.fill("#cuidado_2", "manter o balcão")
    pg.fill("#sinal_novo", "lojas fechando"); pg.click("#btnAdd_sinal"); pg.select_option("#sinal_fut_1", label="F2 Centro vazio")
    ir("e3"); pg.click('[data-apagar="F2"]'); m = pg.inner_text("#modalMsg"); ok("14: apagar futuro avisa os efeitos", "2 notas" in m and "sinal" in m, m)
    pg.click("#modalCancelar"); ok("14: cancelar mantém", len(est()["futuros"]) == 2)
    pg.click('[data-apagar="F2"]'); pg.click("#modalOk"); pg.wait_for_timeout(50); d = est(); ok("14: apagar limpa notas e sinais", len(d["futuros"]) == 1 and len(d["notas"]) == 2 and d["sinais"][0]["futuro"] == "")
    ir("e2"); pg.click('[data-apagar="P2"]'); m = pg.inner_text("#modalMsg"); ok("14: apagar passo avisa os efeitos", "2 marcações" in m and "passo escolhido" in m, m); pg.click("#modalOk"); pg.wait_for_timeout(50)
    ok("14: apagar limpa marcações e escolha", len(est()["comp"]) == 4 and est()["escolha"] == "")
    ir("e4"); pg.click('[data-apagar="C2"]'); ok("14: apagar chegada avisa o cuidado", "cuidado" in pg.inner_text("#modalMsg")); pg.click("#modalOk"); pg.wait_for_timeout(50); ok("14: cuidado some junto", est()["cuidados"] == {})

    # ---- 7 e 11: casos conferidos à mão ----
    dif, a = confere(["ssn", "snn"], ["b b r"]); ok("7: 2 de 2 e 1 de 2", a["rob"] == {"P1F1": [2, 2], "P2F1": [1, 2]} and a["deb"]["P1F1"] == [0, 1] and not dif, a)
    ok("11: quem perde em tudo", a["dominados"] == {"P2": ["P1"]}, a["dominados"])
    dif, a = confere(["sns", "sns"], ["b b r"]); ok("11: dois passos iguais em tudo não são apontados", a["dominados"] == {} and not dif)
    dif, a = confere(["sss", "snn"], ["b b r"]); ok("11: melhor numa medida e pior na outra não domina", a["dominados"] == {} and a["doisLados"] == {"P1": ["F1"]} and not dif, a)
    dif, a = confere(["ss", "ss"], ["b r", "r b"]); ok("7: passos empatados, nenhum futuro separa", a["melhores"]["F1"] == ["P1", "P2"] and a["separa"] == ["F1", "F2"] and a["doisLados"] == {} and not dif, a)
    dif, a = confere(["s?", "n?"], ["b ?", "d r"]); ok("9: vazio e em dúvida ficam fora", a["rob"]["P1F1"] == [1, 1] and a["rob"]["P1F2"] == [0, 0] and a["duvidas"] == 1 and a["notasVazias"] == 1 and a["compVazias"] == 2 and not dif, a)

    # ---- 7: estudos sorteados, contra a conta feita fora da página ----
    random.seed(12); ruins = []; ndom = 0
    for k in range(300):
        nc = random.randint(1, 9); comp = ["".join(random.choice("ssnn?") for _ in range(nc)) for _ in range(random.randint(1, 6))]
        notas = [" ".join(random.choice(["mb", "b", "r", "mr", "d", "?"]) for _ in range(nc)) for _ in range(random.randint(1, 4))]
        dif, a = confere(comp, notas); ndom += bool(a["dominados"])
        if dif: ruins.append((comp, notas, dif))
    ok(f"7 e 11: 300 estudos sorteados batem com a conta independente ({ndom} com passo dominado)", not ruins and ndom > 30, ruins[:1])

    # ---- avisos da etapa 4 ----
    por(estudo(["snn", "nnn"], ["b r r"])); ir("e4"); t = pg.inner_text("#avisosE4")
    ok("Etapa 4: chegada sem passo, passo sem chegada e chegadas iguais", "Nenhum passo leva à chegada “C2" in t and "“P2 passo 2” não leva" in t and "C2 chegada 2” e “C3 chegada 3” têm as mesmas" in t, t)

    # ---- 15: tamanho máximo ----
    comp = ["".join(random.choice("sn") for _ in range(20)) for _ in range(8)]; notas = [" ".join(random.choice(["mb", "b", "r", "mr"]) for _ in range(20)) for _ in range(6)]
    por(estudo(comp, notas)); tempos = {}
    for x in ["e2", "e3", "e4", "e5", "e6", "e7", "relatorio"]: t0 = time.time(); ir(x); pg.evaluate("document.body.offsetHeight"); tempos[x] = round(time.time() - t0, 2)
    ok("15: tamanho máximo, cada tela em menos de 2 s", max(tempos.values()) < 2, tempos)
    ir("e4"); ok("2: limites respeitados e aviso de muitas chegadas", pg.locator("#che_novo").count() == 0 and pg.locator("#avisoMuitas").count() == 1)
    ir("e2"); ok("2: limite de 8 passos", pg.locator("#pas_novo").count() == 0 and "Limite de 8" in pg.inner_text("#pas_limite"))

    # ---- exemplo ----
    pg.click("#btnExemplo"); pg.click("#modalOk"); pg.wait_for_timeout(200); a = ana()
    ok("Exemplo com as 7 etapas completas", all("completo" in bola(pg, f"e{i}") for i in range(1, 8)))
    spec = {"P1": "4/6 1/4 1/3 0/2 2/3 3/4", "P2": "2/6 1/4 3/3 1/2 2/3 0/4", "P3": "6/6 4/4 2/3 1/2 2/3 4/4", "P4": "2/6 3/4 1/3 1/2 0/3 2/4", "P5": "1/6 0/4 2/3 1/2 2/3 0/4"}
    ok("7: exemplo igual à tabela da spec", all(" ".join(f"{n}/{t}" for m in ("rob", "deb") for n, t in [a[m][f"{p}F{f}"] for f in (1, 2, 3)]) == v for p, v in spec.items()))
    ok("7: destaques do exemplo", a["dominados"] == {"P5": ["P2"]} and a["separa"]["fs"] == ["F2"] and a["melhores"] == {"F1": ["P3"], "F2": ["P3"], "F3": ["P2"]})
    ir("e6"); pg.click('[data-conta="rob-P4-F2"]'); t = pg.inner_text("#detalhe_rob")
    ok("10: clicar mostra as chegadas contadas", "3 das 4" in t and all(x in t.split("Ficam fechadas")[0] for x in ["C3", "C4", "C6"]) and "C7" in t.split("Ficam fechadas")[1], t)
    pg.click('[data-conta="deb-P3-F3"]'); ok("10: também na debilidade", "4 das 4" in pg.inner_text("#detalhe_deb"))
    ok("12: sem média nem nota final na tela", not re.search(r"\b(média geral|nota final|pontuação|ranking)\b", pg.inner_text("#conteudo"), re.I) and pg.locator("#quadro_rob thead th").count() == 4)
    for i in range(1, 8):
        ir(f"e{i}"); tt = pg.evaluate("document.querySelector('#conteudo').textContent")
        ok(f"21: etapa {i} com selo técnico e explicações fechadas", pg.locator("#conteudo .selo").count() > 0 and ("Saiba mais" in tt or "De onde vem o número?" in tt) and pg.evaluate("[...document.querySelectorAll('#conteudo details')].every(d => !d.open)"))
    ok("Privacidade: participantes por papel", [p["nome"] for p in est()["participantes"]] == ["Diretoria", "Gerência de frota", "Setor financeiro", "Representantes dos motoristas"])

    # ---- 16: relatório do exemplo ----
    ir("relatorio"); t = pg.inner_text("#relatorio")
    ok("16: capítulos, regra da conta, pendências e referências", all(x in t for x in ["Regra de cálculo", "4 de 6 (0,67)", "Não há pendências", "KORNBLUTH", "Sinais, responsáveis"]) and t.count("Proposto por") == 8 and "undefined" not in t, t.count("Proposto por"))
    ok("16: leituras próprias da ferramenta identificadas", t.count("para a ferramenta") == 2)
    ok("16: PDF gerado", len(pg.pdf(format="A4")) > 30000)
    with pg.expect_download() as dlw: pg.click("#btnWord")
    zw = zipfile.ZipFile(dlw.value.path()); docw = zw.read("word/document.xml").decode("utf-8")
    ok("Word: nome termina em -relatorio.docx", dlw.value.suggested_filename.endswith("-relatorio.docx"))
    ok("Word: títulos com estilo", all(f'w:val="{x}"' in docw for x in ["Heading1", "Heading2", "Caption"]))
    ok("Word: tabelas de verdade", docw.count("<w:tbl>") == pg.locator("#relatorio table").count() == 12, docw.count("<w:tbl>"))
    ok("Word: 2 figuras como imagem", len([n for n in zw.namelist() if n.startswith("word/media/")]) == 2)
    ok("Word: sem travessões", "\u2014" not in docw and "\u2013" not in docw)

    # ---- 17: guarda e arquivo ----
    pg.fill("#f_autor", "Autora de Teste"); pg.wait_for_timeout(500); e1 = est()
    ok("17: o autor não vai para a guarda automática", "Autora de Teste" not in pg.evaluate("JSON.stringify(localStorage)") and "Autora de Teste" in pg.inner_text("#relatorio"))
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    ok("17: salva em .robustez.json", dl.value.suggested_filename.endswith(".robustez.json"), dl.value.suggested_filename)
    tmp = pathlib.Path(tempfile.mkdtemp()) / "a.robustez.json"; dl.value.save_as(tmp)
    pg.reload(); ok("17: recarregar a página mantém o estudo", est() == e1)
    pg.click("#btnNovo"); pg.click("#modalOk"); pg.wait_for_timeout(100); ok("Resetar deixa em branco", est()["passos"] == [])
    pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(400); ok("17: abrir devolve o mesmo estudo", est() == e1)
    d = json.loads(tmp.read_text(encoding="utf-8")); d["passos"][0]["nome"] = 5; d["passos"] += [{"id": "P2", "nome": "repetido"}, {"id": "__proto__", "nome": "ruim"}, None, {"id": "x9", "nome": "<img src=x onerror=alert(1)>"}]
    d["comp"].update({"P1|C1": "talvez", "zz|C1": "sim"}); d["notas"]["C1|F1"] = {"n": "constructor", "porque": 3}; d["escolha"] = "nada"; d["sinais"] = [{"id": "s1", "sinal": "a", "futuro": "zz"}]; d["cuidados"] = None; d["serve"] = [1]
    tmp = tmp.with_name("b.robustez.json"); tmp.write_text(json.dumps(d), encoding="utf-8"); pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(200); pg.click("#modalOk"); pg.wait_for_timeout(300); e = est()
    ok("17: arquivo com dados estragados é limpo", [p["id"] for p in e["passos"]] == ["P1", "P2", "P3", "P4", "P5", "x9"] and e["passos"][0]["nome"] == "" and "P1|C1" not in e["comp"] and "zz|C1" not in e["comp"] and "C1|F1" not in e["notas"] and e["escolha"] == "" and e["sinais"][0]["futuro"] == "", e["passos"])
    for x in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: ir(x)
    ok("Texto do usuário nunca vira código", pg.locator("#conteudo img").count() == 0 and "<img src=x" in pg.inner_text("#relatorio"))
    pg.set_input_files("#arquivo", str(ARQ)); pg.wait_for_timeout(300); n = 0
    while pg.is_visible("#modal") and n < 3: msg = pg.inner_text("#modalMsg"); pg.click("#modalOk"); pg.wait_for_timeout(150); n += 1
    ok("17: arquivo errado avisa e não muda nada", est() == e and "não" in msg.lower(), msg)

    # ---- apagar dados e tela estreita ----
    pg.click("#btnApagar"); pg.click("#modalOk"); pg.wait_for_timeout(200); ok("Apagar dados deste navegador", pg.evaluate("localStorage.length") == 0 and est()["passos"] == [])
    pg.click("#btnExemplo"); pg.wait_for_timeout(200); pg.set_viewport_size({"width": 400, "height": 800})
    for x in ["inicio"] + [f"e{i}" for i in range(1, 8)] + ["relatorio"]:
        ir(x); larg = pg.evaluate("document.documentElement.scrollWidth"); ok(f"Tela estreita sem rolagem lateral ({x})", larg <= 402, larg)
    ok("20: interface em português nos botões", not re.search(r"\b(Save|Open|Delete|Next|Back)\b", pg.inner_text("body")))
    ok("19: nenhuma conexão externa automática", not externos, externos)
    ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
