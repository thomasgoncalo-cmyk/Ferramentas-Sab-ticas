"""Testes automáticos do Guia SAST (Playwright): critérios de aceite da spec."""
import json, tempfile, sys, pathlib, random, re, time, zipfile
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
IMP = {"pouco": 1, "um pouco": 2, "muito": 3, "decisivo": 4}; CER = {"quase nenhuma": 1, "pouca": 2, "boa": 3, "quase total": 4}
REG = {"crítico": "critico", "firme": "firme", "secundário certo": "certo", "secundário duvidoso": "duvidoso"}

def estudo(grupos):
    """grupos: uma lista por grupo de (parte, importância, certeza, contrário, levar)."""
    d = {"formato": "guia-sast", "versao": 1, "caminhos": [], "grupos": [], "partes": [], "pres": [], "choques": []}
    for g, l in enumerate(grupos):
        d["grupos"].append({"id": f"g{g}", "nome": f"grupo {g}"})
        for q in dict.fromkeys(x[0] for x in l): d["partes"].append({"id": f"q{g}_{q}", "g": f"g{g}", "nome": f"parte {q}"})
        for i, x in enumerate(l): d["pres"].append({"id": f"p{g}_{i}", "parte": f"q{g}_{x[0]}", "texto": f"supõe {i}", "imp": x[1], "cer": x[2], "contrario": x[3], "levar": x[4]})
    return d

def conta(grupos):
    """As mesmas regras da spec, escritas de outro jeito e fora da página."""
    r = {"regioes": {}, "debate": [], "criticos": {}}
    for g, l in enumerate(grupos):
        n = 0
        for q in dict.fromkeys(x[0] for x in l):
            for parte, imp, cer, con, lev in [x for x in l if x[0] == q]:
                n += 1; c = "ABCD"[g] + str(n)
                reg = "" if 0 in (imp, cer) else {(1, 0): "critico", (1, 1): "firme", (0, 0): "duvidoso", (0, 1): "certo"}[(imp > 2, cer > 2)]
                r["regioes"][c] = "fora" if con == "nao" else reg
                if con == "nao": continue
                if lev == "sim" or (lev == "" and reg == "critico"): r["debate"].append(c)
                if reg == "critico": r["criticos"].setdefault(f"parte {q}", []).append(c)
    return r

with sync_playwright() as pw:
    nav = pw.chromium.launch(); ctx = nav.new_context(accept_downloads=True); pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(ARQ.as_uri())
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    op = lambda x: pg.click(f'[data-op="{x}"]')
    est = lambda: pg.evaluate("JSON.parse(JSON.stringify(SAST_TESTE.estado()))")
    res = lambda: pg.evaluate("SAST_TESTE.resumo()")
    def por(d): pg.evaluate("d => SAST_TESTE.por(d)", d)
    def add(pre, *l):
        for x in l: pg.fill(f"#{pre}_novo", x); pg.click(f"#btnAdd_{pre}")
    def sobre(i, *l):
        for x in l: pg.fill(f"#novo_sobre_{i}", x); pg.click(f"#btnAdd_sobre_{i}")

    # ---- 24 e 23: tela inicial ----
    ok("24: Início com os blocos extras fechados", pg.evaluate("[...document.querySelectorAll('#conteudo details')].every(d => !d.open)") and pg.locator("#conteudo details.recolhe").count() == 4)
    ok("24: boas-vindas, título e Começar", pg.inner_text("#cartaoComecar h2") == "Bem-vindo ao Guia SAST" and pg.locator("#f_titulo").count() == 1 and "Começar" in pg.inner_text("#btnEmBranco"))
    ok("24: cabeçalho sem frase de efeito e com 'Todos os guias'", pg.locator("header p").count() == 0 and pg.get_attribute("#btnTodosGuias", "href") == "../index.html")
    ok("1: estudo novo em branco", est()["grupos"] == [] and est()["questao"] == "")
    pg.click("#cartaoAutores summary"); aut = pg.inner_text("#cartaoAutores")
    ok("23: texto-base e demais obras", "Challenging strategic planning assumptions" in pg.inner_text("#livroBase") and all(x in aut for x in ["EMSHOFF", "KILMANN", "JACKSON", "FLOOD", "BARABBA", "SCHWEIGER", "CHOWDHURY", "LEEUW"]))
    ok("23: diz o que não foi lido", "não foram consultados" in pg.inner_text("#baseLida"))
    dois = ["10.1287/mnsc.15.8.B403", "10.2307/257398", "10.1287/mnsc.25.6.583", "10.2307/41165323", "10.1007/BF01061615", "10.1057/9781137386403_3", "10.2307/255859", "10.1177/109821400302400102"]
    ok("23: DOI das obras", all(pg.locator(f'#cartaoAutores a[href="https://doi.org/{d}"]').count() == 1 for d in dois))
    pg.click("#sobreSAST summary"); ok("23: faixa de autoria e figura", "Richard O. Mason" in pg.inner_text("#faixaAutoria") and pg.locator("#figSast svg").count() == 1)

    # ---- 1, 22 e 24: etapas livres ----
    for i in range(1, 8):
        ir(f"e{i}"); txt = pg.evaluate(f"document.querySelector('#mais_e{i}').textContent")
        ok(f"1 e 24: etapa {i} abre vazia, com a caixa curta e a explicação fechada", "O que é esta etapa?" in pg.inner_text(".explica") and "vazio" in bola(pg, f"e{i}")
           and not pg.evaluate(f"document.querySelector('#mais_e{i}').open") and all(x in txt for x in ["Para que serve:", "Como fazer:", "Cuidado:"]) and pg.locator(f"#mais_e{i} p").count() == 4)
    ir("relatorio"); t = pg.inner_text("#relatorio")
    ok("17: relatório vazio sai e lista as pendências", "Pendências por etapa" in t and "Pelo menos 2 grupos" in t and "undefined" not in t and "NaN" not in t)
    with pg.expect_download() as dl0: pg.click("#btnWord")
    ok("17: Word do estudo vazio", zipfile.ZipFile(dl0.value.path()).testzip() is None)

    # ---- etapa 1 ----
    ir("e1"); pg.fill("#c_questao", "Abrir aos domingos?"); add("cam", "Abrir", "Fechar"); pg.fill("#cam_desc_1", "das 8h às 12h")
    op("serve_opostas-nao"); ok("Etapa 1: sem visões opostas, sugere o SODA", "Guia SODA" in pg.inner_text("#aviso_opostas")); op("serve_opostas-sim")
    op("serve_livres-nao"); ok("Etapa 1: com medo de falar, sugere o CSH", "Guia CSH" in pg.inner_text("#aviso_livres")); op("serve_livres-sim")
    op("modo-individual"); ok("Etapa 1: orienta quem trabalha sozinho", pg.locator("#dicaIndividual").count() == 1)
    ok("Etapa 1 completa", "completo" in bola(pg, "e1"))

    # ---- etapa 2 ----
    ir("e2"); add("gr", "Sim"); ok("Etapa 2: avisa que um grupo só não basta", "só um grupo" in pg.inner_text("#avisosE2"))
    add("gr", "Não"); k = [x["id"] for x in est()["caminhos"]]; op(f"cam_A-{k[0]}"); op(f"cam_B-{k[0]}")
    a = pg.inner_text("#avisosE2"); ok("Etapa 2: caminho sem grupo e caminho repetido", "Ninguém defende o caminho “Fechar”" in a and "A e B defendem o mesmo caminho" in a)
    op(f"cam_B-{k[1]}"); ok("Etapa 2: os avisos somem", pg.locator("#avisosE2").count() == 0)
    op("uniao_A-area"); op("uniao_B-outro"); pg.fill("#uniaoOutro_B", "Moram longe"); add("membA", "Vendedores"); add("membB", "Caixas"); ok("Etapa 2 completa", "completo" in bola(pg, "e2"))

    # ---- 4: a vez de cada grupo ----
    ir("e3"); add("parte", "Clientes do bairro", "Vizinhos", "Prefeitura")
    pg.fill("#parte_novo", "vizinhos"); pg.click("#btnAdd_parte"); ok("Etapa 3: não repete a mesma parte", "já está na lista" in pg.inner_text("#modalMsg")); pg.click("#modalOk")
    pg.click('[data-grupo="B"]'); ok("4: a troca de grupo passa por uma capa", pg.locator("#capaVez").count() == 1 and pg.locator("#parte_novo").count() == 0 and "Clientes do bairro" not in pg.inner_text("#conteudo"))
    pg.click("#btnVez"); ok("4: o grupo B não vê o trabalho do A", "Clientes do bairro" not in pg.inner_text("#conteudo") and pg.locator("#outrosGrupos").count() == 0 and pg.evaluate("![...document.querySelectorAll('#conteudo input')].some(i => i.value === 'Clientes do bairro')"))
    add("parte", "Fregueses", "VIZINHOS"); pg.click("#c_esconder"); ok("4: desligado, dá para ver os outros grupos", "Clientes do bairro" in pg.evaluate("document.querySelector('#outrosGrupos').textContent"))
    pg.click('[data-grupo="A"]'); ok("4: desligado, a troca é direta", pg.locator("#capaVez").count() == 0 and pg.input_value("#parte_1") == "Clientes do bairro"); pg.click("#c_esconder")
    ok("Etapa 3 completa", "completo" in bola(pg, "e3"))

    # ---- 2, 3 e 7: pressupostos ----
    ir("e4"); ok("Etapa 4: uma frase por parte", pg.locator(".parte-bloco").count() == 3)
    sobre(1, "compram no domingo", "vamos fazer propaganda"); sobre(2, "não reclamam do barulho")
    ok("Etapa 4: avisa quando parece tarefa", pg.is_visible("#tarefa_A2") and not pg.is_visible("#tarefa_A1"))
    pg.fill("#pres_A2", "veem a propaganda"); ok("Etapa 4: o aviso some ao corrigir", not pg.is_visible("#tarefa_A2"))
    casos = {"faremos uma campanha": 1, "Precisamos de dinheiro": 1, "temos que contratar": 1, "temos clientes fiéis": 0, "vão mudar de hábito": 0, "aceitam o preço": 0, "": 0}
    ok("Etapa 4: lembrete de tarefa em casos variados", all(pg.evaluate("t => SAST_TESTE.pareceTarefa(t)", t) == bool(v) for t, v in casos.items()))
    ok("Etapa 4: diz que parte ficou sem pressuposto", "Prefeitura" in pg.inner_text("#avisoSemPres")); sobre(3, "autoriza")
    for x in ["A1", "A2", "A3"]: op(f"contrario_{x}-sim")
    op("contrario_A4-nao"); ok("7: 'não' explica que sai do mapa", pg.locator("#fora_A4").count() == 1)
    ir("e5"); ok("7: fora do mapa e da avaliação", pg.locator("[data-avalia]").count() == 3 and res()["regioes"]["A4"] == "fora")
    ir("e4"); op("contrario_A4-nao"); ok("7: dá para desfazer, sem perder nada", pg.locator("#fora_A4").count() == 0 and pg.input_value("#pres_A4") == "autoriza" and res()["regioes"]["A4"] == ""); op("contrario_A4-sim")
    pg.click('[data-desce="A1"]'); ok("2: reordenar troca os rótulos", pg.input_value("#pres_A1") == "veem a propaganda"); pg.click('[data-sobe="A2"]')

    # ---- 5, 6, 8 e 9: mapa ----
    ir("e5"); op("imp_A1-4"); ok("6: com uma resposta só, não vai ao mapa", pg.locator("#mapaGrupo [data-ponto]").count() == 0 and "A1" in pg.inner_text("#semLugar"))
    op("cer_A1-2"); ok("6: com as duas, vai", pg.locator('#mapaGrupo [data-ponto="A1"]').count() == 1 and "A1" not in pg.inner_text("#semLugar"))
    for x, i, c in [("A2", 1, 4), ("A3", 3, 3), ("A4", 4, 2)]: op(f"imp_{x}-{i}"); op(f"cer_{x}-{c}")
    ok("9: os críticos já vêm marcados", res()["debate"] == ["A1", "A4"], res()["debate"])
    pg.click('[data-levar="A3"]'); pg.click('[data-levar="A4"]'); ok("9: o grupo marca e desmarca", res()["debate"] == ["A1", "A3"])
    op("cer_A3-1"); op("cer_A3-4"); op("cer_A4-1"); ok("9: a escolha vale mesmo quando a resposta muda", res()["debate"] == ["A1", "A3"]); pg.click('[data-levar="A4"]')
    ir("e3"); pg.fill("#parte_1", "Clientes"); ir("e5"); ok("3: mudar o nome de uma parte não apaga respostas", res()["regioes"]["A1"] == "critico" and "Clientes: compram no domingo" in pg.inner_text('[data-avalia="A1"]'))
    ir("e4"); pg.click('[data-grupo="B"]'); pg.click("#btnVez"); sobre(1, "não compram no domingo"); sobre(2, "não reclamam"); op("contrario_B1-sim"); op("contrario_B2-sim")
    ir("e5"); ok("A vez do grupo continua ao mudar de etapa", "Fregueses" in pg.inner_text('[data-avalia="B1"]'))
    for x, i, c in [("B1", 4, 2), ("B2", 3, 1)]: op(f"imp_{x}-{i}"); op(f"cer_{x}-{c}")
    ok("Etapa 5 completa", "completo" in bola(pg, "e5"))

    # ---- 10 e 11: choques ----
    ir("e6"); ok("Etapa 6: apresentação antes do debate", pg.locator("#caso_A").count() == 1 and pg.locator("#c_escl_B").count() == 1)
    ok("10: sugere pares da mesma parte (sem ligar para maiúsculas)", res()["sugestoes"] == ["A3-B2"], res()["sugestoes"])
    pg.click("#juntarPartes summary"); pg.select_option("#sel_f1", label="Clientes"); pg.select_option("#sel_f2", label="Fregueses"); pg.click("#btnJuntar")
    ok("11: juntar partes de nomes diferentes", "Clientes / Fregueses" in res()["familias"] and res()["criticos"].get("Clientes / Fregueses") == ["A1", "B1"], res())
    ok("10: juntar partes cria a sugestão", res()["sugestoes"] == ["A1-B1", "A3-B2"]); pg.click("#sug_contra"); pg.click("#sug_mesmo")
    ok("10: pontos de choque guardados e desenhados", res()["choques"] == ["A1-B1-contra", "A3-B2-mesmo"] and pg.locator("#mapaTodos path[data-choque]").count() == 2)
    ok("Etapa 6: mostra respostas diferentes de quem diz o mesmo", "A3" in pg.inner_text("#perg_q3") and "B2" in pg.inner_text("#perg_q3"))
    pg.click("#ligarMao summary"); aid = [p["id"] for p in est()["pres"] if p["texto"] == "autoriza"][0]; pg.select_option("#sel_a", aid)
    ok("10: só oferece pressupostos do outro grupo", all(o.startswith(("B", "Escolha")) for o in pg.locator("#sel_b option").all_inner_texts()) and pg.locator("#sel_b option").count() == 3)
    bid = [p["id"] for p in est()["pres"] if p["texto"] == "não reclamam"][0]; pg.select_option("#sel_b", bid); pg.click("#lig_contra"); ok("10: ligar à mão", "A4-B2-contra" in res()["choques"])
    pg.click('[data-lig="A4-B2"] [data-apagar]'); ok("10: tirar", "A4-B2-contra" not in res()["choques"])
    x = est(); x["choques"] = [{"id": "z1", "a": aid, "b": x["pres"][0]["id"], "tipo": "contra"}]; ok("10: arquivo com choque dentro do mesmo grupo é corrigido", pg.evaluate("d => SAST_TESTE.validar(d).choques.length", x) == 0)
    pg.click('[data-incomoda="A-B1"]'); pg.fill("#inc_A_B1", "não temos certeza"); pg.click('[data-incomoda="B-A1"]'); ok("Etapa 6: o que mais incomoda", len(est()["incomoda"]) == 2 and pg.locator('[data-incomoda="A-A1"]').count() == 0)

    # ---- 12 e 13: mudanças e síntese ----
    op("acao_A1-muda"); ok("12: começa com o texto antigo", pg.input_value("#novo_A1") == "compram no domingo"); pg.fill("#novo_A1", "compram no domingo de manhã"); op("aceito_A1-sim")
    op("acao_A3-sai"); op("acao_B1-fica"); op("aceito_B1-nao"); op("acao_B2-fica"); op("aceito_B2-sim")
    ok("12: guarda os dois textos", [(p["texto"], p["novo"]) for p in est()["pres"] if p["acao"] == "muda"] == [("compram no domingo", "compram no domingo de manhã")])
    ok("13: aceitos e o que falta descobrir", res()["aceitos"] == ["A1", "B2"] and res()["descobrir"] == ["A4", "B1"], res())
    ir("e7"); ok("13: a lista usa o texto novo", "domingo de manhã" in pg.inner_text("#listaAceitos")); pg.fill("#desc_B1_pergunta", "Quem compra no domingo?")
    ir("e6"); op("aceito_B1-sim"); ir("e7"); ok("13: a anotação continua mesmo depois do acordo", pg.input_value("#desc_B1_pergunta") == "Quem compra no domingo?" and "já tem acordo" in pg.inner_text('[data-descobrir="B1"]'))
    op("nasce-nao"); ok("Etapa 7: 'ainda não' mostra os dois caminhos", "também é resultado" in pg.inner_text("#ainda") and pg.locator("#c_novoNome").count() == 0)
    op("nasce-sim"); pg.fill("#c_novoNome", "Só de manhã"); pg.fill("#c_novoDesc", "das 8h às 12h"); pg.fill("#c_aprov_A", "abrir"); pg.fill("#c_novoAlem", "horário menor"); add("extra", "Os vendedores topam a escala"); add("perg", "Quanto custa a escala?")
    pg.fill("#sinal_x1", "faltas"); pg.fill("#desc_A4_como", "perguntar"); ok("Etapa 7 completa", "completo" in bola(pg, "e7"))
    ir("relatorio"); t = pg.inner_text("#relatorio")
    ok("12: o relatório mostra antes e depois", "Clientes: compram no domingo\t" in t.replace("\n", "\t") and "compram no domingo de manhã" in t)
    ok("Relatório: plano novo, pressuposto próprio e dúvidas", all(x in t for x in ["Só de manhã", "Os vendedores topam a escala", "faltas", "Quanto custa a escala?"]))
    ok("Relatório: feito por uma pessoa", "feito por uma pessoa" in t)

    # ---- 15: apagar com aviso ----
    ir("e3"); pg.click('[data-grupo="A"]'); pg.click("#btnVez"); pg.click('[data-apagar="parte 1"]'); m = pg.inner_text("#modalMsg")
    ok("15: apagar parte avisa o que será afetado", "2 pressupostos" in m and "1 ponto de choque" in m and "etapa 6" in m, m); pg.click("#modalCancelar"); ok("15: cancelar não apaga", len(est()["partes"]) == 5)
    pg.click('[data-apagar="parte 1"]'); pg.click("#modalOk"); x = est(); ids = {p["id"] for p in x["pres"]}
    ok("15: apagar limpa todas as ligações", len(x["pres"]) == 4 and all(c["a"] in ids and c["b"] in ids for c in x["choques"]) and all(i["p"] in ids for i in x["incomoda"]) and x["juntas"] == [] and set(x["descobrir"]) <= ids)
    ir("e1"); pg.click('[data-apagar="caminho 1"]'); ok("15: apagar caminho avisa do grupo", "sem caminho marcado" in pg.inner_text("#modalMsg")); pg.click("#modalOk"); ok("15: o grupo fica sem caminho", est()["grupos"][0]["caminho"] == "")
    ir("e2"); pg.click('[data-apagar="grupo B"]'); ok("15: apagar grupo avisa", "2 pressupostos" in pg.inner_text("#modalMsg")); pg.click("#modalOk"); x = est(); ok("15: apagar grupo limpa tudo dele", len(x["grupos"]) == 1 and len(x["partes"]) == 2 and x["choques"] == [])

    # ---- 5, 8 e 11: regras conferidas fora da página ----
    todos = [[("a", i, c, "sim", "") for i in range(1, 5) for c in range(1, 5)]]
    por(estudo(todos)); ok("5: as 16 combinações caem na região certa", res()["regioes"] == conta(todos)["regioes"], res()["regioes"])
    random.seed(8); ruins = []
    for n in range(300):
        gs = [[(random.choice("abcde"), random.randint(0, 4), random.randint(0, 4), random.choice(["", "sim", "sim", "nao"]), random.choice(["", "", "sim", "nao"])) for _ in range(random.randint(1, 12))] for _ in range(random.randint(1, 4))]
        por(estudo(gs)); a, b = res(), conta(gs)
        if any(a[k] != b[k] for k in b): ruins.append(n)
    ok("5, 9 e 11: 300 estudos sorteados batem com a conta de fora", not ruins, ruins)
    d = estudo([[("a", 4, 1, "sim", "") for _ in range(30)], [("a", 4, 1, "sim", "")]]); por(d); ir("e5")
    cx = pg.evaluate("[...document.querySelectorAll('#mapaGrupo [data-ponto] rect')].map(r => [+r.getAttribute('x'), +r.getAttribute('y')])")
    ok("8: 30 na mesma posição, nenhum em cima do outro", len(cx) == 30 and all(abs(a[0] - b[0]) >= 42 or abs(a[1] - b[1]) >= 24 for i, a in enumerate(cx) for b in cx[:i]))
    ok("8: todos dentro do desenho", pg.evaluate("(() => { const s = document.querySelector('#mapaGrupo svg'), v = s.viewBox.baseVal; return [...s.querySelectorAll('[data-ponto]')].every(g => { const b = g.getBBox(); return b.x >= 0 && b.y >= 0 && b.x + b.width <= v.width && b.y + b.height <= v.height; }); })()"))

    # ---- 16: tamanho máximo ----
    random.seed(1); d = estudo([[(str(i % 12), random.randint(1, 4), random.randint(1, 4), "sim", "sim") for i in range(30)] for _ in range(4)])
    for i in range(60): d["choques"].append({"id": f"c{i}", "a": f"p{i % 2}_{i // 2}", "b": f"p{2 + i % 2}_{(i * 7) % 30}", "tipo": ["contra", "mesmo"][i % 2], "obs": ""})
    por(d); ok("16: 4 grupos, 12 partes e 30 pressupostos cada", len(est()["pres"]) == 120 and len(est()["partes"]) == 48); ir("e4"); ok("16: limites avisados", pg.locator("#pres_limite").count() == 1 and pg.locator("#btnAdd_sobre_1").count() == 0)
    tempos = {}
    for p in ["e3", "e4", "e5", "e6", "e7", "relatorio"]: t0 = time.time(); ir(p); pg.wait_for_timeout(1); tempos[p] = round(time.time() - t0, 2)
    ok("16: cada página abre em menos de 2 segundos", max(tempos.values()) < 2, tempos); ir("e6"); t0 = time.time(); op("acao_A1-fica"); ok("16: cada clique responde em menos de 1 segundo", time.time() - t0 < 1, time.time() - t0)
    d["pres"] += [{"id": "extra1", "parte": "q0_1", "texto": "a mais"}]; por(d); ok("16: arquivo acima do limite é cortado", len(est()["pres"]) == 120)

    # ---- exemplo ----
    pg.click("#btnExemplo"); pg.click("#modalOk"); pg.wait_for_timeout(200)
    linhas = re.findall(r"^\| ([AB]\d) \|(.+)\|$", (ARQ.parent / "spec.md").read_text(encoding="utf-8"), re.M); r = res(); certo = len(linhas) == 14
    por_cod = {}
    for g in est()["grupos"]:
        i = 0
        for q in [q for q in est()["partes"] if q["g"] == g["id"]]:
            for p in [p for p in est()["pres"] if p["parte"] == q["id"]]: i += 1; por_cod["AB"[g["id"] == "gB"] + str(i)] = (q["nome"], p)
    for c, resto in linhas:
        parte, texto, imp, cer, reg = [x.strip() for x in resto.split("|")]; q, p = por_cod[c]
        certo = certo and q == parte and (r["regioes"][c] == "fora" if imp == "-" else (p["imp"], p["cer"], r["regioes"][c]) == (IMP[imp], CER[cer], REG[reg]))
    ok("5: o exemplo bate com a tabela da spec", certo, r["regioes"])
    ok("Exemplo: choques, aceitos e o que falta descobrir como na spec", r["choques"] == ["A1-B1-contra", "A2-B3-contra", "A6-B7-mesmo"] and {"A1", "A2", "B1", "B3"} <= set(r["aceitos"]) and r["descobrir"] == ["A5", "B2", "B4", "B5"])
    ok("Exemplo: as 7 etapas completas", all("completo" in bola(pg, f"e{i}") for i in range(1, 8)))
    ir("e6"); ok("21: grupos com letra, choques com traço e palavra", pg.locator("#mapaTodos path[stroke-dasharray]").count() == 1 and "tracejada" in pg.inner_text("#conteudo"))
    t = ""
    for i in range(1, 8): ir(f"e{i}"); t += pg.inner_text("#conteudo")
    ir("relatorio"); rel = pg.inner_text("#relatorio")
    ok("14: sem vencedor, soma ou média calculada", not re.search(r"vencedor(a)? (é|do)|média (de|do|dos|=)|pontuação|nota final", t + rel))
    ok("17: exemplo sem pendências", "Não há pendências" in rel and "undefined" not in rel and "NaN" not in rel)
    ok("23: 'Proposto por' em cada capítulo do método", pg.locator("#relatorio .proposto").count() == 8)
    for i in range(1, 8): ir(f"e{i}"); ok(f"22: etapa {i} com selo e 'Saiba mais'", pg.locator("#conteudo .selo").count() >= 1 and pg.locator("#conteudo details.saiba:not(.explica-mais)").count() >= 1)

    # ---- 17: Word ----
    ir("relatorio")
    with pg.expect_download() as dl: pg.click("#btnWord")
    z = zipfile.ZipFile(dl.value.path()); doc = z.read("word/document.xml").decode()
    ok("17: Word com títulos, 15 tabelas e 4 figuras", 'w:val="Heading1"' in doc and 'w:val="Heading2"' in doc and doc.count("<w:tbl>") == pg.locator("#relatorio table").count() == 15 and len([n for n in z.namelist() if n.startswith("word/media/")]) == 4, (doc.count("<w:tbl>"), z.namelist()))
    ok("17: legendas numeradas em ordem", re.findall(r"^Tabela (\d+):", rel, re.M) == [str(i) for i in range(1, 16)])

    # ---- 18: guarda e arquivo ----
    pg.fill("#f_autor", "Fulano de Tal"); pg.wait_for_timeout(500); antes = est()
    ok("18 e 20: o autor não vai para a guarda automática", "Fulano" not in pg.evaluate("localStorage.getItem('guia-sast-estudo')"))
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    tmp = pathlib.Path(tempfile.mkdtemp()) / "x.sast.json"; dl.value.save_as(tmp); ok("18: arquivo .sast.json", dl.value.suggested_filename.endswith(".sast.json"))
    pg.reload(); ok("18: o estudo volta ao recarregar", est() == antes)
    pg.click("#btnNovo"); pg.click("#modalOk"); ok("18: resetar", est()["pres"] == [] and "vazio" in bola(pg, "e2"))
    pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(400); ok("18: abrir o arquivo devolve tudo", est() == antes); ir("relatorio"); ok("18: o autor volta do arquivo", pg.input_value("#f_autor") == "Fulano de Tal")
    ruim = tmp.with_name("ruim.json"); ruim.write_text('{"formato":"outro"}'); pg.set_input_files("#arquivo", str(ruim)); pg.click("#modalOk"); pg.wait_for_timeout(300)
    ok("18: arquivo de outro programa é recusado", "não foi criado pelo Guia SAST" in pg.inner_text("#modalMsg")); pg.click("#modalOk"); ok("18: e o estudo atual fica", est() == antes)
    x = json.loads(tmp.read_text(encoding="utf-8")); x["pres"][0]["texto"] = '<img src=x onerror="window.furou=1">'; x["partes"][0]["nome"] = "<b>oi</b>"; x["pres"][1]["imp"] = 99; x["grupos"][0]["membros"] = "nada"
    por(x)
    for p in ["e2", "e3", "e4", "e5", "e6", "e7", "relatorio"]: ir(p)
    pg.wait_for_timeout(200); ok("20: texto com código é mostrado como texto", pg.evaluate("window.furou") is None); ok("18: valores inválidos são ignorados", est()["pres"][1]["imp"] == 0 and est()["grupos"][0]["membros"] == [])
    pg.click("#btnApagar"); pg.click("#modalOk"); ok("20: apagar os dados deste navegador", pg.evaluate("localStorage.getItem('guia-sast-estudo')") is None and est()["pres"] == [])

    cel = nav.new_page(viewport={"width": 390, "height": 800}); cel.on("pageerror", lambda e: erros.append(str(e))); cel.goto(ARQ.as_uri()); cel.click("#btnExemplo"); cel.wait_for_timeout(200); larg = []
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: cel.click(f'nav button[data-pagina="{p}"]'); larg.append(cel.evaluate("document.documentElement.scrollWidth"))
    ok("Celular: nenhuma página passa da largura da tela", max(larg) <= 390, larg)
    ok("20: nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
