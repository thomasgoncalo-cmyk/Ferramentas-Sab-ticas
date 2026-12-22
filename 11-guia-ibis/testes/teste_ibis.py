"""Testes automáticos do Guia IBIS (Playwright): critérios de aceite da spec."""
import json, tempfile, sys, pathlib, random, re, time, zipfile
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

fonte = ARQ.read_text(encoding="utf-8"); spec = (ARQ.parent / "spec.md").read_text(encoding="utf-8")
ok("26: arquivo sem travessões (os dois caracteres)", "\u2014" not in fonte and "\u2013" not in fonte)
ok("20: arquivo único, sem scripts ou estilos externos", not re.search(r'<script[^>]+src=|<link[^>]+stylesheet', fonte))
ok("20: sem recursos de linguagem posteriores a 2017 (?. e ??)", not re.search(r'[\w)\]]\?\.[a-zA-Z(\[]| \?\? ', fonte))
comum = ARQ.parent.parent / "_comum" / "gerador-word.js"
if comum.exists(): ok("Gerador de Word igual ao de _comum", comum.read_text(encoding="utf-8").strip() in fonte)

def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")
def sinais_fora(d):
    """As regras da spec, escritas de outro jeito e fora da página."""
    P = {p["id"]: p for p in d["pecas"]}; cod = lambda p: p["t"] + str(p["n"])
    def sobe(p):
        while p: yield p; p = P.get(p["pai"])
    vivo = lambda p: not any(x["t"] == "P" and x["sit"] == "fora" for x in sobe(p))
    fil = lambda p, t: [x for x in d["pecas"] if x["pai"] == p["id"] and x["t"] == t]
    acao = lambda q: q["tipo"] in ("fazer", "como"); r = set()
    vivos = [p for p in d["pecas"] if vivo(p)]
    for p in vivos:
        if p["t"] == "P":
            n = len(fil(p, "R"))
            if n == 0 and p["sit"] == "aberta": r.add("C1 " + cod(p))
            if n == 1 and acao(p): r.add("C2 " + cod(p))
        if p["t"] == "R":
            lados = [a["lado"] for a in fil(p, "A")]
            if acao(P[p["pai"]]):
                if not lados: r.add("C3 " + cod(p))
                elif len(set(lados)) == 1: r.add("C4 " + cod(p))
            if p["sit"] == "esc" and any(q["t"] == "P" and q["sit"] == "aberta" and q is not p and p in list(sobe(q)) for q in vivos): r.add("C5 " + cod(p))
    tipos = {p["tipo"] for p in vivos if p["t"] == "P"}
    if d["pecas"] and "criterio" not in tipos: r.add("C6")
    if d["pecas"] and "quem" not in tipos: r.add("C7")
    if d["notas"]: r.add("C8")
    return r
def sorteia(rd, n, texto="peça"):
    ps = []; num = {"P": 0, "R": 0, "A": 0}
    for i in range(n):
        if i == 0: t, pai = "P", ""
        else:
            alvo = rd.choice(ps[-12:]); t = rd.choice({"P": "RRRP", "R": "AAAP", "A": "P"}[alvo["t"]]); pai = alvo["id"]
        num[t] += 1; p = {"id": f"k{i}", "t": t, "pai": pai, "n": num[t], "txt": f"{texto} {i}"}
        if t == "P": p.update(tipo=rd.choice(["fazer", "como", "criterio", "conceito", "fato", "contexto", "quem", ""]), sit=rd.choice(["aberta"] * 3 + ["resp", "adiada", "fora"]))
        if t == "R": p["sit"] = rd.choice(["", "esc", "desc"])
        if t == "A": p["lado"] = rd.choice(["pro", "con"])
        ps.append(p)
    return {"formato": "guia-ibis", "versao": 1, "pecas": ps, "notas": [{"id": "n1", "nome": "nota"}] if rd.random() < .3 else []}
# caixas sobrepostas ou texto fora da caixa, em qualquer mapa da página
SOBRE = """sel => { const ruim = []; document.querySelectorAll(sel).forEach(s => { const g = [...s.querySelectorAll('g[data-peca]')], W = s.viewBox.baseVal.width, H = s.viewBox.baseVal.height, c = g.map(e => e.querySelector('[data-caixa]').getBBox());
  c.forEach((a, i) => { if (a.x < 0 || a.y < 0 || a.x + a.width > W || a.y + a.height > H) ruim.push('fora do desenho'); c.forEach((b, j) => { if (j > i && a.x < b.x + b.width && b.x < a.x + a.width && a.y < b.y + b.height && b.y < a.y + a.height) ruim.push('sobrepostas'); });
    g[i].querySelectorAll('text').forEach(t => { const b = t.getBBox(); if (b.x < a.x || b.x + b.width > a.x + a.width || b.y < a.y || b.y + b.height > a.y + a.height + 1) ruim.push('vaza: ' + t.textContent); }); }); }); return ruim; }"""

with sync_playwright() as pw:
    nav = pw.chromium.launch(); ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}); pg = ctx.new_page(); pg.set_default_timeout(8000)
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(ARQ.as_uri())
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    op = lambda x: pg.click(f'[data-op="{x}"]')
    est = lambda: pg.evaluate("JSON.parse(JSON.stringify(IBIS_TESTE.estado()))")
    sin = lambda: pg.evaluate("IBIS_TESTE.sinais()")
    def sim(): pg.click("#modalOk"); pg.wait_for_timeout(60)
    def por(d): pg.evaluate("d => IBIS_TESTE.por(d)", d)
    def add(pre, *l):
        for x in l: pg.fill(f"#{pre}_novo", x); pg.click(f"#btnAdd_{pre}")
    def pc(c): return next((p for p in est()["pecas"] if p["t"] + str(p["n"]) == c), None)
    def pai(c): p = pc(c); q = [x for x in est()["pecas"] if x["id"] == p["pai"]]; return q[0]["t"] + str(q[0]["n"]) if q else ""
    def exemplo():
        pg.click("#btnExemplo")
        if pg.locator("#modal").is_visible(): sim()
        pg.wait_for_timeout(120)

    # ---- 25 e 24: tela inicial ----
    ok("25: Início com os blocos extras fechados", pg.evaluate("[...document.querySelectorAll('#conteudo details')].every(d => !d.open)") and pg.locator("#conteudo details.recolhe").count() == 4)
    ok("25: boas-vindas, título e Começar", pg.inner_text("#cartaoComecar h2") == "Bem-vindo ao Guia IBIS" and pg.locator("#f_titulo").count() == 1 and "Começar" in pg.inner_text("#btnEmBranco"))
    ok("25: cabeçalho sem frase de efeito e com 'Todos os guias'", pg.locator("header p").count() == 0 and pg.get_attribute("#btnTodosGuias", "href") == "../index.html")
    ok("1: estudo novo em branco", est()["pecas"] == [] and est()["assunto"] == "")
    pg.click("#cartaoAutores summary"); aut = pg.inner_text("#cartaoAutores")
    ok("24: texto de origem e demais obras", "KUNZ" in pg.inner_text("#livroBase") and all(x in aut for x in ["Dialogue mapping", "NOBLE", "WEBBER", "BEGEMAN", "ISENMANN", "BUCKINGHAM", "CULMSEE", "NASCIMENTO", "FUMAGALLI"]))
    ok("24: diz o que não foi lido", "não foi consultado" in pg.inner_text("#baseLida") and "só foi possível ver" in pg.inner_text("#baseLida"))
    dois = re.findall(r"DOI:? (10\.[^\s,)]+?)\.?(?=[\s,)]|$)", spec.split("## 6.")[1].split("## 7.")[0], re.M)
    ok("24: todos os DOI da spec estão na página", len(set(dois)) >= 5 and all(f'"{x}"' in fonte for x in dois), dois)
    pg.click("#sobreIBIS summary"); ok("24: faixa de autoria, figura e limites", "Horst Rittel" in pg.inner_text("#faixaAutoria") and pg.locator("#figPecas svg").count() == 1 and pg.locator("#limites li").count() == 4)
    ok("Figura do Início sem sobreposição", not pg.evaluate(SOBRE, "#figPecas svg"), pg.evaluate(SOBRE, "#figPecas svg"))

    # ---- 1, 23 e 25: etapas livres, vazias ----
    for i in range(1, 8):
        ir(f"e{i}"); t = pg.evaluate(f"document.querySelector('#mais_e{i}').textContent")
        ok(f"25: etapa {i} com 'O que é esta etapa?' e explicação fechada", "O que é esta etapa?" in pg.inner_text(".explica") and all(x in t for x in ["Para que serve", "Como fazer", "Cuidado: O erro mais comum"]) and not pg.evaluate(f"document.querySelector('#mais_e{i}').open"))
        ok(f"1: etapa {i} abre vazia, com 'Modo reunião'", "vazio" in bola(pg, f"e{i}") and pg.locator("#btnReuniao").count() == 1, bola(pg, f"e{i}"))
    ir("relatorio"); ok("18: relatório do estudo vazio lista pendências", "Pendências por etapa" in pg.inner_text("#relatorio") and "undefined" not in pg.inner_text("#relatorio"))

    # ---- 5 e 4: abrir a pergunta fechada e achar a pergunta maior ----
    ir("e1"); add("raiz", "Devemos proibir o celular ou liberar?")
    ok("6: aviso de pergunta fechada e de duas em uma", pg.locator('[data-aviso="fechada"]').count() == 1 and pg.locator('[data-aviso="dupla"]').count() == 1)
    pg.click('[data-abrir="P1"]'); ok("5: traz as soluções para conferir", pg.input_value("#ab_sol") == "Proibir o celular\nLiberar", pg.input_value("#ab_sol"))
    pg.fill("#ab_perg", "O que devemos fazer sobre o celular em sala?"); sim()
    ok("5: a pergunta abre e as soluções viram respostas", pc("P1")["txt"] == "O que devemos fazer sobre o celular em sala?" and pc("R1")["txt"] == "Proibir o celular" and pc("R2")["txt"] == "Liberar" and pai("R2") == "P1" and pc("P1")["tipo"] == "fazer")
    ok("6: aviso some com a pergunta aberta", pg.locator("[data-aviso]").count() == 0)
    add("maior", "O que atrapalha a atenção em sala?"); ok("4: a pergunta maior vira raiz e nada se perde", pai("P1") == "P2" and pai("P2") == "" and len(est()["pecas"]) == 4 and sum(p["pai"] == "" for p in est()["pecas"]) == 1)
    pg.click('[data-apagar="P2"]'); ok("4: tirar a maior devolve a antiga", "volta a ser a de partida" in pg.inner_text("#modalMsg")); sim(); ok("4: e o mapa continua inteiro", pai("P1") == "" and len(est()["pecas"]) == 3)

    # ---- 6: avisos de escrita ----
    casos = {"O orçamento": ["ponto"], "É possível fazer isso?": ["fechada"], "Vale a pena mudar?": ["fechada"], "O que fazer e quem paga?": ["dupla"], "Quais as vantagens de mudar?": ["vantagens"], "O que devemos fazer sobre isso?": [], "Como cuidar da horta?": [], "Existe outro jeito?": ["fechada"], "Quem é afetado?": [], "Há quanto tempo?": ["fechada"], "O que " + "muito " * 20 + "?": ["longa"]}
    r = {k: pg.evaluate("t => avisosPergunta(t).map(x => x[0])", k) for k in casos}; ok("6: avisos de pergunta nos casos previstos", r == casos, [(k, r[k]) for k in casos if r[k] != casos[k]])
    cr = {"Pôr um 0800, porque é mais simpático": ["porque"], "Mudar, pois está ruim": ["porque"], "Trocar já que quebrou": ["porque"], "E se a gente mudar?": ["pergunta"], "Depois do almoço": [], "Fazer X": []}
    r = {k: pg.evaluate("t => avisosResposta(t).map(x => x[0])", k) for k in cr}; ok("6: avisos de resposta nos casos previstos", r == cr, r)
    ir("e2"); pg.click('[data-tipo="quem"]'); ok("Cartão de tipo sugere o começo", pg.input_value("#perg_novo") == "Quem precisa ser ouvido?"); pg.click("#btnAdd_perg"); ok("Pergunta nova com o tipo do cartão", pc("P2") and pc("P2")["tipo"] == "quem", est()["pecas"][-1])
    add("perg", "Vale a pena?"); pg.click('[data-visto="P3"]'); ok("6: aviso pode ser ignorado", pg.locator('[data-avisos="P3"] .avisos').count() == 0); ir("e3"); ir("e2"); ok("6: e continua ignorado", pg.locator('[data-avisos="P3"] .avisos').count() == 0)
    pg.fill("#perg_P3", "Vale a pena mesmo?"); ok("6: mudou o texto, avisa de novo", pg.locator('[data-avisos="P3"] .avisos').count() == 1)

    # ---- 7, 2 e 8: respostas ----
    ir("e3"); pg.fill("#resp_novo", "- Caixa na entrada, porque funciona em outra escola\n2) Usar o celular na aula\n\n Fazer X"); pg.click("#btnAdd_resp")
    ok("2: colar várias linhas cria uma resposta por linha", [pc(f"R{i}")["txt"] for i in (3, 4, 5)] == ["Caixa na entrada, porque funciona em outra escola", "Usar o celular na aula", "Fazer X"])
    pg.click('[data-separar="R3"]'); ok("7: mostra as duas partes antes", pg.input_value("#sp_r") == "Caixa na entrada" and pg.input_value("#sp_a") == "Funciona em outra escola"); sim(); ok("7: separa resposta e argumento sem perder texto", pc("R3")["txt"] == "Caixa na entrada" and pc("A1")["txt"] == "Funciona em outra escola" and pai("A1") == "R3" and pc("A1")["lado"] == "pro")
    pg.click('[data-mover="R5"]'); pg.fill("#mv_nova", "Que regra vale no recreio?"); sim(); ok("2: mover resposta para uma pergunta nova", pai("R5") == "P4" and pai("P4") == "P1")
    pg.click('[data-sobe="R2"]'); ok("2: mudar a ordem", [p["n"] for p in est()["pecas"] if p["t"] == "R" and p["pai"] == pc("P1")["id"]] == [2, 1, 3, 4])
    ir("e4"); pg.select_option("#r4_qual", label="R1. Proibir o celular"); pg.fill("#arg_novo_con", "Não dá para fiscalizar"); pg.click("#btnAdd_con"); ok("8: argumento entra do lado certo", pc("A2")["lado"] == "con" and pai("A2") == "R1"); ok("Lado que falta: pergunta por ele", "Quem é a favor" in pg.inner_text("#ladoFalta"))
    pg.click('[data-duvida="A2"]'); pg.fill("#dv_txt", "Quantos inspetores temos?"); sim(); ok("Dúvida sobre argumento vira pergunta de fato", pai("P5") == "A2" and pc("P5")["tipo"] == "fato")
    pg.click('[data-lado="A2"]'); ok("Trocar de lado", pc("A2")["lado"] == "pro"); pg.select_option("#orig_A2", "dado"); pg.fill("#fonte_A2", "Secretaria"); ok("Origem e fonte do argumento", pc("A2")["origem"] == "dado" and pc("A2")["fonte"] == "Secretaria")
    pg.fill("#arg_A2", "Dá para fiscalizar"); a = pc("A2"); ok("2: mudar um texto não apaga ligações nem situações", a["origem"] == "dado" and pai("P5") == "A2")

    # ---- 3: regras de encaixe, todas as combinações ----
    m = pg.evaluate("""() => { const e = {}; ['P','R','A'].forEach(t => ['P1','R1','A2'].forEach(a => e[t + a[0]] = porQueNao(t, estado.pecas.find(p => p.t + p.n === a)))); return e; }""")
    ok("3: só as ligações da spec valem, e as outras explicam o motivo", {k for k, v in m.items() if not v} == {"PP", "PR", "PA", "RP", "AR"} and all(len(v) > 30 for v in m.values() if v), m)
    n = len(est()["pecas"]); pg.evaluate("() => { criar('A', estado.pecas.find(p => p.t === 'P').id, 'x'); }"); ok("3: ligação errada é recusada com aviso", len(est()["pecas"]) == n and "só se liga a uma resposta" in pg.inner_text("#modalMsg")); sim()
    ok("3: não dá para mover uma peça para o próprio ramo", pg.evaluate("() => { const p = estado.pecas.find(x => x.t + x.n === 'P4'), f = estado.pecas.find(x => x.t + x.n === 'R5'); return !podeMover(p, f) && !podeMover(p, p) && !podeMover(raiz(), p); }"))

    # ---- 17: apagar ----
    ir("e3"); pg.click('[data-apagar="R1"]'); t = pg.inner_text("#modalMsg"); ok("17: apagar lista o que sai junto", "A2" in t and "P5" in t, t); pg.click("#modalCancelar"); ok("17: cancelar mantém", pc("R1") is not None)
    pg.click('[data-apagar="R1"]'); sim(); ok("17: confirmar apaga o ramo inteiro", not any(pc(c) for c in ["R1", "A2", "P5"]))

    # ---- 12: sinais, com mapas sorteados ----
    rd = random.Random(11); ruins = []; vistos = set(); ir("e7")
    for _ in range(250):
        d = sorteia(rd, rd.randint(1, 22)); por(d); r = sin(); c = sinais_fora(est()); vistos |= {x.split()[0] for x in c}
        if set(r) != c or len(r) != len(set(r)): ruins.append((set(r) ^ c))
    ok("12: 250 mapas sorteados, iguais à conta de fora", not ruins, ruins[:3]); ok("12: os 8 sinais apareceram no sorteio", len(vistos) == 8, vistos)

    # ---- exemplo, contra a tabela da spec ----
    exemplo(); e = est(); tab = re.findall(r"^\| ([PRA]\d+) \| (.+?) \| (raiz|[PRA]\d+) \| (.+) \|$", spec, re.M); ids = {p["id"]: p["t"] + str(p["n"]) for p in e["pecas"]}
    TP = {"o que fazer": "fazer", "contexto": "contexto", "significado": "conceito", "critério": "criterio", "quem": "quem", "fato": "fato", "como fazer": "como"}
    fora = [x[0] for x, p in zip(tab, e["pecas"]) if (x[0], x[3].replace('"', ''), x[2]) != (ids[p["id"]], re.sub("[“”]", "", p["txt"]), ids.get(p["pai"], "raiz")) or (x[0][0] == "P" and TP[x[1].split(": ")[1]] != p["tipo"]) or (x[0][0] == "A" and {"A favor": "pro", "Contra": "con"}[x[1]] != p["lado"])]
    ok("Exemplo: as 35 peças como na spec", len(tab) == len(e["pecas"]) == 35 and not fora, fora)
    ls = re.search(r"Sinais que aparecem:\*\* (.+?) C6 e C7", spec)[1]; esp = [f"{c} {x}" for c, l in re.findall(r"(C\d) em ([^;]+)", ls) for x in re.findall(r"[PR]\d+", l)] + ["C8"]
    ok("12: sinais do exemplo como na spec", sin() == esp, (sin(), esp))
    st = lambda s: {ids[p["id"]] for p in e["pecas"] if p.get("sit") == s}; ok("Exemplo: situações como na spec", st("aberta") == {"P6", "P7", "P9"} and st("desc") == {"R9", "R13", "R3", "R11"} and {"R10", "R14", "R2", "R12"} <= st("esc"))
    ok("Exemplo: as 7 etapas completas", all("completo" in bola(pg, f"e{i}") for i in range(1, 8)), [bola(pg, f"e{i}") for i in range(1, 8)])

    # ---- 10, 11, 22: o mapa ----
    ir("e5"); ok("10: o mapa mostra as 35 peças, sem sobreposição", pg.locator("#mapa g[data-peca]").count() == 35 and not pg.evaluate(SOBRE, "#mapa svg"), pg.evaluate(SOBRE, "#mapa svg")[:4])
    ok("22: situação em palavras no mapa", pg.locator("#mapa text", has_text="escolhida").count() == 10 and pg.locator("#mapa text", has_text="descartada").count() == 4 and pg.locator("#mapa text", has_text="· contra").count() == 5, pg.locator("#mapa text", has_text="contra").count())
    pg.click('#mapa [data-dobra="xR10"]'); ok("10: fechar um ramo", pg.locator("#mapa g[data-peca]").count() == 35 - 8 and est()["fechados"] == {"xR10": True}); pg.wait_for_timeout(400); pg.reload(); ir("e5"); ok("10: a escolha fica guardada", pg.locator("#mapa g[data-peca]").count() == 27)
    pg.click("#abreRamos"); ordem = pg.evaluate("[...document.querySelectorAll('#mapa g[data-peca]')].length"); pg.click("#verTexto"); lt = pg.evaluate("[...document.querySelectorAll('[data-linha]')].map(e => e.dataset.linha)"); tx = pg.evaluate("mapaTexto()").split("\n")
    ok("11: mapa em texto com as mesmas peças, na mesma ordem", ordem == 35 and lt == pg.evaluate("emOrdem().map(cod)") and [re.search(r"[PRA]\d+", x)[0] for x in tx] == lt and tx[-1].startswith(" " * 16)); pg.click("#verDesenho")
    ok("10: ordem do desenho de cima para baixo igual à do texto", pg.evaluate("""() => { const y = {}; document.querySelectorAll('#mapa g[data-peca]').forEach(g => { const b = g.querySelector('[data-caixa]').getBBox(); y[g.dataset.peca] = b; }); return raiz() && estado.pecas.every(p => { const f = filhos(p.id); return f.every((x, i) => y[x.id].x > y[p.id].x && (!i || y[x.id].y > y[f[i-1].id].y)); }); }"""))
    pg.click('#mapa [data-peca="xR9"]'); ok("Clicar numa peça abre o painel", "Resposta" in pg.inner_text("#painel")); pg.fill("#sel_R9", "Proibir em todas as disciplinas"); ok("Editar no painel muda o mapa na hora", "disciplinas" in pg.text_content('#mapa [data-peca="xR9"]'))
    ramo = pg.inner_text("#ramo_R9 summary"); ir("e5"); ok("Ramo que mudou pede nova conferência", "mudou depois" in pg.inner_text("#ramo_R9 summary"), ramo); pg.click("#ramo_R9 summary"); ok("Leitura do ramo em frases", "A favor: “É simples de explicar”" in pg.inner_text("#ramo_R9") and "surgiu uma dúvida" in pg.inner_text("#ramo_R9")); op("val_R9-certo"); ok("Conferir de novo resolve", "está certo" in pg.inner_text("#ramo_R9 summary"))
    pg.click('#mapa [data-peca="xR15"]'); pg.fill("#sel_novo", "Sobra tempo"); pg.click('[data-novo="pro"]'); ok("8: acrescentar pelo mapa aparece na etapa 4", pc("A12") and (ir("e4"), pg.select_option("#r4_qual", "xR15"), pg.locator("#arg_A12").count())[2] == 1)

    # ---- 12: dispensar ----
    exemplo(); ir("e5"); pg.click('[data-dispensar="C5-R14"]'); pg.fill("#ds_motivo", "Será testado"); sim(); ok("12: sinal dispensado sai, com motivo", "C5 R14" not in sin() and "Será testado" in pg.evaluate("document.querySelector('#dispensados').textContent")); ir("e1"); ir("e5"); ok("12: e não volta", "C5 R14" not in sin())
    pg.evaluate("() => { criar('P', 'xR14', 'Quem ajuda na banca?'); fim(); }"); ok("12: volta quando a peça muda de situação", "C5 R14" in sin())
    pg.click('[data-ver="C1:xP7"]'); ok("Sinal leva à peça no mapa", "P7" in pg.inner_text("#painel"))

    # ---- 13, 14, 16: decisão e próximos passos ----
    exemplo(); ir("e6"); ok("Critérios lembrados na decisão", pg.locator("#criterios li").count() == 3); ok("Objeções vêm do mapa", "A4" in pg.inner_text("#objecoesMapa") and "A11" in pg.inner_text("#objecoesMapa"))
    op("dec_R9-esc"); ok("13: mais de uma resposta escolhida", [pc(c)["sit"] for c in ["R9", "R10", "R14"]] == ["esc"] * 3); ir("e5"); ok("13: aparece no mapa", "escolhida" in pg.text_content('#mapa [data-peca="xR9"]')); ir("e7"); ok("13: e na etapa 7", pg.locator("#es_R9").count() == 1); ir("relatorio"); ok("13: e no relatório", pg.locator("#relatorio td", has_text="R9. Proibir").filter(has_text="R14.").count() == 1)
    ir("e6"); op("dec_R9-desc"); pg.select_option("#p6_qual", "xP6"); op("sit_P6-resp"); ir("e7"); ok("16: pergunta respondida sai da lista", pg.locator("#ab_P6").count() == 0); ir("e6"); op("sit_P6-aberta"); ir("e7"); ok("16: e volta com o que estava escrito", pg.input_value("#ab_P6_quem") == "Representantes dos alunos" and pg.input_value("#como_P6") == "dado")
    ir("e6"); pg.select_option("#p6_qual", "xP9"); op("dec_R15-esc"); ok("Escolher responde a pergunta", pc("P9")["sit"] == "resp"); op("sit_P9-fora"); ok("Pergunta que deixou de importar não gera sinal", not any(s.endswith((" P9", " R15", " R14")) for s in sin()), sin())
    exemplo(); t = ""; rep = []
    REPETE = "[...document.querySelectorAll('[id]')].map(e => e.id).filter((x, i, v) => v.indexOf(x) !== i)"
    for i in range(1, 8): ir(f"e{i}"); rep += pg.evaluate(REPETE); t += pg.evaluate("document.querySelector('#conteudo').textContent")
    ir("relatorio"); rel = pg.inner_text("#relatorio"); ok("14: sem porcentagem, placar ou pontuação", not re.search(r"\d ?%|pontuação|nota final|\d+ a favor|\d+ contra|\d+ votos", t + rel), re.findall(r"\d ?%|\d+ a favor|\d+ contra", t + rel))
    ok("Nenhum identificador repetido nas etapas", not rep, rep[:5])
    ok("15: não há campo de quem falou", "quem disse" not in pg.evaluate("[...document.querySelectorAll('label')].map(e => e.textContent).join()").lower() and not any("autor" in p or "quemFalou" in p for p in est()["pecas"][0]))

    # ---- 18 e 24: relatório ----
    ok("18: exemplo sem pendências", "Não há pendências" in rel and "undefined" not in rel and "NaN" not in rel); ok("24: 'Proposto por' em cada capítulo do método", pg.locator("#relatorio .proposto").count() == 8)
    ok("18: figuras do relatório sem sobreposição", pg.locator("#relatorio svg").count() == 5 and not pg.evaluate(SOBRE, "#relatorio svg"), pg.evaluate(SOBRE, "#relatorio svg")[:4])
    ok("Relatório usa o nome certo: diálogo em reunião", "mapeamento de diálogo com o IBIS" in rel); ir("e1"); op("modo-sozinho"); ir("relatorio"); ok("e questões quando sozinho", "mapeamento de questões com o IBIS" in pg.inner_text("#relatorio"))
    with pg.expect_download() as dl: pg.click("#btnWord")
    z = zipfile.ZipFile(dl.value.path()); doc = z.read("word/document.xml").decode(); nt = pg.locator("#relatorio table").count()
    ok("18: Word com títulos, tabelas e figuras", 'w:val="Heading1"' in doc and 'w:val="Heading2"' in doc and doc.count("<w:tbl>") == nt == 13 and len([n for n in z.namelist() if n.startswith("word/media/")]) == 5, (doc.count("<w:tbl>"), nt))
    ok("18: mapa em texto recuado também no Word", "\u00a0" * 20 in doc); ok("18: legendas numeradas em ordem", re.findall(r"^Tabela (\d+):", rel, re.M) == [str(i) for i in range(1, nt + 1)])

    # ---- 9: modo reunião, só com o teclado ----
    pg.click("#btnNovo"); sim(); pg.focus("#btnReuniao"); pg.keyboard.press("Enter"); K = pg.keyboard
    def diz(x): K.type(x); K.press("Enter")
    diz("! Fazer na praça"); ok("9: resposta antes da pergunta vira nota, sem se perder", est()["pecas"] == [] and est()["notas"][0]["nome"] == "Fazer na praça")
    diz("? O que devemos fazer na festa?"); diz("! Baile"); diz("+ Todos gostam"); diz("- É caro"); diz("? Quanto custa?"); diz("! Torneio"); K.type("@R1 "); diz("+ Já temos o som")
    ok("9: tudo no lugar, sem usar o mouse", [(c, pai(c)) for c in ["P1", "R1", "A1", "A2", "P2", "R2", "A3"]] == [("P1", ""), ("R1", "P1"), ("A1", "R1"), ("A2", "R1"), ("P2", "A2"), ("R2", "P2"), ("A3", "R1")], [(p["t"], p["n"], p["txt"]) for p in est()["pecas"]])
    K.type("! "); K.press("ArrowUp"); K.press("ArrowUp"); diz("Gincana"); ok("9: setas escolhem a peça a que se liga", pai("R3") == "P1", pai("R3")); pg.click("#rn_desfaz"); ok("Desfazer a última anotação", pc("R3") is None)
    K.type("rascunho"); pg.click('[data-anota="con"]'); ok("Trocar o tipo não apaga o que se escreveu", pg.input_value("#rn_txt") == "rascunho"); pg.click('[data-rn-nota="1"]'); pg.select_option("#en_t", "R"); sim(); ok("Nota encaixada vira peça", pc("R3")["txt"] == "Fazer na praça" and est()["notas"] == [])
    K.press("Escape"); ok("9: Esc sai e o mapa continua", not pg.locator("#reuniao").is_visible() and len(est()["pecas"]) == 8); ir("e3"); ok("8: o que foi anotado aparece na etapa 3", pg.locator("#resp_R1").count() == 1)

    # ---- 19 e 21: guarda e arquivo ----
    exemplo(); ir("relatorio"); pg.fill("#f_autor", "Fulano de Tal"); pg.wait_for_timeout(500); antes = est(); ok("19 e 21: o autor não vai para a guarda automática", "Fulano" not in pg.evaluate("localStorage.getItem('guia-ibis-estudo')"))
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    tmp = pathlib.Path(tempfile.mkdtemp()) / "x.ibis.json"; dl.value.save_as(tmp); ok("19: arquivo .ibis.json", dl.value.suggested_filename.endswith(".ibis.json"))
    pg.reload(); ok("19: o estudo volta ao recarregar", est() == antes); pg.click("#btnNovo"); sim(); ok("19: resetar", est()["pecas"] == [] and "vazio" in bola(pg, "e2"))
    pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(400); ok("19: abrir o arquivo devolve tudo", est() == antes); ir("relatorio"); ok("19: o autor volta do arquivo", pg.input_value("#f_autor") == "Fulano de Tal")
    ruim = tmp.with_name("ruim.json"); ruim.write_text('{"formato":"guia-sast"}'); pg.set_input_files("#arquivo", str(ruim)); sim(); pg.wait_for_timeout(300); ok("19: arquivo de outro guia é recusado", "não foi criado pelo Guia IBIS" in pg.inner_text("#modalMsg")); sim(); ok("19: e o estudo atual fica", est() == antes)
    x = json.loads(tmp.read_text(encoding="utf-8")); X = '<img src=x onerror="window.furou=1">'
    for p in x["pecas"]: p["txt"] = X
    x["notas"][0]["nome"] = X; x["pecas"] += [{"id": "s1", "t": "A", "pai": "xP1", "n": 50, "txt": "x"}, {"id": "s2", "t": "R", "pai": "s3", "n": 51}, {"id": "s3", "t": "P", "pai": "s2", "n": 52}, {"id": "s4", "t": "P", "pai": "", "n": 53}, {"id": "s5", "t": "P", "pai": "xP1", "n": "abc", "sit": 7}, {"id": "xP1", "t": "P", "pai": "xP1"}]; por(x)
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: ir(p)
    pg.wait_for_timeout(200); e = est(); ok("21: texto com código é mostrado como texto", pg.evaluate("window.furou") is None); ok("19: peças soltas, em círculo ou mal encaixadas são ignoradas", len(e["pecas"]) == 36 and e["pecas"][-1]["id"] == "s5" and e["pecas"][-1]["n"] == 10 and e["pecas"][-1]["sit"] == "aberta", [p["id"] for p in e["pecas"]][-4:])

    # ---- 10: tamanho máximo ----
    rd = random.Random(3); d = sorteia(rd, 160, "Coordenação MMMMMMMMMM de atendimento domiciliar da região metropolitana norte e seus arredores mais distantes"); por(d); ok("10: limite de 150 peças", len(est()["pecas"]) == 150); pg.evaluate("() => { criar('P', raiz().id, 'mais uma?'); }"); ok("10: passar do limite avisa", "limite é de 150" in pg.inner_text("#modalMsg")); sim()
    t0 = time.time()
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: ir(p)
    ok("10: 150 peças sem travar (8 telas em menos de 5 s)", time.time() - t0 < 5, time.time() - t0); s = pg.evaluate(SOBRE, "#relatorio svg"); ok("18: figuras do relatório legíveis no tamanho máximo", not s, s[:4])
    alt = pg.evaluate("[...document.querySelectorAll('#relatorio svg')].map(s => s.viewBox.baseVal.height / s.viewBox.baseVal.width)"); ok("18: toda figura cabe numa folha", max(alt) <= 1.45, max(alt))
    tem = pg.evaluate("() => { const v = new Set([...document.querySelectorAll('#relatorio svg g[data-peca]')].map(g => g.dataset.peca)); return estado.pecas.filter(p => !v.has(p.id)).length; }"); ok("18: nenhuma peça fica fora das figuras", tem == 0, tem)
    ir("e5"); pg.click("#abreRamos"); s = pg.evaluate(SOBRE, "#mapa svg"); ok("10: mapa com 150 peças, sem sobreposição", pg.locator("#mapa g[data-peca]").count() == 150 and not s, s[:4])
    larg = pg.evaluate("[document.documentElement.scrollWidth, innerWidth]"); ok("10: sem rolagem da página para o lado", larg[0] <= larg[1], larg)
    pg.click("#btnApagar"); sim(); ok("21: apagar os dados deste navegador", pg.evaluate("localStorage.getItem('guia-ibis-estudo')") is None and est()["pecas"] == [])

    cel = nav.new_page(viewport={"width": 390, "height": 800}); cel.on("pageerror", lambda e: erros.append(str(e))); cel.goto(ARQ.as_uri()); cel.click("#btnExemplo"); cel.wait_for_timeout(200); larg = []
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio", "inicio"]: cel.click(f'nav button[data-pagina="{p}"]'); cel.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)"); larg.append(cel.evaluate("document.documentElement.scrollWidth"))
    ok("Celular: nenhuma página passa da largura da tela", max(larg) <= 390, larg)
    cel.click('nav button[data-pagina="e5"]'); cel.click("#btnReuniao"); ok("Celular: modo reunião cabe na tela", cel.evaluate("(() => { const b = document.querySelector('#rn_ok').getBoundingClientRect(), m = document.querySelector('#mapaReuniao').getBoundingClientRect(); return b.right <= 391 && b.bottom <= 800 && m.height > 150; })()"))
    ok("21: nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
