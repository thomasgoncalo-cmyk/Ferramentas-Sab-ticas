"""Testes automáticos do Guia Planejamento Interativo (Playwright): critérios de aceite da spec."""
import json, pathlib, random, re, sys, tempfile, time, zipfile
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

fonte = ARQ.read_text(encoding="utf-8")
ok("28: arquivo sem travessões (os dois caracteres)", "\u2014" not in fonte and "\u2013" not in fonte)
ok("22: arquivo único, sem scripts ou estilos externos", not re.search(r'<script[^>]+src=|<link[^>]+stylesheet', fonte))
ok("22: sem recursos de linguagem posteriores a 2017 (?. e ??)", not re.search(r'[\w)\]]\?\.[a-zA-Z(\[]| \?\? ', fonte))
comum = ARQ.parent.parent / "_comum" / "gerador-word.js"
if comum.exists(): ok("Gerador de Word igual ao de _comum", comum.read_text(encoding="utf-8").strip() in fonte)

def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")

# ---------- contas independentes, escritas de outro jeito e fora da página ----------
def projecao_fora(m, anos):
    """Ano a ano, somando ou multiplicando o anterior (a página usa a fórmula direta)."""
    v, t = [m["_h"]], m["_t"] * {"sobe": 1, "cai": -1, "igual": 0}[m["dir"]]
    for _ in range(anos): v.append(v[-1] * (100 + t) / 100 if m["modo"] == "pct" else v[-1] + t)
    passou = [i for i, x in enumerate(v) if m["lado"] and (x > m["_l"] + 1e-9 if m["lado"] == "max" else x < m["_l"] - 1e-9)]
    return v, (passou[0] if passou else None)
def plano_fora(d):
    """Percorre todos os caminhos possíveis entre os meios (a página guarda resultados parciais)."""
    M = {m["id"]: m for m in d["meios"] if m["sit"] == "esc"}; P = {l["id"]: l["prazo"] for l in d["lacunas"]}; dur = {i: int(m["meses"] or 0) for i, m in M.items()}
    antes = {i: [a for a in m["antes"] if a in M] for i, m in M.items()}; depois = {i: [j for j in M if i in antes[j]] for i in M}
    def cadeias(i, viz): return [[i]] + [[i] + c for v in viz[i] for c in cadeias(v, viz)]
    r = {}
    for i in M:
        cedo = max(sum(dur[x] for x in c[1:]) for c in cadeias(i, antes))
        limites = [(int(P[l]) - sum(dur[x] for x in c), l if len(c) == 1 else c[1]) for c in cadeias(i, depois) for l in M[c[-1]]["lacs"] if P[l] != ""]
        tarde = min((x[0] for x in limites), default=None)
        r[i] = {"cedo": cedo, "tarde": tarde, "folga": None if tarde is None else tarde - cedo, "manda": sorted({x[1] for x in limites if x[0] == tarde})}
    feito = {}
    while len(feito) < len(M):
        for i in M:
            if i not in feito and all(a in feito for a in antes[i]):
                ini = int(M[i]["inicio"]) if M[i]["inicio"] != "" else max([feito[a][1] for a in antes[i]], default=0); feito[i] = (ini, ini + dur[i])
    for i in M:
        ini, fim = feito[i]; x = r[i]; x["ini"], x["fim"] = ini, fim
        x["prob"] = ["nao"] if x["folga"] is not None and x["folga"] < 0 else ["antes"] * sum(ini < feito[a][1] for a in antes[i]) + (["depois"] if x["tarde"] is not None and ini > x["tarde"] else [])
    return r
def sorteia_plano(rd):
    L = [{"id": f"l{i}", "nome": f"Lacuna {i}", "prazo": rd.choice(["", "3", "6", "12", "18", "24", "30"])} for i in range(rd.randint(1, 4))]; n = rd.randint(1, 9); ordem = list(range(n)); rd.shuffle(ordem); M = []
    for i in range(n):
        ant = [f"m{j}" for j in range(n) if ordem[j] < ordem[i] and rd.random() < .3]
        M.append({"id": f"m{i}", "nome": f"Meio {i}", "sit": rd.choice(["esc", "esc", "esc", "esc", "estudo", "desc"]), "lacs": [l["id"] for l in L if rd.random() < .35], "antes": ant, "meses": str(rd.randint(0, 9)), "inicio": rd.choice(["", "", str(rd.randint(0, 20))])})
    return {"formato": "guia-interativo", "lacunas": L, "meios": M}
TEM = ["mais", "guardar", "ceder"]; TIPOS = TEM + ["menos", "trocar", "adiar", "usar"]
def sorteia_rec(rd):
    v = lambda a, b: [str(rd.randint(a, b)) if rd.random() < .8 else "" for _ in range(6)]
    R = [{"id": f"r{i}", "nome": f"Recurso {i}", "tipo": rd.choice(["dinheiro", "pessoas", "materiais"]), "tem": v(0, 50)} for i in range(3)]
    return {"formato": "guia-interativo", "nper": rd.randint(1, 6), "recursos": R, "necs": [{"id": f"k{i}", "rec": f"r{rd.randint(0, 2)}", "vals": v(0, 30)} for i in range(8)], "ajustes": [{"id": f"j{i}", "rec": f"r{rd.randint(0, 2)}", "tipo": rd.choice(TIPOS), "vals": v(-20, 20)} for i in range(6)]}
def rec_fora(d, i):
    n = d["nper"]; rid = f"r{i}"; N = lambda l: [int(x or 0) for x in l[:n]]; S = lambda ls: [sum(c) for c in zip(*ls)] if ls else [0] * n
    p = S([N(x["vals"]) for x in d["necs"] if x["rec"] == rid]); t = N(d["recursos"][i]["tem"]); a = [x for x in d["ajustes"] if x["rec"] == rid]
    p2 = S([p] + [N(x["vals"]) for x in a if x["tipo"] not in TEM]); t2 = S([t] + [N(x["vals"]) for x in a if x["tipo"] in TEM])
    return {"precisa": p, "tem": t, "dif": [y - x for x, y in zip(p, t)], "precisa2": p2, "tem2": t2, "dif2": [y - x for x, y in zip(p2, t2)]}
# texto fora da caixa, ou caixa e texto fora do desenho, nas figuras
VAZA = """sel => { const r = []; document.querySelectorAll(sel).forEach(s => { const W = s.viewBox.baseVal.width, H = s.viewBox.baseVal.height;
  s.querySelectorAll('text').forEach(t => { const b = t.getBBox(); if (b.x < -.5 || b.x + b.width > W + .5 || b.y < -1 || b.y + b.height > H + 1) r.push('fora do desenho: ' + t.textContent); });
  s.querySelectorAll('g').forEach(g => { const c = g.querySelector('[data-caixa]'); if (!c) return; const a = c.getBBox(); g.querySelectorAll('text').forEach(t => { const b = t.getBBox(); if (b.x < a.x - .5 || b.x + b.width > a.x + a.width + .5 || b.y < a.y - 1 || b.y + b.height > a.y + a.height + 1.5) r.push('vaza: ' + t.textContent); }); }); }); return r; }"""
ALTURA = "[...document.querySelectorAll('#relatorio svg')].map(s => s.viewBox.baseVal.height / s.viewBox.baseVal.width)"

with sync_playwright() as pw:
    nav = pw.chromium.launch(); ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}); pg = ctx.new_page(); pg.set_default_timeout(8000)
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e))); pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(ARQ.as_uri())
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]'); op = lambda x: pg.click(f'[data-op="{x}"]')
    est = lambda: pg.evaluate("JSON.parse(JSON.stringify(INTER_TESTE.estado()))"); plano = lambda: pg.evaluate("INTER_TESTE.plano()")
    txt = lambda s: pg.inner_text(s); ha = lambda s: pg.locator(s).count() > 0
    pend = lambda i: pg.evaluate(f"itensEtapa('e{i}').filter(x => !x[1]).map(x => x[0])")
    def sim(): pg.click("#modalOk"); pg.wait_for_timeout(50)
    def por(d): pg.evaluate("d => INTER_TESTE.por(d)", d)
    def exemplo():
        pg.click("#btnExemplo"); pg.wait_for_timeout(50)
        if pg.locator("#modal").is_visible(): sim()
    def mais(k, t): pg.fill(f"#{k}_novo", t); pg.click(f"#btnAdd_{k}")

    # ---- 17, 26 e 27: Início ----
    ok("27: Início enxuto, com tudo fechado", pg.locator("#conteudo details[open]").count() == 0 and "Começar pela etapa 1" in txt("#btnEmBranco"))
    ok("27: link Todos os guias", pg.get_attribute("#btnTodosGuias", "href") == "../index.html")
    ok("26: autores e referências no Início", all(x in pg.text_content("#cartaoAutores") for x in ["ACKOFF", "MAGIDSON", "HAFTOR", "JACKSON"]) and "Russell L. Ackoff" in pg.text_content("#faixaAutoria"))
    alvos = pg.evaluate("[...document.querySelectorAll('#tabDif [data-guia]')].map(a => a.getAttribute('href'))"); ok("17: diferença para os outros guias, com links que existem", len(alvos) >= 3 and all((ARQ.parent / a).resolve().is_file() for a in alvos), alvos)
    pg.click("#difGuias summary"); pg.locator("#tabDif [data-guia]").first.click(); ok("17: o link abre o outro guia", "13-guia" not in pg.url and pg.title().startswith("Guia"), pg.url); pg.go_back(); pg.wait_for_timeout(200)

    # ---- 1 e 25: abas livres com o estudo vazio ----
    ok("1: estudo novo em branco", est()["passos"] == [] and est()["meios"] == [] and all("vazio" in bola(pg, f"e{i}") for i in range(1, 8)))
    for i in range(1, 8):
        ir(f"e{i}"); ok(f"1 e 27: etapa {i} abre vazia, com explicação fechada", ha(f"#cartao_e{i}") and not pg.evaluate(f"document.querySelector('#mais_e{i}').open") and all(x in pg.text_content(f"#mais_e{i}") for x in ["Para que serve", "Como fazer", "Cuidado"]))
        ok(f"25: etapa {i} com selos e saiba mais fechado", pg.locator("#conteudo .selo").count() >= 3 and pg.locator("#conteudo details.saiba[open]").count() == 0 and pg.locator("#conteudo details.saiba").count() >= 1)
        ok(f"7: etapa {i} vazia não acusa falta de ligação", not any(ha(x) for x in ["#avisoAmea", "#avisoQual", "#avisoPeca", "#avisoFalta", "#avisoHorizonte"]))
    ir("relatorio"); t = txt("#relatorio"); ok("19: relatório do estudo vazio lista pendências", "Pendências por etapa" in t and "undefined" not in t and "NaN" not in t)
    with pg.expect_download() as dl: pg.click("#btnWord")
    ok("19: Word do estudo vazio sai inteiro", zipfile.ZipFile(dl.value.path()).testzip() is None)

    # ---- 2: cadastro em todas as listas ----
    onde = {"passo": 1, "afet": 1, "med": 1, "obst": 2, "amea": 2, "qual": 3, "peca": 3, "lac": 4, "meio": 5, "rec": 6}; ruim = []
    for k, i in onde.items():
        ir(f"e{i}"); mais(k, "Um\n- Dois\n3. Três"); L = pg.evaluate(f"KIND['{k}'].l"); nomes = lambda: [x["nome"] for x in est()[L]]
        if nomes() != ["Um", "Dois", "Três"]: ruim.append((k, "lote", nomes()))
        pg.fill(f"#{k}_nome_2", "Mudado"); op(f"desce-{k}1")
        if nomes() != ["Mudado", "Um", "Três"]: ruim.append((k, "ordem", nomes()))
        pg.click(f'[data-apagar="{k}3"]')
        if nomes() != ["Mudado", "Um"]: ruim.append((k, "apagar", nomes()))
    ok("2: colar em lote, editar, reordenar e apagar nas 10 listas", not ruim, ruim)

    # ---- 3 e 4: projeções ----
    ir("e1"); pg.fill("#med_hoje_1", "abc"); ok("Número mal escrito avisa", ha("#avisoNumero")); pg.fill("#med_hoje_1", "1.000"); ok("E o aviso some enquanto se escreve", not ha("#avisoNumero"))
    ir("e2"); ok("4: sem projeção, sem gráfico", not ha("#naoPrevisao")); pg.select_option("#proj_dir_1", "sobe"); pg.fill("#proj_taxa_1", "10"); pg.select_option("#proj_modo_1", "pct"); pg.select_option("#proj_lado_1", "max"); pg.fill("#proj_lim_1", "1.300")
    ok("3: à mão: 1.000 mais 10% por ano dá 1.611 em 5 anos e passa de 1.300 no ano 3", "1.611" in txt("#frase_1") and "ano 3" in txt("#frase_1"), txt("#frase_1")); ok("4: o aviso aparece com o gráfico", "Isto não é uma previsão" in txt("#naoPrevisao") and ha("#grafProj svg"))
    pg.fill("#proj_taxa_1", "-3"); ok("Taxa negativa pede para usar o sentido", ha("#taxaRuim_1")); pg.select_option("#proj_dir_1", "cai"); pg.fill("#proj_taxa_1", "300"); pg.select_option("#proj_modo_1", "valor"); ok("Conta abaixo de zero avisa", ha("#negativo_1"))
    rd = random.Random(13); ruim = []
    for i in range(200):
        anos = rd.randint(3, 10); ms = []
        for j in range(3):
            h, tx, l = rd.randint(1, 900) / 10, rd.randint(0, 200) / 10, rd.randint(1, 1500) / 10; br = lambda x: str(x).replace(".", ",")
            ms.append({"id": f"n{j}", "nome": f"m{j}", "hoje": br(h), "taxa": br(tx), "limite": br(l), "dir": rd.choice(["sobe", "cai", "igual"]), "modo": rd.choice(["pct", "valor"]), "lado": rd.choice(["", "min", "max"]), "_h": h, "_t": tx, "_l": l})
        por({"formato": "guia-interativo", "anos": anos, "medidas": ms}); r = pg.evaluate("[0,1,2].map(i => INTER_TESTE.projecao(i))")
        for m, x in zip(ms, r):
            v, c = projecao_fora(m, anos)
            if len(x["vals"]) != len(v) or any(abs(a - b) > 1e-6 for a, b in zip(x["vals"], v)) or x["cruza"] != c: ruim.append((m, x, v, c))
    ok("3: 600 projeções sorteadas, valores e ano do limite iguais à conta de fora", not ruim, ruim[:1])

    # ---- 8, 9 e 12: prazos ----
    ruim = {k: [] for k in ["cedo", "tarde", "folga", "ini", "fim", "manda", "prob"]}; negativos = varios = 0
    for i in range(300):
        d = sorteia_plano(rd); por(d); r = plano(); f = plano_fora(d)
        if set(r) != set(f): ruim["cedo"].append(i); continue
        for m in f:
            negativos += f[m]["folga"] is not None and f[m]["folga"] < 0; varios += len(f[m]["manda"]) > 1
            for k in ruim:
                a, b = r[m][k], f[m][k]
                if (sorted(a) if isinstance(a, list) else a) != (sorted(b) if isinstance(b, list) else b): ruim[k].append((i, m, a, b))
    ok("8: 300 planos sorteados, mais cedo, começar até e folga iguais à conta de fora", not (ruim["cedo"] or ruim["tarde"] or ruim["folga"]), {k: v[:2] for k, v in ruim.items()})
    ok("9: quem manda no prazo, igual", not ruim["manda"], ruim["manda"][:3]); ok("Começo, fim e problemas, iguais", not (ruim["ini"] or ruim["fim"] or ruim["prob"]), {k: v[:2] for k, v in ruim.items()}); ok("O sorteio inclui prazos que não cabem e empates", negativos > 20 and varios > 5, (negativos, varios))
    P = lambda ms, ls: {"formato": "guia-interativo", "lacunas": [{"id": f"l{i}", "nome": f"Lac {i}", "prazo": p} for i, p in enumerate(ls)], "meios": [dict({"id": f"m{i}", "nome": f"Meio {i}", "sit": "esc", "lacs": [], "antes": [], "meses": "0"}, **m) for i, m in enumerate(ms)]}
    ir("e5"); por(P([{"meses": "5"}, {"meses": "4", "antes": ["m0"], "lacs": ["l0"]}], ["6"]))
    t = txt("#prazoFrase_M1"); ok("10: precisaria ter começado antes de hoje", "Não cabe" in t and "3 meses antes de hoje" in t and "M2" in t and "L1" in t, t)
    t = txt("#prazoAviso_M1"); ok("10: quanto falta e as saídas", "Faltam 3 meses" in t and all(x in t for x in ["encurtar", "paralelo", "trocar", "adiar"]), t); ok("24: a tabela marca com sinal e palavra", "!" in txt('#tabPrazos tr[data-meio="M1"]') and "não cabe" in txt('#tabPrazos tr[data-meio="M1"]') and ha('#escada rect[data-barra="M1"][stroke-dasharray]'))
    pg.fill("#meses_M1", "2"); ok("Encurtar resolve, sem perder o foco", "Sem folga" in txt("#prazoFrase_M1") and not ha("#prazoAviso_M1") and pg.evaluate("document.activeElement.id") == "meses_M1", txt("#prazoFrase_M1"))
    pg.fill("#inicio_M2", "1"); ok("Começar antes de o outro terminar avisa", "antes de M1" in txt("#prazoAviso_M2")); pg.fill("#inicio_M2", "5"); ok("Começar tarde demais avisa", "3 meses depois do limite" in txt("#prazoAviso_M2") and "L1" in txt("#prazoAviso_M2")); pg.fill("#inicio_M2", "x"); ok("Mês mal escrito avisa", ha("#mesRuim_M2")); pg.fill("#inicio_M2", "")
    # ---- 11: círculos ----
    op("antes_M1-M2"); t = txt("#modalMsg"); ok("11: círculo direto recusado, com explicação", "volta em círculo" in t and est()["meios"][0]["antes"] == [], t); sim()
    por(P([{}, {"antes": ["m0"]}, {"antes": ["m1"]}], [])); op("antes_M1-M3"); ok("11: círculo indireto também", "volta em círculo" in txt("#modalMsg") and est()["meios"][0]["antes"] == []); sim()
    por(P([{"antes": ["m2"]}, {"antes": ["m0"]}, {"antes": ["m1", "m2"]}], [])); ok("11: arquivo com círculo abre sem ele", sum(len(m["antes"]) for m in est()["meios"]) == 2 and len(plano()) == 3)
    d = P([{"sit": "desc", "meses": "9", "motivo": "Muito caro"}, {"meses": "2", "antes": ["m0"], "lacs": ["l0"]}], ["6"]); por(d); r = plano(); ok("12: descartado não entra na conta", list(r) == ["m1"] and r["m1"]["cedo"] == 0); ir("relatorio"); t = txt("#relatorio"); ok("12: mas aparece no relatório com o motivo", "Descartado" in t and "Muito caro" in t)

    # ---- 13: recursos ----
    ruim = []
    for i in range(150):
        d = sorteia_rec(rd); por(d)
        for j in range(3):
            c = pg.evaluate("i => INTER_TESTE.conta(i)", j); f = rec_fora(d, j)
            if any(c[k] != f[k] for k in f): ruim.append((i, j, c, f))
    ok("13: 450 quadros de recursos sorteados, iguais à conta de fora", not ruim, ruim[:1])

    # ---- 16: exemplo ----
    exemplo(); e = est(); ok("16: exemplo completo nas 7 etapas", all("completo" in bola(pg, f"e{i}") for i in range(1, 8)), [pend(i) for i in range(1, 8)])
    v = pg.evaluate("[0,1,2].map(i => INTER_TESTE.projecao(i))"); ok("16: projeções 75, 6.605 e 0,44, com limites no ano 5", [round(x["vals"][5], 3) for x in v] == [75, 6605.136, 0.441] and [x["cruza"] for x in v] == [None, 5, 5], v)
    r = plano(); ok("16: prazos e folgas da spec", [(x["cedo"], x["tarde"], x["folga"], x["ini"]) for x in (r[m["id"]] for m in e["meios"][:10])] == [(0, 1, 1, 0), (3, 4, 1, 3), (0, 1, 1, 0), (3, 4, 1, 3), (11, 16, 5, 12), (0, 8, 8, 8), (0, 9, 9, 3), (0, 5, 5, 0), (11, 12, 1, 12), (23, 24, 1, 24)] and len(r) == 10)
    c = pg.evaluate("INTER_TESTE.conta(0)"); ok("16: dinheiro, antes e depois dos ajustes", c["dif"] == [-123, -219, 81] and c["dif2"] == [12, 1, 1], c)

    # ---- 5 e 6: desenho ----
    ir("e3"); t = txt("#abertura3"); ok("5: o desenho é para hoje, com as restrições pelo nome", all(x in t for x in ["hoje", "não para daqui a dez anos", "viabilidade tecnológica", "viabilidade operacional", "aprender e mudar"]), t)
    ok("6: 'não vão deixar' não reprova", ha("#nd_5") and not ha("#reprova_5") and pend(3) == [] and "não reprova" in txt("#nd_5")); op("peca_viavel_5-nao"); ok("Mas falhar numa restrição avisa", ha("#reprova_5") and len(pend(3)) == 1); op("peca_viavel_5-sim")
    # ---- 7: avisos de ligação, e só quando devido ----
    ok("7: exemplo sem avisos no desenho", ha("#ameaOk") and not ha("#avisoAmea") and not ha("#avisoQual")); op("impede_D3_A3"); ok("7: ameaça sem peça avisa", "A3" in txt("#avisoAmea") and "A1" not in txt("#avisoAmea")); op("impede_D3_A3"); op("peca_qual_1-Q1"); ok("7: qualidade sem peça avisa", "Q1" in txt("#avisoQual") and "Q2" not in txt("#avisoQual")); op("peca_qual_1-Q1"); ok("7: e os avisos somem", not ha("#avisoAmea") and not ha("#avisoQual"))
    ir("e4"); ok("7: toda peça analisada", not ha("#avisoPeca")); op("lac_peca_1-D1"); ok("7: peça sem análise avisa", "D1" in txt("#avisoPeca")); op("existe_1"); ok("7: marcar que já existe resolve", not ha("#avisoPeca")); op("existe_1"); op("lac_peca_1-D1")
    ok("Lacuna com medida usa os números das etapas 1 e 2", txt("#lac_hoje_2") == "R$ 0,30 por litro" and "R$ 0,44 por litro em 5 anos" in txt("#lac_nada_2"), txt("#lac_nada_2"))
    ir("e5"); ok("7: toda lacuna com meio escolhido", "falta escolher" not in txt("#porLacuna")); op("meio_sit_8-estudo"); ok("7: lacuna sem meio escolhido avisa", "falta escolher" in txt('#porLacuna [data-lac="L6"]') and "falta escolher" not in txt('#porLacuna [data-lac="L1"]')); op("meio_sit_8-esc"); ok("Convite para um segundo meio", "convite" in txt('#porLacuna [data-lac="L5"]') and "convite" not in txt('#porLacuna [data-lac="L1"]'))
    t = txt("#prazoFrase_M1"); ok("9: a frase diz quem manda e aonde leva", "M2" in t and "L1" in t and "Folga: 1 mês" in t, t); x = pg.evaluate("[...document.querySelectorAll('#tabPrazos tr[data-meio]')].map(e => e.dataset.meio)"); ok("Tabela do desenho até hoje", x[0] == "M10" and x[-1] == "M8", x)
    # ---- 2: mudar texto e ordem não desfaz ligações ----
    antes = est(); pr = plano(); pg.fill("#meio_nome_4", "Outro nome"); op("sobe-meio4"); x = est(); ok("2: mudar texto e ordem não desfaz ligações", plano() == pr and x["necs"] == antes["necs"] and "M3. Outro nome" in txt("#prazoFrase_M4"), txt("#prazoFrase_M4")); op("desce-meio3"); pg.fill("#meio_nome_4", antes["meios"][3]["nome"]); ok("2: e desfazer volta ao mesmo", est() == antes)

    # ---- 18: apagar com ligações ----
    pg.click('[data-apagar="meio4"]'); t = txt("#modalMsg"); ok("18: apagar avisa e lista as ligações", all(s in t for s in ["M5", "M9", "1 necessidade de recurso", "etapa 7"]), t); pg.click("#modalCancelar"); ok("18: cancelar não apaga", est() == antes); pg.click('[data-apagar="meio4"]'); sim(); x = est(); ok("18: confirmar desfaz as ligações", len(x["meios"]) == 11 and not any(antes["meios"][3]["id"] in json.dumps(m) for m in x["meios"] + x["necs"]))
    exemplo(); ir("e1"); pg.click('[data-apagar="med3"]'); t = txt("#modalMsg"); ok("18: medida lista ameaça e lacuna", "A2" in t and "L2" in t, t); sim(); ok("18: e a lacuna fica sem os números", "Lacunas sem um dos três lados: 1" in pend(4), pend(4))
    exemplo(); ir("e6"); pg.click('[data-apagar="rec1"]'); t = txt("#modalMsg"); ok("18: recurso avisa o que sai junto", "7 necessidades" in t and "3 ajustes" in t, t); sim(); x = est(); ok("18: e sai", len(x["necs"]) == 1 and len(x["ajustes"]) == 1)

    # ---- 13: recursos na tela ----
    exemplo(); ir("e6"); ok("13: sem falta depois dos ajustes", ha("#semFalta") and not ha("#avisoFalta")); pg.fill("#aj_3_p2", "200"); t = txt("#avisoFalta"); ok("13: a falta aparece no período certo", "ano 2: 19" in t and "ano 1" not in t, t); pg.fill("#aj_3_p2", "220"); ok("13: total que fecha não esconde falta: quadro tem os dois", "-123 (falta)" in txt("#quadro_rec_1") and "-261 (falta)" in txt("#quadro_rec_1")); ok("Pessoas não têm total", "Total" not in txt("#quadro_rec_2") and "Total" in txt("#quadro_rec_1"))
    ok("Gasto fora do tempo do meio: confirmado no exemplo", not ha("#foraTempo_1")); pg.fill("#nec_2_p3", "5"); ok("E lembrado quando não confirmado", "ano 3" in txt("#foraTempo_2")); op("continua_2"); ok("Confirmar tira o lembrete", not ha("#foraTempo_2")); pg.fill("#nec_2_p3", "0")
    pg.select_option("#c_nper", "2"); ok("Períodos que não cobrem o plano avisam", "mês 30" in txt("#avisoHorizonte")); pg.select_option("#c_nper", "3"); ok("E o aviso some", not ha("#avisoHorizonte")); pg.fill("#tem_1_p1", "muito"); ok("Valor que não é número avisa", "muito" in txt("#avisoNum6"))

    # ---- 14: diário ----
    exemplo(); ir("e7"); ok("Cartões na ordem de início", pg.evaluate("[...document.querySelectorAll('[id^=faz_]')].map(e => e.id)")[0::9] == ["faz_M8", "faz_M10"]); pg.click("#btnAdd_diario"); pg.fill("#d_texto_1", "Laboratório contratado"); op("d_feito_1-sim"); ok("14: feito e efeito são perguntas separadas", est()["diario"][0]["feito"] == "sim" and est()["diario"][0]["efeito"] == "" and not ha("#d_porque_1")); op("d_efeito_1-nao"); ok("14: feito, mas sem o efeito, pede o porquê", ha("#d_porque_1")); pg.fill("#d_porque_1", "Os laudos atrasam"); ir("relatorio"); t = txt("#relatorio"); ok("14: e vai para o relatório", "Laboratório contratado" in t and "Os laudos atrasam" in t and "Deu o efeito?" in t)
    # ---- 15: versões ----
    exemplo(); ir("e3"); antes = est(); pg.click("#btnVersao"); x = est(); ok("15: guardar versão não muda a que está em uso", len(x["versoes"]) == 2 and all(x[k] == antes[k] for k in antes if k != "versoes")); pg.fill("#c_missao", "Outra missão"); pg.fill("#peca_nome_1", "Outra peça"); ok("15: mudar o desenho não muda a versão guardada", est()["versoes"][1]["missao"] == antes["missao"] and est()["versoes"][1]["pecas"][0] == antes["pecas"][0]["nome"]); pg.click("#verv_2 summary"); ok("15: e ela pode ser lida", antes["missao"] in txt("#verv_2") and antes["pecas"][0]["nome"] in txt("#verv_2"))
    ir("e2"); pg.fill("#c_cenario", ""); ir("e2"); pg.click("#btnCenario"); t = est()["cenario"]; ok("Começo de cenário com o que já foi escrito", "120" in t and "75" in t and "As famílias saem" in t and "ano 5" in t, t)

    # ---- 24, 25 e acessibilidade ----
    exemplo(); rep = []
    for i in range(1, 8): ir(f"e{i}"); rep += pg.evaluate("[...document.querySelectorAll('[id]')].map(e => e.id).filter((x, i, v) => v.indexOf(x) !== i)")
    ok("Nenhum identificador repetido", not rep, rep[:5])
    f = pg.evaluate("(() => { const f = []; ['e1','e2','e3','e4','e5','e6','e7'].forEach(p => { irPara(p); document.querySelectorAll('#conteudo select, #conteudo textarea, #conteudo input[type=text]').forEach(x => { if (!x.getAttribute('aria-label') && !document.querySelector('label[for=\"' + x.id + '\"]') && !x.placeholder) f.push(x.id); }); }); return f; })()"); ok("Rótulo em todo campo", not f, f)
    ir("e3"); pg.focus('[data-op="impede_D1_A2"]'); pg.keyboard.press("Enter"); ok("Marcar pelo teclado, sem perder o foco", pg.evaluate("document.activeElement.dataset.op") == "impede_D1_A2" and pg.get_attribute('[data-op="impede_D1_A2"]', "aria-pressed") == "true"); pg.keyboard.press("Enter")

    # ---- 19 e 26: relatório ----
    ir("relatorio"); rel = txt("#relatorio"); ok("19: exemplo sem pendências", "Não há pendências" in rel and "undefined" not in rel and "NaN" not in rel); ok("4: aviso das projeções no relatório", "Isto não é uma previsão" in rel); ok("26: 'Proposto por' em cada capítulo do método", pg.locator("#relatorio .proposto").count() == 9)
    s = pg.evaluate(VAZA, "#relatorio svg"); nt = pg.locator("#relatorio table").count(); nf = pg.locator("#relatorio svg").count(); ok("19: 4 figuras, sem texto vazando", nf == 4 and not s, (nf, s[:4])); ok("O que fica para depois do plano", "Faltam as parcelas dos anos seguintes" in rel)
    ok("Legendas numeradas em ordem", re.findall(r"^Tabela (\d+):", rel, re.M) == [str(i) for i in range(1, nt + 1)], nt)
    with pg.expect_download() as dl: pg.click("#btnWord")
    z = zipfile.ZipFile(dl.value.path()); doc = z.read("word/document.xml").decode(); ok("19: Word com títulos, tabelas e figuras", 'w:val="Heading1"' in doc and 'w:val="Heading2"' in doc and doc.count("<w:tbl>") == nt and len([n for n in z.namelist() if n.startswith("word/media/")]) == nf, (doc.count("<w:tbl>"), nt))

    # ---- 21 e 23: guarda e arquivo ----
    pg.fill("#f_autor", "Fulano de Tal"); pg.wait_for_timeout(500); antes = est(); ok("23: o autor não vai para a guarda automática", "Fulano" not in pg.evaluate("localStorage.getItem('guia-interativo-estudo')"))
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    tmp = pathlib.Path(tempfile.mkdtemp()) / "x.interativo.json"; dl.value.save_as(tmp); ok("21: arquivo .interativo.json", dl.value.suggested_filename.endswith(".interativo.json"))
    pg.reload(); ok("21: o estudo volta ao recarregar", est() == antes); pg.click("#btnNovo"); sim(); ok("21: resetar", est()["meios"] == [] and "vazio" in bola(pg, "e2"))
    pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(400); ok("21: abrir o arquivo devolve tudo", est() == antes); ir("relatorio"); ok("21: o autor volta do arquivo", pg.input_value("#f_autor") == "Fulano de Tal")
    outro = tmp.with_name("ruim.json"); outro.write_text('{"formato":"guia-sca"}'); pg.set_input_files("#arquivo", str(outro)); sim(); pg.wait_for_timeout(300); ok("21: arquivo de outro guia é recusado", "não foi criado pelo Guia Planejamento Interativo" in txt("#modalMsg")); sim(); ok("21: e o estudo atual fica", est() == antes)
    X = '<img src=x onerror="window.furou=1">'; fixos = {"id", "formato", "dir", "modo", "lado", "part", "tipo", "area", "tec", "viavel", "med", "meio", "rec", "sit", "fechar", "sabe", "feito", "efeito_", "hoje", "taxa", "limite", "prazo", "meses", "inicio"}
    def suja(o, k=""):
        if isinstance(o, dict): return {c: suja(v, c) for c, v in o.items()}
        if isinstance(o, list): return o if k in ("quals", "impede", "pecas", "lacs", "antes", "med", "obst", "tem", "vals") and all(isinstance(v, str) for v in o) else [suja(v, k) for v in o]
        return X if isinstance(o, str) and k not in fixos else o
    x = suja(json.loads(tmp.read_text(encoding="utf-8"))); x["diario"] = [{"id": "y1", "texto": X, "porque": X, "muda": X, "data": X, "feito": "nao", "efeito": "talvez", "meio": "nada"}]; x["meios"][0]["antes"] = ["nada", "__proto__"]; x["meios"][1]["sit"] = "Q"; x["necs"].append({"id": "kz", "rec": "nada", "vals": ["1"]}); x["passos"].append({"id": "constructor", "nome": "a"}); x["passos"].append({"id": 'a"b', "nome": "a"}); x["nper"] = 99; x["anos"] = "5"; por(x)
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio", "inicio"]: ir(p); pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
    pg.wait_for_timeout(200); e = est(); ok("23: texto com código é mostrado como texto", pg.evaluate("window.furou") is None and X in e["missao"]); ok("21: ligações e escolhas inválidas são ignoradas", e["meios"][0]["antes"] == [] and e["meios"][1]["sit"] == "estudo" and len(e["necs"]) == 8 and len(e["passos"]) == 6 and e["nper"] == 3 and e["anos"] == 5 and e["diario"][0]["meio"] == "" and e["diario"][0]["efeito"] == "")

    # ---- 20: tamanho máximo ----
    G = "Atendimento domiciliar metropolitano extraordinário MMMMMMMMMMMMMMMM número %d"; I = lambda p, n, **k: [dict({"id": f"{p}{i}", "nome": G % i}, **{c: (f(i) if callable(f) else f) for c, f in k.items()}) for i in range(n)]
    d = {"formato": "guia-interativo", "missao": G % 0, "anos": 10, "nper": 6, "passos": I("s", 10), "afetados": I("w", 12, part="ainda"), "medidas": I("n", 6, un="unidades por mês", hoje="123.456.789", dir="sobe", taxa="15", modo="pct", lado="max", limite="200.000.000"), "obst": I("o", 10), "ameacas": I("a", 8, med=[f"n{i}" for i in range(6)], obst=[f"o{i}" for i in range(10)]), "quals": I("q", 20), "pecas": I("d", 25, quals=lambda i: [f"q{i % 20}"]), "lacunas": I("l", 25, pecas=lambda i: [f"d{i}"], hoje=G % 1, nada=G % 2, ideal=G % 3, prazo="110"),
         "meios": I("m", 30, sit="esc", tipo="projeto", lacs=lambda i: [f"l{i % 25}"], antes=lambda i: [f"m{j}" for j in range(max(0, i - 2), i)], meses="3", quem="Comissão", efeito=G % 4, medida=G % 5, aposta=G % 6), "recursos": I("r", 8, tipo="dinheiro", un="R$ mil", tem=["100000"] * 6), "necs": I("k", 40, rec=lambda i: f"r{i % 8}", meio=lambda i: f"m{i % 30}", vals=["99999"] * 6), "ajustes": I("j", 20, rec=lambda i: f"r{i % 8}", tipo="menos", vals=["-10"] * 6), "diario": I("y", 60, texto=G % 7)}
    por(d); t0 = time.time()
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: ir(p)
    ok("20: 8 telas no limite em menos de 8 s", time.time() - t0 < 8, time.time() - t0); s = pg.evaluate(VAZA, "#relatorio svg"); ok("20: figuras no limite sem texto vazando", not s, s[:6]); alt = pg.evaluate(ALTURA); ok("20: cada figura cabe numa folha", max(alt) <= 1.45, alt)
    W = pg.evaluate("[...document.querySelectorAll('#relatorio svg')].filter(s => s.querySelector('[data-barra]')).map(s => [s.viewBox.baseVal.width, s.viewBox.baseVal.height, s.querySelectorAll('[data-barra]').length, Math.min(...[...s.querySelectorAll('text')].map(t => parseFloat(getComputedStyle(t).fontSize)))])")[0]; esc = min(16 / W[0], 20 / W[1]) / 2.54 * 72; ok("20: escada com 30 meios, letra de 6 pontos ou mais em A4", W[2] == 30 and W[3] * esc >= 6, (W, W[3] * esc))
    larg = pg.evaluate("[document.documentElement.scrollWidth, innerWidth]"); ok("Sem rolagem da página para o lado", larg[0] <= larg[1], larg); ir("e5"); ok("Limite de 30 meios", not ha("#meio_novo")); T = pg.evaluate("() => { const e = document.querySelector('#meses_M1'), t = performance.now(); e.value = '4'; e.dispatchEvent(new Event('input', {bubbles:true})); document.body.offsetHeight; return performance.now() - t; }"); ok("20: escrever com 30 meios responde em até meio segundo", T < 500, T)
    ir("e1"); pg.click("#btnApagar"); sim(); ok("23: apagar os dados deste navegador", pg.evaluate("localStorage.getItem('guia-interativo-estudo')") is None and est()["meios"] == [])

    cel = nav.new_page(viewport={"width": 390, "height": 800}); cel.on("pageerror", lambda e: erros.append(str(e))); cel.goto(ARQ.as_uri()); cel.click("#btnExemplo"); cel.wait_for_timeout(200); larg = []
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio", "inicio"]: cel.click(f'nav button[data-pagina="{p}"]'); cel.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)"); larg.append(cel.evaluate("document.documentElement.scrollWidth"))
    ok("Celular: nenhuma página passa da largura da tela", max(larg) <= 390, larg)
    ok("23: nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
