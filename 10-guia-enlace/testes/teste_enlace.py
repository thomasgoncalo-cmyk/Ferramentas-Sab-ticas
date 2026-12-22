"""Testes automáticos do Guia Enlace Causal (Playwright): critérios de aceite da spec."""
import itertools, json, tempfile, sys, pathlib, random, re, time, zipfile
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

fonte = ARQ.read_text(encoding="utf-8")
ok("23: arquivo sem travessões (os dois caracteres)", "\u2014" not in fonte and "\u2013" not in fonte)
ok("17: arquivo único, sem scripts ou estilos externos", not re.search(r'<script[^>]+src=|<link[^>]+stylesheet', fonte))
ok("17: sem recursos de linguagem posteriores a 2017 (?. e ??)", not re.search(r'[\w)\]]\?\.[a-zA-Z(\[]| \?\? ', fonte))
comum = ARQ.parent.parent / "_comum" / "gerador-word.js"
if comum.exists(): ok("Gerador de Word igual ao de _comum", comum.read_text(encoding="utf-8").strip() in fonte)

def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")
def fid(n): return f"f{n:02d}"
def estudo(n, setas, **mais):
    """setas: (de, para, menos?, demora?)"""
    d = {"formato": "guia-enlace", "versao": 1, "central": fid(1), "fatores": [{"id": fid(i), "num": i, "nome": f"fator número {i}", "faz": "sim"} for i in range(1, n + 1)],
         "setas": [{"id": f"s{k}", "de": fid(s[0]), "para": fid(s[1]), "neg": bool(s[2]), "demora": bool(s[3]) if len(s) > 3 else False} for k, s in enumerate(setas)]}
    d.update(mais); return d

# As mesmas regras da spec, escritas de outro jeito e fora da página
def ciclos_fora(setas):
    mapa = {(s[0], s[1]): s for s in setas}; nos = sorted({x for s in setas for x in s[:2]}); r = {}
    def anda(c):
        for v in nos:
            if (c[-1], v) not in mapa: continue
            if v == c[0]:
                ar = [mapa[a, b] for a, b in zip(c, c[1:] + c[:1])]
                r[">".join(map(fid, c))] = (sum(1 for a in ar if a[2]) % 2 == 0, any(a[3] for a in ar if len(a) > 3))
            elif v > c[0] and v not in c: anda(c + [v])
    for v in nos: anda([v])
    return r
def efeitos_fora(setas, ini, sinal):
    sai = {}
    for s in setas: sai.setdefault(s[0], []).append(s)
    r = {}
    def anda(c, s):
        for x in sai.get(c[-1], []):
            if x[1] in c: continue
            t = -s if x[2] else s; r.setdefault(fid(x[1]), set()).add(t); anda(c + [x[1]], t)
    anda([ini], sinal); return r
def padroes_fora(setas, virtuosos=()):
    mapa = {(s[0], s[1]): s for s in setas}; cs = ciclos_fora(setas); r = set(); N = lambda k: [int(x[1:]) for x in k.split(">")]
    dem = lambda c, i: any(mapa[c[j], c[(j + 1) % len(c)]][3] for j in range(i, len(c)))
    for b, c in itertools.product(cs, cs):
        if b == c or cs[b][0]: continue
        x, y = N(b), N(c); com = set(x) & set(y)
        if cs[c][0]:
            for s in com:
                p, q = x[x.index(s):] + x[:x.index(s)], y[y.index(s):] + y[:y.index(s)]; k = 0
                while k < min(len(p), len(q)) and p[k] == q[k]: k += 1
                if k >= 2 and not set(p[k:]) & set(q[k:]) and dem(q, k - 1) and not dem(p, k - 1): r.add(f"conserto|{b}|{c}")
            if c in virtuosos and len(com) == 1 and cs[b][1]: r.add(f"limite|{c}|{b}")
        elif len(com) == 1 and not cs[b][1] and cs[c][1] and any((i, j) in mapa and mapa[i, j][2] for i in set(x) - com for j in set(y) - com): r.add(f"fardo|{b}|{c}")
    return r

with sync_playwright() as pw:
    nav = pw.chromium.launch(); ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}); pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(ARQ.as_uri())
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    est = lambda: pg.evaluate("JSON.parse(JSON.stringify(ENLACE_TESTE.estado()))")
    ana = lambda: pg.evaluate("ENLACE_TESTE.analise()")
    por = lambda d: pg.evaluate("d => ENLACE_TESTE.por(d)", d)
    aviso = lambda: pg.inner_text("#modalMsg") if pg.is_visible("#modal") else ""
    chaves = lambda: {c["chave"]: (c["reforca"], c["demora"]) for c in ana()["ciclos"]["lista"]}

    # ---- 1 e 22: início, abas livres, estudo em branco ----
    ok("22: início enxuto, textos longos fechados", pg.locator("details[open]").count() == 0 and pg.is_visible("#f_titulo") and pg.is_visible("#btnEmBranco"))
    ok("22: link para todos os guias", "index.html" in pg.get_attribute("#btnTodosGuias", "href"))
    ok("1: começa em branco", est()["fatores"] == [] and all("vazio" in bola(pg, f"e{i}") for i in range(1, 8)))
    for i in range(1, 8):
        ir(f"e{i}"); ok(f"1 e 22: etapa {i} abre vazia, com explicação fechada", "O que é esta etapa?" in pg.inner_text("#conteudo") and pg.locator(f"#mais_e{i}").get_attribute("open") is None)
        t = pg.locator(f"#mais_e{i}").text_content(); ok(f"22: explicação da etapa {i} completa", "Para que serve:" in t and "Como fazer:" in t and "Cuidado:" in t and t.count(": ") >= 4)
    ir("relatorio"); t = pg.inner_text("#relatorio"); ok("15: relatório sai vazio, com pendências", "Pendências por etapa" in t and "undefined" not in t and "NaN" not in t)
    ir("inicio"); t = pg.locator("#cartaoAutores").text_content(); ok("21: autores e textos originais", all(x in t for x in ["STERMAN", "VENNIX", "RICHARDSON", "MEADOWS", "SENGE", "KIM", "SALES"]) and "Jay Forrester" in pg.locator("#faixaAutoria").text_content())

    # ---- etapa 1 ----
    pg.fill("#f_titulo", "Teste"); pg.click("#btnEmBranco"); pg.fill("#c_problema", "Contratar mais gente"); ok("Etapa 1: avisa quando parece solução", pg.locator("#avisoProblema").count() == 1)
    pg.fill("#c_problema", "As filas crescem."); ok("Etapa 1: e o aviso some", pg.locator("#avisoProblema").count() == 0)
    pg.fill("#c_central", "tamanho da fila"); pg.fill("#tent_nova", "mais guichês"); pg.click("#btnAddTent"); pg.fill("#tentd_1", "voltou em um mês")
    pg.fill("#p_atras", "2"); pg.fill("#p_frente", "1"); pg.select_option("#p_unidade", "ano"); pg.fill("#part_novo", "Atendentes"); pg.click("#btnAddPart"); pg.click("#modo_grupo")
    ok("Etapa 1 completa; o fator central vira fator", "completo" in bola(pg, "e1") and est()["fatores"][0]["nome"] == "tamanho da fila" and est()["central"] == est()["fatores"][0]["id"])

    # ---- etapa 2 ----
    ir("e2"); pg.click('[data-forma="oscila"]'); ok("Etapa 2: desenha a linha", pg.locator("#linhaCentral").count() == 1 and pg.locator("#grafico .ponto").count() == 8)
    pg.click("#ajustePontos summary"); pg.evaluate("(() => { const r = document.querySelector('#ponto_3'); r.value = 5; r.dispatchEvent(new Event('input')); })()"); ok("Etapa 2: ajuste ponto a ponto", est()["linha"]["pontos"][2] == 5)
    b = pg.locator('#grafico [data-ponto="5"]').bounding_box(); x, y = b["x"] + b["width"] / 2, b["y"] + b["height"] / 2; antes = est()["linha"]["pontos"][4]
    pg.mouse.move(x, y); pg.mouse.down(); pg.mouse.move(x, y - 40); pg.mouse.up(); ok("Etapa 2: arrastar um ponto", est()["linha"]["pontos"][4] > antes + 5, est()["linha"]["pontos"])
    pg.click('[data-forma="acel"]'); ok("Etapa 2: trocar o desenho pede confirmação", "ajustou" in aviso()); pg.click("#modalOk"); pg.wait_for_timeout(50); ok("Etapa 2: desenho trocado", est()["linha"]["pontos"] is None and est()["linha"]["forma"] == "acel")
    pg.select_option("#s_teme", "sobe2"); pg.select_option("#s_deseja", "desce"); pg.click('[data-fonte="lembranca"]')
    ok("Etapa 2 completa, com as linhas do futuro", "completo" in bola(pg, "e2") and pg.locator("#grafico .linha-teme").count() == 1 and pg.locator("#grafico .linha-deseja").count() == 1); ok("Etapa 2: período no gráfico", "há 2 anos" in pg.locator("#grafico").text_content() and "daqui a 1 ano" in pg.locator("#grafico").text_content())

    # ---- 2 e 3: fatores ----
    ir("e3"); pg.fill("#novos", "1. tempo de espera\n- reclamações\ncansaço da equipe;\n\nreclamações\nfalta de treinamento"); pg.click("#btnAddFatores")
    ok("2: colar em lote limpa números, marcas e repetidos", [f["nome"] for f in est()["fatores"]] == ["tamanho da fila", "tempo de espera", "reclamações", "cansaço da equipe", "falta de treinamento"], est()["fatores"])
    ok("3: aviso de direção no nome", "direção" in pg.inner_text("#avisoFator_5")); pg.fill("#f_5", "treinamento"); ok("3: o aviso some ao corrigir", pg.inner_text("#avisoFator_5") == "")
    av = lambda t: " ".join(pg.evaluate("t => ENLACE_TESTE.avisosNome(t)", t))
    ok("3: avisos nos casos previstos", all(k in av(n) for n, k in [("aumento de custos", "direção"), ("treinar a equipe", "ação"), ("número de pessoas atendidas por dia útil", "palavras"), ("passar dos anos", "tempo não é causa"), ("baixo estoque", "direção")]))
    ok("3: sem aviso em nomes bons", not any(av(n) for n in ["vendas", "lugar na fila", "mulheres atendidas", "tempo de espera", "horas extras", "qualidade percebida"]))
    for n in (2, 3, 4): pg.click(f'[data-faz="{n}-sim"]')
    pg.click('[data-faz="5-nao"]'); ok("7.3: quem não faz diferença sai do desenho, sem ser apagado", pg.locator("#deFora #fator_5").count() == 1 and len(est()["fatores"]) == 5)
    ok("Etapa 3 completa", "completo" in bola(pg, "e3")); ok("7.3: o fator central não pode ficar de fora", pg.locator('[data-faz="1-nao"]').count() == 0)

    # ---- 4 e 5: setas ----
    ir("e4"); ok("4: começa pelo fator central", "tamanho da fila" in pg.inner_text(".foco"))
    pg.select_option("#sefeito_sel", label="2. tempo de espera"); pg.click("#sefeito_mais"); ok("4: mostra as duas leituras antes de criar", "Quanto mais tamanho da fila, mais tempo de espera." in pg.inner_text("#sefeito_previa") and "quanto menos tamanho da fila, menos tempo de espera." in pg.inner_text("#sefeito_previa"))
    pg.click("#sefeito_add"); pg.select_option("#sefeito_sel", label="4. cansaço da equipe"); pg.click("#sefeito_add"); ok("4: sem o sentido, não cria a seta", "aumenta também ou diminui" in aviso() and len(est()["setas"]) == 1); pg.click("#modalOk")
    pg.click("#sefeito_mais"); pg.check("#sefeito_demora"); pg.select_option("#sefeito_certeza", "palpite"); pg.click("#sefeito_add"); s = est()["setas"][1]; ok("4: sentido, demora e certeza guardados", (s["neg"], s["demora"], s["certeza"]) == (False, True, "palpite"))
    ok("4: não oferece seta repetida nem para si mesmo", not any(o.startswith(("1.", "2.", "4.")) for o in pg.locator("#sefeito_sel option").all_inner_texts()))
    pg.fill("#scausa_novo", "chegada de clientes"); pg.click("#scausa_mais"); pg.click("#scausa_add"); ok("4: criar a seta com um fator novo", est()["fatores"][-1]["nome"] == "chegada de clientes" and est()["setas"][-1]["para"] == est()["central"])
    ids = {f["num"]: f["id"] for f in est()["fatores"]}
    pg.select_option("#fecha_de", ids[4]); pg.select_option("#fecha_para", ids[6]); pg.click("#fecha_menos"); pg.click("#fecha_add"); pg.wait_for_timeout(50)
    ok("7.4: consequência que volta para uma causa fecha o ciclo", "1 ciclo" in pg.inner_text("#contaCiclos") and "fechou um ciclo" in pg.inner_text("#avisoLocal") and not ana()["ciclos"]["lista"][0]["reforca"])
    pg.click('[data-sinal="e1-4"]'); pg.wait_for_timeout(30); ok("4: trocar o sinal refaz o tipo do ciclo", ana()["ciclos"]["lista"][0]["reforca"]); pg.click('[data-sinal="e1-4"]')
    pg.click('[data-inverter="e1-2"]'); s = est()["setas"][0]; ok("4: inverter a seta", (s["de"], s["para"]) == (ids[2], ids[1])); pg.click('[data-inverter="c2-1"]'); pg.wait_for_timeout(30)
    ok("4: no arquivo, seta para si mesmo e repetida são ignoradas", pg.evaluate("d => ENLACE_TESTE.validar(d).setas.length", estudo(2, [(1, 1, 0), (1, 2, 0), (1, 2, 1)])) == 1)
    n0 = len(est()["setas"]); pg.select_option("#sefeito_sel", label="3. reclamações"); pg.click("#sefeito_dep"); ok("5: 'depende' abre a ajuda e trava a criação", pg.locator("#sefeito_ajuda").count() == 1 and pg.locator("#sefeito_add").is_disabled())
    pg.fill("#sefeito_meio1", "demora no balcão"); pg.fill("#sefeito_meio2", "gente que desiste"); pg.select_option("#sefeito_sent2", "mais"); pg.click("#sefeito_criar2"); pg.wait_for_timeout(50)
    x = est(); nv = x["setas"][n0:]; nomes = {f["id"]: f["nome"] for f in x["fatores"]}
    ok("5: cria dois caminhos com sentidos opostos", len(nv) == 4 and all(isinstance(l["neg"], bool) for l in nv) and (nv[0]["neg"] != nv[1]["neg"]) != (nv[2]["neg"] != nv[3]["neg"]) and {nomes[l["para"]] for l in nv} == {"demora no balcão", "gente que desiste", "reclamações"}, nv)
    ok("Etapa 4: nenhum fator solto", "completo" in bola(pg, "e4"), bola(pg, "e4"))
    ir("e3"); pg.fill("#f_4", "desgaste da equipe"); ir("e4"); ok("2: mudar o nome de um fator não apaga nada", len(est()["setas"]) == n0 + 4 and len(ana()["ciclos"]["lista"]) >= 1 and "desgaste da equipe" in pg.locator("#mapa").text_content())

    # ---- 6: diagrama ----
    ir("e4"); g = pg.locator(f'#mapa g[data-fator="{ids[2]}"]'); g.scroll_into_view_if_needed(); b = g.bounding_box(); cx, cy = b["x"] + b["width"] / 2, b["y"] + b["height"] / 2; p0 = pg.evaluate("ENLACE_TESTE.posicoes()")[ids[2]]
    pg.mouse.move(cx, cy); pg.mouse.down(); pg.mouse.move(cx + 60, cy + 30); pg.mouse.up(); p1 = est()["posicoes"][ids[2]]; ok("6: arrastar guarda a posição", p1["x"] > p0["x"] + 30 and p1["y"] > p0["y"] + 10, (p0, p1))
    pg.click("#btnArrumar"); pg.click("#modalOk"); pg.wait_for_timeout(50); ok("6: arrumar sozinho refaz o desenho", est()["posicoes"] == {} and pg.evaluate("ENLACE_TESTE.posicoes()")[ids[2]] == p0)
    pg.locator(f'#mapa g[data-fator="{ids[2]}"]').click(); ok("6: clicar num fator destaca", pg.locator("#mapaSel").count() == 1 and pg.locator("#mapa g.no-mapa[opacity]").count() > 0)
    pg.click('[data-mover="direita"]'); ok("6 e 8 da 7.4: mover também por botão", ids[2] in est()["posicoes"])
    def sobrepostas():
        return pg.evaluate("""() => { const p = ENLACE_TESTE.posicoes(), k = Object.keys(p), w = ENLACE_TESTE.larguraCaixa(), h = {}; k.forEach(i => h[i] = ENLACE_TESTE.medir(i)); let n = 0;
          k.forEach((a, i) => k.forEach((b, j) => { if (j > i && Math.abs(p[a].x - p[b].x) < w && p[a].y < p[b].y + h[b] && p[b].y < p[a].y + h[a]) n++; })); return n; }""")
    def sorteia(sem, n, m):
        rd = random.Random(sem); ps = rd.sample([(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if a != b], m); return [(a, b, rd.random() < .45, rd.random() < .3) for a, b in ps]
    tempos = []; ruim = []
    for sem in range(3):
        t0 = time.time(); por(estudo(40, sorteia(sem, 40, 80))); ir("e4"); tempos.append(round(time.time() - t0, 2)); ruim.append(sobrepostas())
    ok("6: 40 fatores e 80 setas, sem caixas sobrepostas", ruim == [0, 0, 0], ruim); ok("6 e 8: o diagrama cheio abre em menos de 3 segundos", max(tempos) < 3, tempos)
    for sem in range(12): por(estudo(4 + sem, sorteia(sem, 4 + sem, 5 + 2 * sem))); ruim.append(sobrepostas())
    ok("6: tamanhos variados, sem caixas sobrepostas", sum(ruim) == 0, ruim)

    # ---- 7, 11 e 12: ciclos, padrões e efeitos conferidos fora da página ----
    difer = {"ciclos": [], "padroes": [], "efeitos": []}; achados = 0
    for sem in range(150):
        n = 4 + sem % 4; st = sorteia(1000 + sem, n, min(n * (n - 1), n + 3)); por(estudo(n, st)); f = ciclos_fora(st); c = chaves()
        if len(f) > 20: continue
        if f != c: difer["ciclos"].append(sem)
        virt = [k for k in f if f[k][0]][:2]
        if virt: por(estudo(n, st, ciclos={k: {"tipo": "virtuoso"} for k in virt}))
        pf = padroes_fora(st, virt); achados += len(pf)
        if pf != {p["chave"] for p in ana()["padroes"]}: difer["padroes"].append(sem)
        e = {x["id"]: ({1} if x["sobe"] else set()) | ({-1} if x["desce"] else set()) for x in pg.evaluate("ENLACE_TESTE.efeitos('f01', -1)")}
        if e != efeitos_fora(st, 1, -1): difer["efeitos"].append(sem)
    ok("7: ciclos e tipos batem em diagramas sorteados", not difer["ciclos"], difer["ciclos"]); ok("11: padrões aparecem quando a regra manda e só então", not difer["padroes"] and achados > 30, (difer["padroes"], achados)); ok("12: efeitos e caminhos opostos batem", not difer["efeitos"], difer["efeitos"])
    por(estudo(3, [(1, 2, 0, 0), (2, 1, 0, 0), (1, 3, 0, 1), (3, 1, 1, 0)], ciclos={"f01>f02": {"tipo": "virtuoso"}})); ok("11: limite ao sucesso", [p["tipo"] for p in ana()["padroes"]] == ["limite"])
    por(estudo(3, [(1, 2, 0, 0), (2, 1, 0, 0), (1, 3, 0, 1), (3, 1, 1, 0)], ciclos={"f01>f02": {"tipo": "vicioso"}})); ok("11: sem ciclo virtuoso, não sugere limite", ana()["padroes"] == [])

    # ---- 8: ciclos demais ----
    todas = [(a, b, 0, 0) for a in range(1, 10) for b in range(1, 10) if a != b]; t0 = time.time(); por(estudo(9, todas)); ir("e5"); t = time.time() - t0
    l = ana()["ciclos"]["lista"]; ok("8: mostra os 20 mais curtos, avisa e não trava", len(l) == 20 and max(len(c["ids"]) for c in l) == 2 and pg.locator("#maisCiclos").count() == 1 and t < 3, (len(l), t))

    # ---- 9, 10 e 14: histórias, nomes, ciclo que some, apagar com aviso ----
    por(estudo(5, [(1, 2, 0, 0), (2, 1, 1, 0), (2, 3, 1, 0), (3, 1, 1, 1), (4, 1, 0, 0)])); ir("e5")
    ok("9: a história segue os sinais", "Quanto mais fator número 1, mais fator número 2. Quanto mais fator número 2, menos fator número 3. Quanto menos fator número 3, mais fator número 1, com demora. A mudança volta aumentada" in pg.inner_text('[data-chave="f01>f02>f03"]'), pg.inner_text('[data-chave="f01>f02>f03"]'))
    pg.click('[data-sentido="1-nao"]'); ok("7.5: 'não faz sentido' traz as setas para corrigir", pg.locator('[data-corrigir="1"] .lig-card').count() == 2); pg.click('[data-sentido="1-sim"]')
    pg.locator("#cn_2").type("Bola de neve"); ok("10: dar nome gera a sigla sem perder o cursor", pg.evaluate("ENLACE_TESTE.ciclos()") == ["R1 Bola de neve"] and pg.input_value("#cn_2") == "Bola de neve"); pg.fill("#cn_1", "Freio"); pg.fill("#meta_1", "nível da gerência"); pg.click('[data-tipo="2-vicioso"]')
    ok("7.5: fatores fora dos ciclos", "fator número 5" in pg.inner_text("#foraCiclos") and "Só enviam setas" in pg.inner_text("#foraCiclos"))
    pg.click('[data-ver-ciclo="2"]'); ok("7.5: ver o ciclo no desenho", "R1 Bola de neve" in pg.inner_text("#mapaDestaque") and pg.locator("#mapa g.seta-mapa[opacity]").count() == 2); pg.click('[data-roda="2"] summary'); pg.wait_for_timeout(80); ok("7.5: o ciclo sozinho, em roda", pg.locator('[data-roda="2"] g.no-mapa').count() == 3)
    ir("e4"); pg.select_option("#foco_sel", "f03"); pg.click('[data-remover-seta="e3-1"]'); ok("14: apagar seta de ciclo com nome avisa", "R1 Bola de neve" in aviso() and "etapa 5" in aviso(), aviso()); pg.click("#modalCancelar"); ok("14: cancelar não apaga", len(est()["setas"]) == 5)
    pg.click('[data-remover-seta="e3-1"]'); pg.click("#modalOk"); pg.wait_for_timeout(50); ir("e5"); ok("10: avisa que o ciclo deixou de existir, e guarda o que foi escrito", "Bola de neve" in pg.inner_text('[data-perdido="1"]') and est()["ciclos"]["f01>f02>f03"]["tipo"] == "vicioso")
    ir("e4"); pg.select_option("#foco_sel", "f03"); pg.select_option("#sefeito_sel", "f01"); pg.click("#sefeito_menos"); pg.click("#sefeito_add"); pg.wait_for_timeout(50); ir("e5"); ok("10: se o ciclo volta, o nome volta", "R1 Bola de neve" in pg.evaluate("ENLACE_TESTE.ciclos()") and pg.locator("[data-perdido]").count() == 0)
    ir("e3"); pg.click('[data-remover-fator="2"]'); ok("14: apagar fator avisa setas e ciclos", "3 setas" in aviso() and "Freio" in aviso() and "Bola de neve" in aviso(), aviso()); pg.click("#modalOk"); pg.wait_for_timeout(50); ok("14: apagar limpa as setas do fator", len(est()["setas"]) == 2 and len(est()["fatores"]) == 4)

    # ---- 12: ações ----
    st = [(1, 2, 0, 1), (1, 3, 1, 0), (2, 4, 0, 0), (3, 4, 0, 0)]; por(estudo(4, st)); ir("e7"); pg.fill("#a_nova", "mexer"); pg.click("#btnAddAcao")
    pg.select_option("#a_alvo_1", "f:f01"); pg.click('[data-mudanca="1-aumentar"]'); t = pg.inner_text('[data-efeitos="1"]')
    ok("12: lista caminhos, demora e sentidos opostos", "2. fator número 2: pode aumentar, com demora" in t and "3. fator número 3: pode diminuir (1 → 3)" in t and "pode aumentar por um lado e diminuir por outro" in t, t); ok("7.7: pergunta se piora antes só quando há demora", pg.locator('[data-piora="1-sim"]').count() == 1)
    def partida(alvo, m):
        pg.select_option("#a_alvo_1", alvo); pg.click(f'[data-mudanca="1-{m}"]'); return pg.locator('[data-efeitos="1"] li').first.inner_text()
    ok("12: mexer numa seta de mais e numa de menos", all(e in partida("s:" + a, m) for a, m, e in [("f01>f02", "aumentar", "2. fator número 2: pode aumentar"), ("f01>f02", "cortar", "pode diminuir"), ("f01>f03", "aumentar", "3. fator número 3: pode diminuir"), ("f01>f03", "cortar", "pode aumentar")]))
    ok("7.7: sem demora no caminho, não pergunta", pg.locator('[data-piora="1-sim"]').count() == 0)
    pg.select_option("#a_alvo_1", "nova"); pg.select_option("#a_de_1", "f04"); pg.select_option("#a_para_1", "f01"); pg.click('[data-novaseta="1-menos"]'); ok("7.7: criar uma ligação nova", "1. fator número 1: pode diminuir" in pg.inner_text('[data-efeitos="1"]'))
    pg.click("#a_esc_1"); pg.click('[data-confere="1-alivia"]'); ok("7.7: conferência final", "Combine também" in pg.inner_text('[data-combinado="1"]'))

    # ---- etapa 6: linha e ciclos ----
    por(estudo(3, [(1, 2, 0, 0), (2, 1, 0, 0)], linha={"forma": "oscila"})); ir("e6"); ok("7.6: avisa que pode faltar um ciclo", pg.locator("#faltaCiclo").count() == 1 and "não existe no diagrama" in pg.inner_text("#conteudo"))
    pg.click("#btnComeco"); ok("7.6: começo sugerido", pg.input_value("#c_explicacao").startswith("O fator “fator número 1” sobe e desce porque")); ok("7.6: sem padrão, diz que é comum", pg.locator("#semPadroes").count() == 1)

    # ---- limites ----
    por(estudo(38, [])); ir("e3"); ok("7.3: avisa a partir de 20 fatores", pg.locator("#avisoMuitos").count() == 1); pg.fill("#novos", "aaa\nbbb\nccc\nddd"); pg.click("#btnAddFatores"); ok("2: limite de 40 fatores avisado", "2 ficaram de fora" in aviso() and len(est()["fatores"]) == 40, aviso()); pg.click("#modalOk")
    ok("2: arquivo acima dos limites é cortado", pg.evaluate("d => { const e = ENLACE_TESTE.validar(d); return [e.fatores.length, e.setas.length]; }", estudo(45, sorteia(5, 40, 95))) == [40, 80])

    # ---- exemplo ----
    pg.click("#btnExemplo"); pg.click("#modalOk"); pg.wait_for_timeout(200); spec = (ARQ.parent / "spec.md").read_text(encoding="utf-8")
    esp = {f"{a} {b}": c for a, b, c in re.findall(r"^\| ([RB]\d) \| (.+?) \| ([\d, ]+?)(?: \(demora\))? \|$", spec, re.M)}
    cs = {c["chave"]: c["ids"] for c in ana()["ciclos"]["lista"]}; nomes = pg.evaluate("ENLACE_TESTE.ciclos()"); x = est()
    tem = {f'{n}': None for n in nomes}; por_nome = {d["nome"]: k for k, d in x["ciclos"].items()}
    ok("7: o exemplo tem os 7 ciclos da spec, com nome, tipo e caminho", len(esp) == len(cs) == 7 and set(esp) == set(tem) and all([int(i[1:]) for i in por_nome[n[3:]].split(">")] == [int(v) for v in c.split(",")][:-1] for n, c in esp.items()), (esp, nomes))
    pd = [p["tipo"] for p in ana()["padroes"]]; ok("11: o exemplo tem os padrões da spec, todos respondidos", sorted(pd) == ["conserto"] * 4 + ["fardo"] and set(x["padroes"]) == {p["chave"] for p in ana()["padroes"]} and sorted(v["resp"] for v in x["padroes"].values()) == ["nao", "nao", "sim", "sim", "sim"])
    ok("Exemplo: as 7 etapas completas", all("completo" in bola(pg, f"e{i}") for i in range(1, 8)))
    ir("e6"); pg.click('[data-resp="1-nao"]'); ok("11: a resposta do usuário é respeitada", est()["padroes"][ana()["padroes"][0]["chave"]]["resp"] == "nao"); pg.click('[data-resp="1-sim"]'); pg.click('[data-ver-padrao="5"]'); ok("7.6: ver o padrão no desenho", "Transferir o fardo" in pg.inner_text("#mapaDestaque"))
    t = ""
    for i in range(1, 8): ir(f"e{i}"); t += pg.inner_text("#conteudo"); ok(f"20: etapa {i} com selo e 'Saiba mais'", pg.locator("#conteudo .selo").count() >= 1 and pg.locator("#conteudo details.saiba:not(.explica-mais)").count() >= 1)
    ok("19: sinal, demora e tipo por símbolo ou palavra", pg.locator("#mapa .emblema circle[stroke-dasharray]").count() == 3 and pg.locator("#mapa text", has_text="demora").count() >= 5)
    ir("relatorio"); rel = pg.inner_text("#relatorio")
    ok("13: sem nota ou previsão; diz que é hipótese", not re.search(r"pontuação|nota final|probabilidade|\d+ ?%", t + rel) and "O diagrama é uma hipótese" in rel and "não prova" in t)
    ok("15: exemplo sem pendências", "Não há pendências" in rel and "undefined" not in rel and "NaN" not in rel and "cor do uniforme" in rel)
    ok("21: 'Proposto por' em cada capítulo do método", pg.locator("#relatorio .proposto").count() == 8)

    # ---- 15: Word ----
    with pg.expect_download() as dl: pg.click("#btnWord")
    z = zipfile.ZipFile(dl.value.path()); doc = z.read("word/document.xml").decode(); figs = len([n for n in z.namelist() if n.startswith("word/media/")])
    ok("15: Word com títulos, 11 tabelas e 10 figuras", 'w:val="Heading1"' in doc and 'w:val="Heading2"' in doc and doc.count("<w:tbl>") == pg.locator("#relatorio table").count() == 11 and figs == 10, (doc.count("<w:tbl>"), figs))
    ok("15: legendas numeradas em ordem", re.findall(r"^Tabela (\d+):", rel, re.M) == [str(i) for i in range(1, 12)] and re.findall(r"^Figura (\d+):", rel, re.M) == [str(i) for i in range(1, 11)])

    # ---- 16 e 18: guarda e arquivo ----
    pg.fill("#f_autor", "Fulano de Tal"); pg.wait_for_timeout(500); antes = est(); ok("16 e 18: o autor não vai para a guarda automática", "Fulano" not in pg.evaluate("localStorage.getItem('guia-enlace-estudo')"))
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    tmp = pathlib.Path(tempfile.mkdtemp()) / "x.enlace.json"; dl.value.save_as(tmp); ok("16: arquivo .enlace.json", dl.value.suggested_filename.endswith(".enlace.json"))
    pg.reload(); ok("16: o estudo volta ao recarregar", est() == antes)
    pg.click("#btnNovo"); pg.click("#modalOk"); pg.wait_for_timeout(50); ok("16: resetar", est()["fatores"] == [] and "vazio" in bola(pg, "e2"))
    pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(400); ok("16: abrir o arquivo devolve tudo", est() == antes); ir("relatorio"); ok("16: o autor volta do arquivo", pg.input_value("#f_autor") == "Fulano de Tal")
    ruim = tmp.with_name("ruim.json"); ruim.write_text('{"formato":"outro"}'); pg.set_input_files("#arquivo", str(ruim)); pg.click("#modalOk"); pg.wait_for_timeout(300)
    ok("16: arquivo de outro programa é recusado", "não foi criado pelo Guia Enlace Causal" in aviso()); pg.click("#modalOk"); ok("16: e o estudo atual fica", est() == antes)
    x = json.loads(tmp.read_text(encoding="utf-8")); mal = '<img src=x onerror="window.furou=1">'; x["fatores"][0]["nome"] = mal; x["ciclos"]["f01>f04"]["nome"] = mal; x["acoes"][0]["texto"] = mal; x["linha"]["teme"] = "xx"; x["setas"][0]["certeza"] = 9; x["tentativas"] = "nada"; por(x)
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: ir(p)
    pg.wait_for_timeout(200); ok("18: texto com código é mostrado como texto", pg.evaluate("window.furou") is None); ok("16: valores inválidos são ignorados", est()["linha"]["teme"] == "" and est()["setas"][0]["certeza"] == "" and est()["tentativas"] == [])
    pg.click("#btnApagar"); pg.click("#modalOk"); pg.wait_for_timeout(50); ok("18: apagar os dados deste navegador", pg.evaluate("localStorage.getItem('guia-enlace-estudo')") is None and est()["fatores"] == [])

    cel = nav.new_page(viewport={"width": 390, "height": 800}); cel.on("pageerror", lambda e: erros.append(str(e))); cel.goto(ARQ.as_uri()); cel.click("#btnExemplo"); cel.wait_for_timeout(200); larg = []
    for p in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: cel.click(f'nav button[data-pagina="{p}"]'); larg.append(cel.evaluate("document.documentElement.scrollWidth"))
    ok("Celular: nenhuma página passa da largura da tela", max(larg) <= 390, larg)
    ok("18: nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros[:3])
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
