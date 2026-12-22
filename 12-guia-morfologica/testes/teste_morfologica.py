"""Testes automáticos do Guia Análise Morfológica (Playwright): critérios de aceite da spec."""
import itertools, json, math, pathlib, random, re, sys, tempfile, time, zipfile
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

fonte = ARQ.read_text(encoding="utf-8")
ok("25: arquivo sem travessões (os dois caracteres)", "\u2014" not in fonte and "\u2013" not in fonte)
ok("19: arquivo único, sem scripts ou estilos externos", not re.search(r'<script[^>]+src=|<link[^>]+stylesheet', fonte))
ok("19: sem recursos de linguagem posteriores a 2017 (?. e ??)", not re.search(r'[\w)\]]\?\.[a-zA-Z(\[]| \?\? ', fonte))
comum = ARQ.parent.parent / "_comum" / "gerador-word.js"
if comum.exists(): ok("Gerador de Word igual ao de _comum", comum.read_text(encoding="utf-8").strip() in fonte)

def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")
CH = lambda a, b: "|".join(sorted([a, b]))
def conta_fora(d, fixas=(), querer=False, ressalva=False):
    """A mesma conta, escrita de outro jeito e fora da página."""
    P = d["partes"]; dono = {f["id"]: p["id"] for p in P for f in p["formas"]}
    vale = lambda k: d["ligas"].get(CH(*[dono[x] for x in k.split("|")])) == "sim"
    M = {m: {frozenset(k.split("|")) for k, x in d["pares"].items() if x["m"] == m and vale(k)} for m in "XK"}
    N = {frozenset(k.split("|")) for k in d["naoquer"]}
    tem = lambda c, s: any(frozenset(q) in s for q in itertools.combinations(c, 2))
    todas = list(itertools.product(*[[f["id"] for f in p["formas"]] for p in P])); sol = [c for c in todas if not tem(c, M["X"])]
    r = {"total": len(todas), "sobra": len(sol), "limpas": sum(not tem(c, M["K"]) for c in sol), "queridas": sum(not tem(c, N) for c in sol)}
    vis = [c for c in sol if not (querer and tem(c, N)) and not (ressalva and tem(c, M["K"]))]
    fx = [{f["id"] for f in p["formas"] if f["id"] in fixas} for p in P]
    passa = lambda c, menos=-1: all(i == menos or not s or c[i] in s for i, s in enumerate(fx))
    r["resta"] = sum(passa(c) for c in vis); r["cont"] = {f["id"]: sum(c[i] == f["id"] and passa(c, i) for c in vis) for i, p in enumerate(P) for f in p["formas"]}
    r["volta"] = {}
    for k in M["X"]: r["volta"]["|".join(sorted(k))] = sum(not tem(c, M["X"] - {k}) for c in todas) - len(sol)
    return r
def sorteia(rd, np=None, tx=.15):
    P = [{"id": f"p{i}", "nome": f"Parte {i}", "formas": [{"id": f"f{i}x{j}", "nome": f"forma {j}"} for j in range(rd.randint(1, 4))]} for i in range(np or rd.randint(2, 5))]
    lig = {CH(a["id"], b["id"]): rd.choice(["sim", "sim", "nao"]) for a, b in itertools.combinations(P, 2) if rd.random() < .9}; par = {}; nq = {}
    for a, b in itertools.combinations(P, 2):
        for f in a["formas"]:
            for g in b["formas"]:
                z = rd.random(); m = "X" if z < tx else "K" if z < tx + .15 else "D" if z < tx + .2 else "P" if z < .9 else ""
                if m: par[CH(f["id"], g["id"])] = {"m": m, "tipo": "", "motivo": ""}
                if rd.random() < .05: nq[CH(f["id"], g["id"])] = "não"
    return {"formato": "guia-morfologica", "versao": 1, "partes": P, "ligas": lig, "pares": par, "naoquer": nq}
# texto fora da caixa ou caixas fora do desenho, nos quadros em SVG
VAZA = """sel => { const r = []; document.querySelectorAll(sel).forEach(s => { const W = s.viewBox.baseVal.width, H = s.viewBox.baseVal.height; s.querySelectorAll('g[data-forma]').forEach(g => { const a = g.querySelector('[data-caixa]').getBBox();
  if (a.x < 0 || a.x + a.width > W || a.y + a.height > H) r.push('fora do desenho'); g.querySelectorAll('text').forEach(t => { const b = t.getBBox(); if (b.x < a.x || b.x + b.width > a.x + a.width || b.y < a.y || b.y + b.height > a.y + a.height + 1) r.push('vaza: ' + t.textContent); }); }); }); return r; }"""

with sync_playwright() as pw:
    nav = pw.chromium.launch(); ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}); pg = ctx.new_page(); pg.set_default_timeout(8000)
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e))); pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(ARQ.as_uri())
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]'); op = lambda x: pg.click(f'[data-op="{x}"]')
    est = lambda: pg.evaluate("JSON.parse(JSON.stringify(MORFO_TESTE.estado()))"); conta = lambda: pg.evaluate("MORFO_TESTE.conta()")
    txt = lambda s: pg.inner_text(s); ha = lambda s: pg.locator(s).count() > 0
    def sim(): pg.click("#modalOk"); pg.wait_for_timeout(50)
    def por(d): pg.evaluate("d => MORFO_TESTE.por(d)", d)
    def exemplo():
        pg.click("#btnExemplo"); pg.wait_for_timeout(50)
        if pg.locator("#modal").is_visible(): sim()
    def fid(c): p = est()["partes"][ord(c[0]) - 65]; return p["formas"][int(c[1:]) - 1]["id"]
    def par(a, b): return est()["pares"].get(CH(fid(a), fid(b)), {}).get("m", "")

    # ---- 15, 23 e 24: Início ----
    ok("24: Início enxuto, com tudo fechado", pg.locator("#conteudo details[open]").count() == 0 and pg.is_visible("#btnEmBranco") and "Começar pela etapa 1" in txt("#btnEmBranco"))
    ok("24: link Todos os guias", pg.get_attribute("#btnTodosGuias", "href") == "../index.html")
    ok("23: autores e referências no Início", all(x in pg.text_content("#cartaoAutores") for x in ["ZWICKY", "RITCHEY", "JOHANSEN"]) and "Fritz Zwicky" in pg.text_content("#faixaAutoria"))
    d = pg.text_content("#difSCA"); ok("15: diferença para o SCA: frase, tabela e três perguntas", "que formas isto pode ter?" in d and pg.locator("#tabDif tbody tr").count() == 7 and pg.locator("#tresPerguntas li").count() == 3)
    pg.click("#difSCA summary"); alvo = pg.get_attribute('#difSCA [data-link="sca"]', "href"); ok("15: o link abre um guia que existe", (ARQ.parent / alvo).resolve().is_file(), alvo)
    if (ARQ.parent / alvo).resolve().is_file(): pg.click('#difSCA [data-link="sca"]'); ok("15: e é o do SCA", pg.title().startswith("Guia SCA") or "SCA" in pg.title(), pg.title()); pg.go_back(); pg.wait_for_timeout(200)

    # ---- 1 e 22: abas livres com o estudo vazio ----
    ok("1: estudo novo em branco", est()["partes"] == [] and all("vazio" in bola(pg, f"e{i}") for i in range(1, 8)))
    for i in range(1, 8):
        ir(f"e{i}"); ok(f"1 e 24: etapa {i} abre vazia, com explicação fechada", ha(f"#cartao_e{i}") and ha(f"#mais_e{i}") and not pg.evaluate(f"document.querySelector('#mais_e{i}').open") and all(x in pg.text_content(f"#mais_e{i}") for x in ["Para que serve", "Como fazer", "Cuidado"]))
    ir("relatorio"); ok("17: relatório do estudo vazio lista pendências", "Pendências por etapa" in txt("#relatorio") and "undefined" not in txt("#relatorio"))

    # ---- 2: cadastro ----
    ir("e1"); pg.fill("#c_pergunta", "Qual é a melhor festa?"); ok("Aviso quando a pergunta pede a melhor", ha("#avisoMelhor")); pg.fill("#c_pergunta", "Que formas pode ter a festa?"); ok("E some quando a pergunta é aberta", not ha("#avisoMelhor"))
    ir("e2"); pg.fill("#parte_nova", "Onde\n- Quando\n3. Quem paga"); pg.click("#btnAdd_parte"); ok("2: colar partes em lote", [p["nome"] for p in est()["partes"]] == ["Onde", "Quando", "Quem paga"])
    ir("e5"); ok("Etapa 5 sem formas explica o que falta", "sem nenhuma forma" in txt("#semDados"))
    ir("e3")
    for L, t in {"A": "Na praça\nNo salão", "B": "À tarde\nÀ noite\nDe madrugada", "C": "Cada um leva algo\nEntrada paga"}.items(): pg.fill(f"#nova_{L}", t); pg.click(f"#btnAdd_{L}")
    ok("2: colar formas em lote e conta em palavras", txt("#contaTotal") == "2 x 3 x 2 = 12 combinações", txt("#contaTotal"))
    pg.click('[data-na="C"]'); ok("Botão não se aplica", est()["partes"][2]["formas"][2]["nome"] == "Não se aplica" and not ha('[data-na="C"]')); pg.click('[data-apagar="C3"]'); ok("Apagar forma sem marcação não pergunta", len(est()["partes"][2]["formas"]) == 2)

    # ---- 4 a 10: pares ----
    ir("e4"); op("liga_AB-sim"); ok("4: pares por conferir não eliminam", conta()["sobra"] == 12 and "Faltam conferir 6 pares" in txt("#avisos4"))
    pg.click("#btnRestoNao"); ok("Atalho: as outras não têm ligação", sorted(est()["ligas"].values()) == ["nao", "nao", "sim"])
    pg.select_option("#par_A1_B3", "X"); pg.select_option("#par_A2_B1", "K"); pg.select_option("#par_A2_B2", "D"); ok("3 e 4: só o X elimina", conta()["sobra"] == 10 and conta()["limpas"] == 8, conta())
    pg.focus("#par_A1_B1"); pg.keyboard.press("k"); ok("21: marcar pelo teclado, sem perder o foco", par("A1", "B1") == "K" and pg.evaluate("document.activeElement.id") == "par_A1_B1"); pg.keyboard.press("-"); ok("21: e trocar", par("A1", "B1") == "P")
    pg.click("#btnResto"); ok("O resto pode pede confirmação", "já leu o bloco" in txt("#modalMsg")); sim(); ok("E preenche só os brancos", par("A2", "B3") == "P" and par("A1", "B3") == "X" and par("A2", "B2") == "D")
    ok("9: X sem motivo é pendência", "sem tipo ou motivo: A1 com B3" in txt("#avisos4") and pg.evaluate("itensEtapa('e4').some(x => !x[1] && /sem tipo ou motivo: 1/.test(x[0]))"))
    op("tipo_A1_B3-pratica"); pg.fill("#mot_A1_B3", "Barulho"); ok("9: com tipo e motivo, sai da lista", pg.evaluate("itensEtapa('e4').some(x => /tipo e o motivo/.test(x[0]) && x[1])"))
    ok("4: em discussão vira pendência", pg.evaluate("itensEtapa('e4').some(x => !x[1] && /em discussão: 1/.test(x[0]))"))
    antes = est()["pares"]; op("liga_AB-nao"); ok("5: desligar deixa de aplicar, guarda e avisa", conta()["sobra"] == 12 and est()["pares"] == antes and "ficam guardadas" in txt("#avisoLocal")); op("liga_AB-sim"); ok("5: religar traz tudo de volta", conta()["sobra"] == 10)
    ir("e2"); pg.fill("#nome_A", "Local"); op("desce-A"); e = est(); ok("2: mudar texto e ordem não apaga marcações", [p["nome"] for p in e["partes"]] == ["Quando", "Local", "Quem paga"] and e["pares"] == antes and conta()["sobra"] == 10); op("sobe-B")
    ir("e3"); op("desce-A1"); ok("2: mudar a ordem das formas também não", par("A2", "B3") == "X" and conta()["sobra"] == 10); op("sobe-A2")
    pg.fill("#nova_B", "De manhã"); pg.click("#btnAdd_B"); ir("e4"); ok("Forma nova entra por conferir", "Faltam conferir 2 pares" in txt("#avisos4"))
    ir("e3"); pg.click('[data-apagar="B3"]'); ok("16: apagar com marcações avisa e lista", "2 pares já conferidos" in txt("#modalMsg") and "A1 com B3" in txt("#modalMsg")); pg.click("#modalCancelar"); ok("16: cancelar não apaga", len(est()["partes"][1]["formas"]) == 4); pg.click('[data-apagar="B3"]'); sim(); ok("16: confirmar apaga a forma e os pares", len(est()["partes"][1]["formas"]) == 3 and len(est()["pares"]) == 4)
    ir("e2"); pg.click('[data-apagar="C"]'); ok("16: apagar parte com formas avisa", "2 formas" in txt("#modalMsg")); pg.click("#modalCancelar")

    # ---- 3 e 6: a conta, contra outra feita fora da página ----
    rd = random.Random(12); ruim = []; ruim2 = []; ruim3 = []
    for i in range(200):
        d = sorteia(rd, tx=rd.choice([0, .1, .25, .6])); por(d); c = conta(); f = conta_fora(d)
        if any(c[k] != f[k] for k in ["total", "sobra", "limpas", "queridas"]): ruim.append((i, c, f))
        if c["volta"] != f["volta"]: ruim2.append(i)
        ids = [x["id"] for p in d["partes"] for x in p["formas"]]; fx = rd.sample(ids, rd.randint(0, min(4, len(ids)))); q, r = rd.random() < .5, rd.random() < .3
        a = pg.evaluate("([f, q, r]) => MORFO_TESTE.explorar(f, {querer:q, ressalva:r})", [fx, q, r]); b = conta_fora(d, fx, q, r)
        if a["resta"] != b["resta"] or a["cont"] != b["cont"]: ruim3.append(i)
    ok("3: 200 quadros sorteados, conta igual à de fora", not ruim, ruim[:1]); ok("Quantas voltariam sem cada X: igual à conta de fora", not ruim2, ruim2[:5]); ok("6 e 8: números com formas fixas e filtros, iguais à conta de fora", not ruim3, ruim3[:5])

    # ---- 7 e 10: motivos e sinais ----
    def base(nf, xs, ligas="todas"):
        P = [{"id": f"p{i}", "nome": f"Parte {i}", "formas": [{"id": f"f{i}x{j}", "nome": f"forma {j}"} for j in range(n)]} for i, n in enumerate(nf)]
        return {"formato": "guia-morfologica", "partes": P, "ligas": {CH(a["id"], b["id"]): "sim" for a, b in itertools.combinations(P, 2)}, "pares": {CH(a, b): {"m": "X", "tipo": "logica", "motivo": f"motivo {a} {b}"} for a, b in xs}, "naoquer": {}}
    sinais = lambda: pg.evaluate("sinaisEspaco()")
    ir("e5"); por(base([2, 2], [("f0x0", "f1x0"), ("f0x0", "f1x1"), ("f0x1", "f1x0"), ("f0x1", "f1x1")])); ok("3 e 10: zero combinações, com aviso", conta()["sobra"] == 0 and ha('[data-sinal="nada"]') and "muitas" not in sinais())
    por(base([2, 2], [])); ok("3 e 10: nenhum X, nada eliminado e nenhum sinal", conta()["sobra"] == 4 and sinais() == [])
    por(base([2, 2], [("f0x0", "f1x0"), ("f0x0", "f1x1")])); ok("10: forma sem par possível nunca aparece", "nunca" in sinais() and "A1" in txt('[data-sinal="nunca"]')); ir("e4"); ok("10: e a etapa 4 diz o que fazer", "não combina com nenhuma" in txt("#avisos4") and "não se aplica" in txt("#avisos4"))
    por(base([4, 5], [(f"f0x{i}", f"f1x{j}") for i in range(4) for j in range(5) if (i, j) not in [(0, 0), (1, 1)]])); ok("10: exatamente 10% não gera o sinal de muitas", conta()["sobra"] == 2 and "muitas" not in sinais(), sinais()); ok("Mais da metade de X num bloco avisa", ha("#avisoMuitoX"))
    por(base([4, 5], [(f"f0x{i}", f"f1x{j}") for i in range(4) for j in range(5) if (i, j) not in [(0, 0), (1, 1), (2, 2)]])); ok("10: 15% gera", "muitas" in sinais())
    ir("e5"); por(base([2, 2, 2], [("f0x0", "f1x0"), ("f1x1", "f2x0")])); pg.click('[data-forma="A1"]'); pg.click('[data-forma="B1"]'); t = txt("#porque"); ok("7: o par e o motivo certos", "A1 com B1" in t and "motivo f0x0 f1x0" in t and "Contradição" in t, t)
    pg.click('[data-forma="C1"]'); ok("7: quando nenhum par explica, diz que é o conjunto", ha("#porqueConjunto")); pg.click("#btnSoEsta"); ok("7: fixar só esta", pg.get_attribute('[data-forma="C1"]', "aria-pressed") == "true" and pg.get_attribute('[data-forma="A1"]', "aria-pressed") == "false")

    # ---- 13: exemplo ----
    exemplo(); c = conta(); ok("13: 1.296, 363, 207 e 312", [c[k] for k in ["total", "sobra", "limpas", "queridas"]] == [1296, 363, 207, 312], c)
    e = est(); ok("13: 85 pares, 15 X, 4 K e 1 indesejado", [len(e["pares"]), sum(x["m"] == "X" for x in e["pares"].values()), sum(x["m"] == "K" for x in e["pares"].values()), len(e["naoquer"])] == [85, 15, 4, 1])
    ok("13: exemplo completo nas 7 etapas", all("completo" in bola(pg, f"e{i}") for i in range(1, 8)), pg.evaluate("ETAPAS.map(e => itensEtapa(e.id).filter(x => !x[1]))"))
    ir("e5"); ok("13: placar", "De 1.296 combinações, sobraram 363 (28%)" in txt("#placar") and "207" in txt("#placar2") and "312" in txt("#placar2")); ok("O exemplo abre com a primeira pergunta no quadro", "restam 57" in txt("#resta"))
    ok("13: as três perguntas", ["57" in txt("#es_1"), "96" in txt("#es_2") and "F1" in txt("#es_2"), "15" in txt("#es_3")] == [True] * 3)
    ok("13: em 6 meses, só casas (48) e auxílio (9)", [txt(f'[data-forma="{x}"]').split()[-1] for x in ["A3", "A4"]] == ["48", "9"] and all("de fora" in txt(f'[data-forma="{x}"]') for x in ["A1", "A2", "B3"]))
    pg.click('[data-forma="C1"]'); op("filtro-ressalva"); ok("13 e 8: baixa renda, 6 meses e sem ressalva: 3, só auxílio", "restam 3 " in txt("#resta") and "de fora" in txt('[data-forma="A3"]') and est()["pares"] == e["pares"], txt("#resta")); pg.click('[data-forma="A3"]'); ok("7: com o filtro, o motivo é a ressalva", "Tem ressalva" in txt("#porque"), txt("#porque")); op("filtro-ressalva")
    pg.click("#btnSoltar"); op("filtro-querer"); ok("8: filtro do indesejado", "312" in txt("#resta")); op("filtro-querer"); ok("8: e volta", "363" in txt("#resta"))
    pg.click('[data-forma="A1"]'); pg.click('[data-forma="A4"]'); ok("6: duas fixas na mesma coluna valem como uma ou outra", "restam 75 " in txt("#resta"), txt("#resta")); pg.focus('[data-forma="B1"]'); pg.keyboard.press("Enter"); ok("21: quadro pelo teclado, sem perder o foco", pg.get_attribute('[data-forma="B1"]', "aria-pressed") == "true" and pg.evaluate("document.activeElement.dataset.forma") == "B1")
    pg.click("#btnGuardarES"); ok("Guardar pergunta", len(est()["es"]) == 4 and "ou" in txt("#es_4")); pg.click("#btnGuardarES"); ok("Repetida não entra", "já está guardada" in txt("#modalMsg")); sim()
    pg.select_option("#nq_a", fid("A1")); pg.select_option("#nq_b", fid("B4")); pg.click("#btnAdd_nq"); ok("Par já impossível não entra no indesejado", "já está marcado como X" in txt("#modalMsg")); sim()
    pg.select_option("#nq_b", fid("A2")); pg.click("#btnAdd_nq"); ok("Nem duas formas da mesma parte", "mesma parte" in txt("#modalMsg")); sim(); ok("Nada mudou", len(est()["naoquer"]) == 1)
    pg.click("#btnSoltar"); ok("Lista em páginas de 20", pg.locator("#tabComb tbody tr").count() == 20 and "de 19" in txt("#cartao_e5")); g = pg.get_attribute("[data-guardar]", "data-guardar"); pg.click(f'[data-guardar="{g}"]'); ok("Guardar combinação da lista", len(est()["combos"]) == 5); pg.click(f'[data-guardar="{g}"]'); ok("Repetida não entra na etapa 6", "já está na etapa 6" in txt("#modalMsg")); sim()

    # ---- 12: combinações com nome ----
    ir("e6"); pg.select_option("#cb_1_B", fid("B1")); ok("12: combinação com X mostra qual é", ha('[data-impossivel="1"]') and "A4 com B1" in txt('[data-impossivel="1"]')); ok("12: e não conta como possível", not pg.evaluate("possivel(estado.combos[0])"))
    pg.select_option("#cb_1_B", fid("B4")); ir("e4"); pg.select_option("#bl_qual", pg.evaluate("blocosLigados()[2].k")); pg.select_option("#par_A4_E3", "X"); ir("e6"); ok("12: mudança posterior avisa e guarda", ha('[data-impossivel="1"]') and len(est()["combos"]) == 5)
    exemplo(); ir("e6"); ok("Diferenças entre as combinações", "Socorro rápido e Casas espalhadas: 3 de 6" in txt("#diferencas") and "Socorro rápido e Vida no centro: 6 de 6" in txt("#diferencas")); ok("Sem representante: B2, C3, D3 e E1", re.findall(r"^([A-F]\d)\.", txt("#semRep"), re.M) == ["B2", "C3", "D3", "E1"], txt("#semRep"))
    ir("e7"); ok("Etapa 7: os cinco que mais pesam", pg.evaluate("[...document.querySelectorAll('[data-pesa]')].map(e => e.dataset.pesa)") == ["A3_B4", "A1_F2", "A2_E3", "C1_D3", "A1_F1"]); op("seguro_A3_B4-nao"); ok("X inseguro entra na lista de conferir", ha('[data-conferir="A3_B4"]')); op("seguro_A3_B4-sim")

    # ---- 14, 21 e 22: textos de todas as etapas ----
    t, rep = "", []
    for i in range(1, 8): ir(f"e{i}"); rep += pg.evaluate("[...document.querySelectorAll('[id]')].map(e => e.id).filter((x, i, v) => v.indexOf(x) !== i)"); t += pg.text_content("#conteudo"); ok(f"22: etapa {i} com selos, prática e saiba mais", pg.locator("#conteudo .selo").count() >= 2 and pg.locator("#conteudo details.saiba").count() >= 3)
    ir("relatorio"); rel = txt("#relatorio"); ok("14: sem nota nem classificação", not re.search(r"pontuação|nota final|ranking|\d+º lugar", t + rel)); ok("Nenhum identificador repetido", not rep, rep[:5])
    ok("21: rótulo em todo campo", pg.evaluate("(() => { let f = 0; ['e1','e2','e3','e4','e5','e6','e7'].forEach(p => { irPara(p); document.querySelectorAll('#conteudo select, #conteudo input[type=text]').forEach(x => { if (!x.getAttribute('aria-label') && !document.querySelector('label[for=\"' + x.id + '\"]') && !x.placeholder) f++; }); }); return f; })()") == 0)

    # ---- 17 e 23: relatório ----
    ir("relatorio"); ok("17: exemplo sem pendências", "Não há pendências" in rel and "undefined" not in rel and "NaN" not in rel); ok("23: 'Proposto por' em cada capítulo do método", pg.locator("#relatorio .proposto").count() == 8)
    s = pg.evaluate(VAZA, "#relatorio svg"); nt = pg.locator("#relatorio table").count(); ok("17: 8 figuras, sem texto vazando", pg.locator("#relatorio svg").count() == 8 and not s, s[:4]); ok("17: 363 não são listadas, e a conta é explicada", "só entra no relatório até 60" in rel)
    with pg.expect_download() as dl: pg.click("#btnWord")
    z = zipfile.ZipFile(dl.value.path()); doc = z.read("word/document.xml").decode(); ok("17: Word com títulos, tabelas e figuras", 'w:val="Heading1"' in doc and 'w:val="Heading2"' in doc and doc.count("<w:tbl>") == nt == 20 and len([n for n in z.namelist() if n.startswith("word/media/")]) == 8, (doc.count("<w:tbl>"), nt))
    ok("17: legendas numeradas em ordem", re.findall(r"^Tabela (\d+):", rel, re.M) == [str(i) for i in range(1, nt + 1)])

    # ---- 18 e 20: guarda e arquivo ----
    pg.fill("#f_autor", "Fulano de Tal"); pg.wait_for_timeout(500); antes = est(); ok("20: o autor não vai para a guarda automática", "Fulano" not in pg.evaluate("localStorage.getItem('guia-morfologica-estudo')"))
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    tmp = pathlib.Path(tempfile.mkdtemp()) / "x.morfo.json"; dl.value.save_as(tmp); ok("18: arquivo .morfo.json", dl.value.suggested_filename.endswith(".morfo.json"))
    pg.reload(); ok("18: o estudo volta ao recarregar", est() == antes); pg.click("#btnNovo"); sim(); ok("18: resetar", est()["partes"] == [] and "vazio" in bola(pg, "e2"))
    pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(400); ok("18: abrir o arquivo devolve tudo", est() == antes); ir("relatorio"); ok("18: o autor volta do arquivo", pg.input_value("#f_autor") == "Fulano de Tal")
    outro = tmp.with_name("ruim.json"); outro.write_text('{"formato":"guia-sca"}'); pg.set_input_files("#arquivo", str(outro)); sim(); pg.wait_for_timeout(300); ok("18: arquivo de outro guia é recusado", "não foi criado pelo Guia Análise Morfológica" in txt("#modalMsg")); sim(); ok("18: e o estudo atual fica", est() == antes)
    x = json.loads(tmp.read_text(encoding="utf-8")); X = '<img src=x onerror="window.furou=1">'
    for p in x["partes"]:
        p["nome"] = p["perg"] = p["expl"] = X
        for f in p["formas"]: f["nome"] = X
    for k in x["pares"]: x["pares"][k]["motivo"] = X
    for c in x["combos"]: c["nome"] = c["historia"] = X
    a, b = x["partes"][0]["formas"][0]["id"], x["partes"][0]["formas"][1]["id"]; n = len(x["pares"])
    x["pares"][CH(a, b)] = {"m": "X"}; x["pares"]["nada|zero"] = {"m": "X"}; x["pares"]["__proto__|x"] = {"m": "X"}; x["pares"][next(iter(x["pares"]))]["m"] = "Q"; x["es"].append({"id": "zz", "fixas": ["nada"]}); x["combos"][0]["formas"][x["partes"][0]["id"]] = "nada"; por(x)
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: ir(p)
    pg.wait_for_timeout(200); e = est(); ok("20: texto com código é mostrado como texto", pg.evaluate("window.furou") is None); ok("18: pares, perguntas e escolhas inválidos são ignorados", len(e["pares"]) == n - 1 and len(e["es"]) == 3 and len(e["combos"][0]["formas"]) == 5, (len(e["pares"]), n))

    # ---- 11: tamanho máximo ----
    G = lambda nf: {"formato": "guia-morfologica", "partes": [{"id": f"p{i}", "nome": "Coordenação de MMMMMMMMMM regional", "formas": [{"id": f"f{i}x{j}", "nome": "Atendimento domiciliar metropolitano extraordinário número %d" % j} for j in range(n)]} for i, n in enumerate(nf)], "ligas": {}, "pares": {}}
    d = G([5, 5, 5, 5, 5, 2, 4, 4]); d["ligas"] = {CH(a["id"], b["id"]): "sim" for a, b in itertools.combinations(d["partes"], 2)}; rd = random.Random(5)
    for a, b in itertools.combinations(d["partes"], 2):
        for f in a["formas"]:
            for g in b["formas"]: d["pares"][CH(f["id"], g["id"])] = {"m": rd.choice("XPPPPPPPPPPK"), "tipo": "logica", "motivo": "motivo"}
    ok("11: caso de 100 mil combinações", math.prod(len(p["formas"]) for p in d["partes"]) == 100000); por(d); ir("e5"); ok("11: calcula no limite", conta()["pronta"] and conta()["sobra"] > 0, conta()["sobra"])
    alvo = pg.locator("#quadro5 .fm:not(.fora)").first.get_attribute("data-forma"); T = pg.evaluate("c => { const t = performance.now(); document.querySelector('[data-forma=\"' + c + '\"]').click(); document.body.offsetHeight; return performance.now() - t; }", alvo); ok("11: clique no quadro em até 1 segundo", T < 1000, T)
    d2 = json.loads(json.dumps(d)); d2["pares"] = {}; por(d2); T = pg.evaluate("() => { const t = performance.now(); document.querySelector('[data-forma=\"A1\"]').click(); document.body.offsetHeight; return performance.now() - t; }"); ok("11: mesmo com as 100 mil possíveis", T < 1000 and conta()["sobra"] == 100000, T); por(d)
    t0 = time.time()
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: ir(p)
    ok("11: 8 telas no limite em menos de 8 s", time.time() - t0 < 8, time.time() - t0); s = pg.evaluate(VAZA, "#relatorio svg"); ok("17: quadro máximo sem texto vazando", not s, s[:4]); alt = pg.evaluate("[...document.querySelectorAll('#relatorio svg')].map(s => s.viewBox.baseVal.height / s.viewBox.baseVal.width)"); ok("17: a figura cabe numa folha", max(alt) <= 1.45, max(alt))
    larg = pg.evaluate("[document.documentElement.scrollWidth, innerWidth]"); ok("Sem rolagem da página para o lado", larg[0] <= larg[1], larg)
    por(G([7] * 8)); ir("e3"); ok("11: acima do limite avisa", ha("#avisoGrande")); ir("e5"); ok("11: e a etapa 5 explica, sem travar", "Junte formas" in txt("#semDados")); ir("relatorio"); ok("11: relatório também", "acima do limite" in txt("#relatorio")); s = pg.evaluate(VAZA, "#relatorio svg"); alt = pg.evaluate("[...document.querySelectorAll('#relatorio svg')].map(s => s.viewBox.baseVal.height / s.viewBox.baseVal.width)"); ok("17: 8 partes com 7 formas cabem na folha", not s and max(alt) <= 1.45 and len(alt) == 2, (s[:2], alt))
    ir("e2"); ok("Limite de 8 partes", not ha("#parte_nova")); ir("e3"); ok("Limite de 7 formas", not ha("#nova_A"))
    pg.click("#btnApagar"); sim(); ok("20: apagar os dados deste navegador", pg.evaluate("localStorage.getItem('guia-morfologica-estudo')") is None and est()["partes"] == [])

    cel = nav.new_page(viewport={"width": 390, "height": 800}); cel.on("pageerror", lambda e: erros.append(str(e))); cel.goto(ARQ.as_uri()); cel.click("#btnExemplo"); cel.wait_for_timeout(200); larg = []
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio", "inicio"]: cel.click(f'nav button[data-pagina="{p}"]'); cel.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)"); larg.append(cel.evaluate("document.documentElement.scrollWidth"))
    ok("Celular: nenhuma página passa da largura da tela", max(larg) <= 390, larg)
    ok("20: nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
