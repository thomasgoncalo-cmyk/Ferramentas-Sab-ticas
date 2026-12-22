"""Testes automáticos do Guia VSM (Playwright): critérios de aceite da spec."""
import json, tempfile, sys, pathlib, random, re, time, zipfile, itertools
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

fonte = ARQ.read_text(encoding="utf-8"); spec = (ARQ.parent / "spec.md").read_text(encoding="utf-8")
ok("23: arquivo sem travessões (os dois caracteres)", "\u2014" not in fonte and "\u2013" not in fonte)
ok("17: arquivo único, sem scripts ou estilos externos", not re.search(r'<script[^>]+src=|<link[^>]+stylesheet', fonte))
ok("17: sem recursos de linguagem posteriores a 2017 (?. e ??)", not re.search(r'[\w)\]]\?\.[a-zA-Z(\[]| \?\? ', fonte))
comum = ARQ.parent.parent / "_comum" / "gerador-word.js"
if comum.exists(): ok("Gerador de Word igual ao de _comum", comum.read_text(encoding="utf-8").strip() in fonte)

R = ["sim", "parte", "nao", "ns", ""]
PERG = {"s2": ["info", "ajuda"], "s3": ["recursos", "conjunto", "dia"], "s3a": ["direto", "sabem", "melhoria"], "s4": ["acompanha", "tempo", "teste"], "s5": ["mesma", "miudezas", "participam"], "al": ["chega", "ouvido", "usar"]}
def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")
def julga(rs, falta=False):
    """A regra da spec, escrita de outro jeito e fora da página."""
    if falta: return "falta"
    s = set(rs)
    if s & {"nao", "parte"}: return "fraca"
    return "funciona" if s == {"sim"} else "esclarecer"
def sorteia(rd):
    d = {"formato": "guia-vsm", "versao": 1, "foco": {"nome": "Org", "bate": rd.choice(R)}, "areas": [], "atritos": [], "funcoes": {}, "disputa": rd.choice(["hoje", "amanha", "equilibrio", "ns", ""])}
    for i in range(rd.randint(0, 6)): d["areas"].append({"id": f"a{i}", "nome": f"área {i}", "tipo": rd.choice(["principal", "apoio", ""]), "serve": rd.choice(R), "r": {k: rd.choice(R) for k in ["sozinha", "recursos", "espera"]}})
    for i in range(rd.randint(0, 3)): d["atritos"].append({"id": f"t{i}", "nome": f"atrito {i}", "partes": [], "resolve": rd.choice(R)})
    for f, q in PERG.items(): d["funcoes"][f] = {"falta": rd.choice(["sim", "", "", ""]), "quem": [{"id": f"w{f}{i}", "nome": rd.choice(["Ana ", "ana", "Diretor", "DIRETÓR", "Agenda"])} for i in range(rd.randint(0, 2))], "r": {k: rd.choice(R) for k in q}}
    return d
def conta(d):
    F, princ = d["funcoes"], [a for a in d["areas"] if a["tipo"] == "principal"]
    n = lambda f, q: not F[f]["falta"] and F[f]["r"][q] == "nao"
    r = {"partes": [julga(a["r"].values()) for a in princ], "funcoes": {f: julga(list(F[f]["r"].values()) + ([t["resolve"] for t in d["atritos"]] if f == "s2" else []), F[f]["falta"]) for f in F}}
    papeis = {}
    for f in ["s2", "s3", "s3a", "s4", "s5"]:
        if not F[f]["falta"]:
            for q in F[f]["quem"]: papeis.setdefault(q["nome"].strip().lower().replace("ó", "o"), set()).add(f)
    regra = {"A1": d["foco"]["bate"] in ("parte", "nao"), "A2": any(a["r"]["sozinha"] == "nao" for a in princ), "A3": any(t["resolve"] == "nao" for t in d["atritos"]), "A4": n("s2", "ajuda"), "A5": n("s3", "dia"), "A6": F["s3"]["falta"],
             "A7": F["s3a"]["falta"] or n("s3a", "direto"), "A8": F["s4"]["falta"] or n("s4", "acompanha"), "A9": d["disputa"] == "hoje", "A10": d["disputa"] == "amanha", "A11": n("s5", "miudezas"), "A12": n("s5", "mesma"),
             "A13": F["al"]["falta"] or n("al", "chega"), "A14": any(a["tipo"] == "apoio" and a["serve"] == "nao" for a in d["areas"]), "A15": any(len(v) >= 3 for v in papeis.values())}
    r["sinais"] = [k for k, v in regra.items() if v]; return r

with sync_playwright() as pw:
    nav = pw.chromium.launch(); ctx = nav.new_context(accept_downloads=True); pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(ARQ.as_uri())
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    op = lambda x: pg.click(f'[data-op="{x}"]')
    est = lambda: pg.evaluate("JSON.parse(JSON.stringify(VSM_TESTE.estado()))")
    res = lambda: pg.evaluate("VSM_TESTE.resumo()")
    def por(d): pg.evaluate("d => VSM_TESTE.por(d)", d)
    def add(pre, *l):
        for x in l: pg.fill(f"#{pre}_novo", x); pg.click(f"#btnAdd_{pre}")
    def tipo(n, t): op(f"tipo_{n}-{t}"); pg.wait_for_timeout(60)

    # ---- 22 e 21: tela inicial ----
    ok("22: Início com os blocos extras fechados", pg.evaluate("[...document.querySelectorAll('#conteudo details')].every(d => !d.open)") and pg.locator("#conteudo details.recolhe").count() == 4)
    ok("22: boas-vindas, título e Começar", pg.inner_text("#cartaoComecar h2") == "Bem-vindo ao Guia VSM" and pg.locator("#f_titulo").count() == 1 and "Começar" in pg.inner_text("#btnEmBranco"))
    ok("22: cabeçalho sem frase de efeito e com 'Todos os guias'", pg.locator("header p").count() == 0 and pg.get_attribute("#btnTodosGuias", "href") == "../index.html")
    ok("1: estudo novo em branco", est()["areas"] == [] and est()["foco"]["nome"] == "")
    pg.click("#cartaoAutores summary"); aut = pg.inner_text("#cartaoAutores")
    ok("21: texto-base e demais obras", "Diagnosing the system" in pg.inner_text("#livroBase") and all(x in aut for x in ["Brain of the firm", "heart of enterprise", "PÉREZ RÍOS", "ESPEJO", "HOVERSTADT", "WALKER", "CARDOSO CASTRO", "RIZZOLI"]))
    ok("21: diz o que não foi lido", "não foram consultados" in pg.inner_text("#baseLida"))
    dois = re.findall(r"DOI:? (10\.[^\s,)]+?)\.?(?=[\s,)]|$)", spec.split("## 6.")[1].split("## 7.")[0], re.M)
    ok("21: todos os DOI da spec estão na página", len(set(dois)) >= 9 and all(f'"{x}"' in fonte for x in dois), dois)
    pg.click("#sobreVSM summary"); ok("21: faixa de autoria, figura e limites do modelo", "Stafford Beer" in pg.inner_text("#faixaAutoria") and pg.locator("#figVsm svg").count() == 1 and pg.locator("#limites li").count() == 3)

    # ---- 1, 20 e 22: etapas livres ----
    for i in range(1, 8):
        ir(f"e{i}"); t = pg.evaluate(f"document.querySelector('#mais_e{i}').textContent")
        ok(f"22: etapa {i} com 'O que é esta etapa?' e explicação fechada", "O que é esta etapa?" in pg.inner_text(".explica") and all(x in t for x in ["Para que serve", "Como fazer", "Cuidado: O erro mais comum"]) and not pg.evaluate(f"document.querySelector('#mais_e{i}').open"))
        ok(f"20: etapa {i} com pergunta-guia, selo, prática e 'Saiba mais'", pg.locator("#conteudo .guia").count() >= 1 and pg.locator("#conteudo .selo").count() >= 1 and pg.locator("#conteudo details.pratica").count() >= 1 and "vazio" in bola(pg, f"e{i}"), bola(pg, f"e{i}"))
    ir("relatorio"); ok("15: relatório do estudo vazio lista pendências", "Pendências por etapa" in pg.inner_text("#relatorio") and "undefined" not in pg.inner_text("#relatorio"))
    ok("6: sem resposta, tudo fica 'a esclarecer'", set(res()["funcoes"].values()) == {"esclarecer"} and res()["sinais"] == [])

    # ---- 5: a regra em todas as combinações ----
    ruins = []
    for f, q in PERG.items():
        for combo in itertools.product(R, repeat=len(q)):
            for falta in ["", "sim"]:
                s = pg.evaluate("([f, r, x]) => { estado.funcoes[f].r = r; estado.funcoes[f].falta = x; return sitFuncao(f); }", [f, dict(zip(q, combo)), falta])
                if s != julga(combo, falta): ruins.append((f, combo, falta, s))
    ok("5: situação certa em todas as combinações das funções", not ruins, ruins[:3])
    ruins = [c for c in itertools.product(R, repeat=3) if pg.evaluate("r => sitArea({r:{sozinha:r[0], recursos:r[1], espera:r[2]}})", list(c)) != julga(c)]
    ok("5: e de cada parte principal", not ruins, ruins[:3])
    # ---- 7: sinais, com estudos sorteados ----
    rd = random.Random(9); ruins = []; vistos = set(); ir("e7")
    for _ in range(300):
        d = sorteia(rd); por(d); r, c = res(), conta(d); vistos |= set(c["sinais"])
        if any(r[k] != c[k] for k in ("partes", "funcoes", "sinais")): ruins.append((d, c, r))
    ok("7: 300 estudos sorteados, iguais à conta de fora", not ruins, ruins[:1]); ok("7: os 15 sinais apareceram no sorteio", len(vistos) == 15, vistos)

    # ---- 2, 3, 4 e 13: cadastrar, editar, ordenar e apagar ----
    pg.click("#btnNovo"); pg.click("#modalOk"); ir("e2"); add("area", "Oficina", "Loja", "RH")
    tipo(1, "principal"); tipo(2, "principal"); tipo(3, "apoio"); pg.fill("#p_entrega_1", "consertos"); op("p1_sozinha-nao"); op("serve_1-nao")
    ok("7: parte de mãos atadas e apoio que virou fim", res()["sinais"] == ["A2", "A14"])
    ir("e3"); add("atrito", "Disputam o carro"); op("atr1-p1"); ok("Atrito com uma parte só pede outra", "pelo menos mais uma parte" in pg.inner_text("#atrito_1")); op("atr1-p2"); op("atr1_resolve-nao")
    ir("e2"); pg.fill("#area_nome_1", "Oficina nova"); e = est(); ok("3: mudar o nome não apaga nada", e["areas"][0]["r"]["sozinha"] == "nao" and len(e["atritos"][0]["partes"]) == 2)
    pg.click('[data-desce="área 1"]'); ok("2: mudar a ordem mantém as respostas", [a["nome"] for a in est()["areas"]] == ["Loja", "Oficina nova", "RH"] and est()["areas"][1]["r"]["sozinha"] == "nao")
    tipo(2, "apoio"); m = pg.inner_text("#modalMsg"); ok("4: trocar para apoio diz o que se perde", "o cartão da parte" in m and "1 atrito" in m, m)
    pg.click("#modalCancelar"); ok("4: cancelar não muda nada", est()["areas"][1]["tipo"] == "principal" and est()["areas"][1]["entrega"] == "consertos")
    tipo(2, "apoio"); pg.click("#modalOk"); pg.wait_for_timeout(80); e = est(); ok("4: confirmar muda e limpa", e["areas"][1]["tipo"] == "apoio" and e["areas"][1]["entrega"] == "" and len(e["atritos"][0]["partes"]) == 1)
    pg.click('[data-apagar="área 1"]'); ok("13: apagar algo usado em outra etapa avisa", "etapa 3" in pg.inner_text("#modalMsg")); pg.click("#modalOk"); pg.wait_for_timeout(80); ok("13: e apaga", len(est()["areas"]) == 2 and est()["atritos"][0]["partes"] == [])
    add("area", *[f"Parte {i}" for i in range(1, 19)]); ok("2: limite de 20 áreas", len(est()["areas"]) == 20 and pg.locator("#area_limite").count() == 1)
    for i in range(3, 13): tipo(i, "principal")
    ok("Aviso com mais de 7 partes principais", pg.locator("#avisoMuitas").count() == 1); tipo(13, "principal"); ok("2: limite de 10 partes principais", "limite é de 10" in pg.inner_text("#modalMsg")); pg.click("#modalOk")
    ir("e6"); pg.click("#falta_s5"); ok("7.6: 'Ninguém faz' esconde as perguntas", pg.locator('[data-op^="s5_"]').count() == 0 and res()["funcoes"]["s5"] == "falta")
    pg.click("#falta_s5"); add("quem_s5", "Conselho"); op("s5_mesma-sim"); pg.click("#falta_s5"); pg.click("#falta_s5"); ok("7.6: desmarcar devolve o que estava escrito", est()["funcoes"]["s5"]["quem"][0]["nome"] == "Conselho" and est()["funcoes"]["s5"]["r"]["mesma"] == "sim")

    # ---- exemplo, contra a tabela da spec ----
    pg.click("#btnExemplo"); pg.click("#modalOk"); pg.wait_for_timeout(200); r = res()
    linhas = dict((x[0].strip(), x[1].strip()) for x in re.findall(r"^\| ([^|]+)\|(?:[^|]*\|){3}([^|]+)\|$", spec.split("### 7.9")[1].split("## 8.")[0], re.M))
    SP = {"funciona": "funciona", "fraca": "fraca", "falta": "falta"}
    ok("7: partes do exemplo como na spec", r["partes"] == [SP[linhas[k]] for k in ["Loja Centro", "Loja Bairro Novo", "Loja Rodoviária", "Encomendas e festas"]], linhas)
    lf = [(x[0], x[1].strip()) for x in re.findall(r"^\| (2|3|3\*|4|5|Alarme)(?: ·[^|]*| )\|[^|]*\|[^|]*\|([^|]+)\|$", spec.split("### 7.9")[1], re.M)]
    ok("7: funções do exemplo como na spec", [v for _, v in lf] == [r["funcoes"][k] for k in ["s2", "s3", "s3a", "s4", "s5", "al"]], lf)
    ls = re.search(r"Sinais que aparecem:\*\* (.+)", spec)[1]; ok("7: sinais do exemplo como na spec", r["sinais"] == re.findall(r"A\d+", ls) and r["provas"]["A2"] == 2 and r["provas"]["A3"] == 2, r["sinais"])
    ok("Exemplo: por onde começar como na spec", r["escolhidos"] == ["A5", "A3", "A9"]); ok("Exemplo: as 7 etapas completas", all("completo" in bola(pg, f"e{i}") for i in range(1, 8)))
    ir("e7"); ok("8: todo sinal mostra a causa e leva à etapa", pg.locator(".sinal").count() == 9 and all(pg.locator(f"#sinal_{c} [data-ir]").count() >= 1 for c in r["sinais"]))
    pg.click("#sinal_A5 [data-ir]"); ok("8: o link abre a etapa", "Etapa 4" in pg.inner_text("#conteudo h2"))
    ok("19: situações por palavra no desenho", (ir("e7"), pg.inner_text("#modelo"))[1].count("FRACA") == 7 and pg.inner_text("#modelo").count("FALTA") == 2)

    # ---- 9: a decisão do usuário é respeitada ----
    op("sinal_A7-nao"); pg.fill("#motivo_A7", "Era só na reforma"); ir("e4"); pg.click("#falta_s3a"); op("s3a_direto-nao"); ir("e7")
    ok("9: causa mudou, a ferramenta avisa e guarda a decisão", pg.locator("#mudou_A7").count() == 1 and est()["sinais"]["A7"]["dec"] == "nao" and pg.input_value("#motivo_A7") == "Era só na reforma"); pg.click('[data-conferi="A7"]'); ok("9: 'Ainda vale' tira o aviso", res()["mudou"] == [])
    ir("e4"); op("s3_dia-sim"); ir("e7"); ok("7 e 9: o sinal some, mas a mudança escrita fica guardada", "A5" not in res()["sinais"] and "A5" in res()["apagados"] and est()["plano"]["A5"]["mudanca"] and res()["escolhidos"] == ["A3", "A9"])
    ir("e4"); op("s3_dia-nao"); ok("9: e volta no mesmo lugar", res()["escolhidos"] == ["A5", "A3", "A9"]); ir("e4"); op("s3_dia-sim"); ir("e7"); pg.click('[data-descartar="A5"]'); pg.click("#modalOk"); pg.wait_for_timeout(80); ok("9: descartar pede confirmação e apaga", "A5" not in est()["plano"] and res()["apagados"] == [])
    pg.click('[data-desce="A3"]'); ok("Prioridades: mudar a ordem", res()["escolhidos"] == ["A9", "A3"])
    for c in ["A2", "A11", "A13"]: pg.click(f'[data-prior="{c}"]')
    pg.click('[data-prior="A15"]'); ok("Prioridades: no máximo 5", "no máximo 5" in pg.inner_text("#modalMsg")); pg.click("#modalOk"); op("confere_A9-controle"); ok("Conferência final avisa quando é só mais controle", "deixando mais decisões" in pg.inner_text("#conteudo"))

    # ---- 11: estudo de uma parte ----
    antes = est(); ir("e2"); pg.click('[data-dentro="1"]'); pg.click("#modalCancelar"); ok("11: cancelar mantém o estudo", est() == antes); pg.click('[data-dentro="1"]')
    with pg.expect_download() as dl: pg.click("#modalOk")
    g = json.loads(pathlib.Path(dl.value.path()).read_text(encoding="utf-8")); pg.wait_for_timeout(100); e = est()
    ok("11: salva o atual e abre o novo com nome e nível de cima", g["areas"] == antes["areas"] and e["areas"] == [] and e["foco"]["nome"] == "Loja Centro" and e["foco"]["acima"] == "Padarias Pão da Praça")

    # ---- 12, 15 e 21: relatório ----
    pg.click("#btnExemplo"); pg.click("#modalOk"); pg.wait_for_timeout(200); t = ""
    for i in range(1, 8): ir(f"e{i}"); t += pg.inner_text("#conteudo")
    ir("relatorio"); rel = pg.inner_text("#relatorio")
    ok("12: sem nota, porcentagem ou pontuação", not re.search(r"\d ?%|pontuação|nota final|média (de|do|=)|pontos\b", t + rel)); ok("15: exemplo sem pendências", "Não há pendências" in rel and "undefined" not in rel and "NaN" not in rel)
    ok("21: 'Proposto por' em cada capítulo do método", pg.locator("#relatorio .proposto").count() == 8); ok("Relatório traz as regras e os limites", all(x in rel for x in ["Regra da situação", "Regra de cada sinal", "10. Limites do método"]))
    with pg.expect_download() as dl: pg.click("#btnWord")
    z = zipfile.ZipFile(dl.value.path()); doc = z.read("word/document.xml").decode(); nt = pg.locator("#relatorio table").count()
    ok("15: Word com títulos, tabelas e 2 figuras", 'w:val="Heading1"' in doc and 'w:val="Heading2"' in doc and doc.count("<w:tbl>") == nt == 17 and len([n for n in z.namelist() if n.startswith("word/media/")]) == 2, (doc.count("<w:tbl>"), nt))
    ok("15: legendas numeradas em ordem", re.findall(r"^Tabela (\d+):", rel, re.M) == [str(i) for i in range(1, nt + 1)])

    # ---- 16 e 18: guarda e arquivo ----
    pg.fill("#f_autor", "Fulano de Tal"); pg.wait_for_timeout(500); antes = est(); ok("16 e 18: o autor não vai para a guarda automática", "Fulano" not in pg.evaluate("localStorage.getItem('guia-vsm-estudo')"))
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    tmp = pathlib.Path(tempfile.mkdtemp()) / "x.vsm.json"; dl.value.save_as(tmp); ok("16: arquivo .vsm.json", dl.value.suggested_filename.endswith(".vsm.json"))
    pg.reload(); ok("16: o estudo volta ao recarregar", est() == antes); pg.click("#btnNovo"); pg.click("#modalOk"); ok("16: resetar", est()["areas"] == [] and "vazio" in bola(pg, "e2"))
    pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(400); ok("16: abrir o arquivo devolve tudo", est() == antes); ir("relatorio"); ok("16: o autor volta do arquivo", pg.input_value("#f_autor") == "Fulano de Tal")
    ruim = tmp.with_name("ruim.json"); ruim.write_text('{"formato":"guia-sast"}'); pg.set_input_files("#arquivo", str(ruim)); pg.click("#modalOk"); pg.wait_for_timeout(300); ok("16: arquivo de outro guia é recusado", "não foi criado pelo Guia VSM" in pg.inner_text("#modalMsg")); pg.click("#modalOk"); ok("16: e o estudo atual fica", est() == antes)
    x = json.loads(tmp.read_text(encoding="utf-8")); x["areas"][0]["nome"] = '<img src=x onerror="window.furou=1">'; x["ambiente"][0]["nome"] = "<b>oi</b>"; x["foco"]["acima"] = "<i>x</i>"; x["areas"][1]["r"] = "nada"; x["disputa"] = "xyz"; x["funcoes"]["s4"] = 7; por(x)
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: ir(p)
    pg.wait_for_timeout(200); e = est(); ok("18: texto com código é mostrado como texto", pg.evaluate("window.furou") is None); ok("16: valores inválidos são ignorados", e["areas"][1]["r"]["sozinha"] == "" and e["disputa"] == "" and e["funcoes"]["s4"]["quem"] == [])

    # ---- 10 e 14: tamanho máximo e desenho legível ----
    SOBRE = """() => { const s = document.querySelector('#modelo svg'), t = [...s.querySelectorAll('text')].map(e => e.getBBox()), n = []; const W = s.viewBox.baseVal.width, H = s.viewBox.baseVal.height;
      t.forEach((a, i) => { if (a.x < 0 || a.y < 0 || a.x + a.width > W || a.y + a.height > H) n.push(['fora', i]); t.forEach((b, j) => { if (j > i && a.x + 1 < b.x + b.width && b.x + 1 < a.x + a.width && a.y + 3 < b.y + b.height && b.y + 3 < a.y + a.height) n.push([i, j, s.querySelectorAll('text')[i].textContent, s.querySelectorAll('text')[j].textContent]); }); });
      s.querySelectorAll('[data-parte]').forEach(g => { const c = g.querySelector('rect').getBBox(); g.querySelectorAll('text').forEach(e => { const b = e.getBBox(); if (b.x < c.x || b.x + b.width > c.x + c.width || b.y < c.y || b.y + b.height > c.y + c.height) n.push(['vaza', e.textContent]); }); }); return n; }"""
    falhas10 = []
    for n in range(1, 11):
        d = {"formato": "guia-vsm", "ambiente": [{"id": f"v{i}", "nome": "Fornecedores de equipamentos hospitalares"} for i in range(8)], "areas": [{"id": f"a{i}", "nome": ["Coordenação de atendimento domiciliar da região metropolitana norte", "Loja", "MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM"][i % 3], "tipo": "principal"} for i in range(n)]}
        por(d); ir("e7"); s = pg.evaluate(SOBRE)
        if s or pg.locator("#modelo [data-parte]").count() != n: falhas10.append((n, s[:3]))
    ok("10: desenho com 1 a 10 partes, sem sobreposição", not falhas10, falhas10)
    rd = random.Random(1); L = "texto comprido de verdade para testar o limite "; d = {"formato": "guia-vsm", "foco": {k: L * 4 for k in ["nome", "desc", "diz", "faz", "acima"]}, "areas": [{"id": f"a{i}", "nome": f"Área {i} {L}", "tipo": "principal" if i < 10 else "apoio", "serve": "nao", "entrega": L, "para": L, "conduz": "Chefe", "decide": L, "leva": L, "entra": L, "r": {k: "nao" for k in ["sozinha", "recursos", "espera"]}} for i in range(20)],
        "atritos": [{"id": f"t{i}", "nome": f"{i} {L}", "partes": [f"a{j}" for j in range(10)], "resolve": "nao", "qual": L} for i in range(12)], "ambiente": [{"id": f"v{i}", "nome": L} for i in range(8)], "mudancas": [{"id": f"m{i}", "nome": L} for i in range(10)], "valores": [{"id": f"z{i}", "nome": L} for i in range(5)],
        "funcoes": {f: {"quem": [{"id": f"w{f}{i}", "nome": f"Chefe {i}"} for i in range(8)], "r": {k: "nao" for k in q}} for f, q in PERG.items()}, "disputa": "hoje"}
    por(d); t0 = time.time()
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: ir(p)
    ok("14: tamanho máximo responde rápido (8 telas em menos de 4 s)", time.time() - t0 < 4, time.time() - t0); ok("14: nada foi cortado", len(est()["areas"]) == 20 and len(est()["atritos"]) == 12)
    larg = pg.evaluate("[document.documentElement.scrollWidth, innerWidth]"); ok("14: sem rolagem para o lado", larg[0] <= larg[1], larg)
    pg.click("#btnApagar"); pg.click("#modalOk"); pg.wait_for_timeout(80); ok("18: apagar os dados deste navegador", pg.evaluate("localStorage.getItem('guia-vsm-estudo')") is None and est()["areas"] == [])

    cel = nav.new_page(viewport={"width": 390, "height": 800}); cel.on("pageerror", lambda e: erros.append(str(e))); cel.goto(ARQ.as_uri()); cel.click("#btnExemplo"); cel.wait_for_timeout(200); larg = []
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio", "inicio"]: cel.click(f'nav button[data-pagina="{p}"]'); cel.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)"); larg.append(cel.evaluate("document.documentElement.scrollWidth"))
    ok("Celular: nenhuma página passa da largura da tela", max(larg) <= 390, larg)
    ok("18: nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
