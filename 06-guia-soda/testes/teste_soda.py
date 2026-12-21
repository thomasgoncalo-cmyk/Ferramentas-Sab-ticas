"""Testes automáticos do Guia SODA (Playwright): critérios de aceite da spec."""
import json, tempfile, sys, pathlib, re, time, zipfile
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
URL = ARQ.as_uri()
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

# ---- 23 e 16: arquivo ----
fonte = ARQ.read_text(encoding="utf-8")
ok("23: arquivo sem travessões (os dois caracteres)", "\u2014" not in fonte and "\u2013" not in fonte)
ok("16: arquivo único, sem scripts ou estilos externos", not re.search(r'<script[^>]+src=|<link[^>]+stylesheet', fonte))
ok("16: sem recursos de linguagem posteriores a 2017 (?. e ??)", not re.search(r'[\w)\]]\?\.[a-zA-Z(\[]| \?\? ', fonte))
comum = (ARQ.parent.parent / "_comum" / "gerador-word.js")
if comum.exists():
    ok("Gerador de Word igual ao de _comum", comum.read_text(encoding="utf-8").strip() in fonte)

def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")

def mapa(ideias, setas):
    """Mapa pequeno para conferir à mão. ideias: "A B:objetivo C:evitar D:opcao"; setas: "A>B B-C" ("-" é negativa)."""
    ids = []
    for n, x in enumerate(ideias.split(), 1):
        nome, _, papel = x.partition(":")
        ids.append({"id": nome, "num": n, "texto": "ideia " + nome, "papel": "objetivo" if papel == "evitar" else papel, "evitar": papel == "evitar"})
    ls = [{"id": f"l{k}", "de": s[0], "para": s[2], "neg": s[1] == "-"} for k, s in enumerate(setas.split())]
    return {"formato": "guia-soda", "versao": 1, "ideias": ids, "ligacoes": ls}

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True)
    pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(URL)
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    est = lambda: pg.evaluate("JSON.parse(JSON.stringify(SODA_TESTE.estado()))")
    ana = lambda: pg.evaluate("JSON.parse(JSON.stringify(SODA_TESTE.analise()))")
    def por(d): pg.evaluate("d => SODA_TESTE.por(d)", d)
    lig = lambda: sorted((l["de"], l["para"], l["neg"]) for l in est()["ligacoes"])

    # ---- 22 e 21: tela inicial ----
    ok("22: Início com os blocos extras fechados", pg.evaluate("[...document.querySelectorAll('#conteudo details')].every(d => !d.open)") and pg.locator("#conteudo details.recolhe").count() == 4)
    ok("22: boas-vindas, título e Começar", pg.inner_text("#cartaoComecar h2") == "Bem-vindo ao Guia SODA" and pg.locator("#f_titulo").count() == 1 and "Começar" in pg.inner_text("#btnEmBranco"))
    ok("22: cabeçalho sem frase de efeito", pg.locator("header p").count() == 0)
    ok("1: estudo novo em branco", est()["ideias"] == [] and est()["questao"] == "")
    pg.click("#cartaoAutores summary"); aut = pg.inner_text("#cartaoAutores")
    ok("21: texto-base e demais obras", "Strategic options development and analysis" in pg.inner_text("#livroBase") and all(x in aut for x in ["KELLY", "CROPPER", "Analyzing cognitive maps", "Making strategy"]))
    ok("21: DOI dos artigos", all(pg.locator(f'#cartaoAutores a[href="https://doi.org/{d}"]').count() == 1 for d in ["10.1016/S0377-2217(03)00431-4", "10.1016/0377-2217(88)90002-1", "10.1007/978-1-4471-7472-1_4"]))
    pg.click("#sobreSODA summary")
    ok("21: faixa de autoria e figura", "Colin Eden" in pg.inner_text("#faixaAutoria") and pg.locator("#figSoda svg").count() == 1)

    # ---- 1, 20 e 22: etapas livres ----
    for i in range(1, 8):
        ir(f"e{i}"); txt = pg.evaluate(f"document.querySelector('#mais_e{i}').textContent")
        ok(f"1 e 22: etapa {i} abre vazia, com a caixa curta e a explicação fechada",
           "O que é esta etapa?" in pg.inner_text(".explica") and not pg.evaluate(f"document.querySelector('#mais_e{i}').open") and all(x in txt for x in ["Para que serve:", "Como fazer:", "Cuidado:"]))
    ir("relatorio"); t = pg.inner_text("#relatorio")
    ok("14: relatório vazio sai e lista as pendências", "Pendências por etapa" in t and "Pelo menos 5 ideias anotadas" in t and "undefined" not in t)
    with pg.expect_download() as dl0: pg.click("#btnWord")
    ok("14: Word do estudo vazio", zipfile.ZipFile(dl0.value.path()).testzip() is None)

    # ---- etapa 1 ----
    ir("e1")
    pg.fill("#c_questao", "Precisamos de um sistema novo")
    ok("Etapa 1: avisa quando a questão parece solução", pg.locator("#avisoQuestao").count() == 1)
    pg.fill("#c_questao", "Os alunos chegam atrasados à aula")
    ok("Etapa 1: o aviso some", pg.locator("#avisoQuestao").count() == 0)
    for x in ["Alunos", "Professores"]: pg.fill("#part_novo", x); pg.click("#btnAddPart")
    pg.click("#col_reuniao")
    ok("Etapa 1 completa", "completo" in bola(pg, "e1"))

    # ---- 2: ideias ----
    ir("e2")
    pg.fill("#novas", "ônibus atrasa ... ônibus no horário\n\n- aluno chega atrasado\n3. perder o começo da aula ... ouvir a explicação")
    pg.click("#btnAddIdeias")
    pg.click('[data-fala="2"]'); pg.fill("#novas", "repetir a explicação\naluno falta quando vai atrasar"); pg.click("#btnAddIdeias")
    e = est()
    ok("2: colar várias linhas cria uma ideia por linha, com número e contraste", [(o["num"], o["texto"], o["contraste"]) for o in e["ideias"]][:3] ==
       [(1, "ônibus atrasa", "ônibus no horário"), (2, "aluno chega atrasado", ""), (3, "perder o começo da aula", "ouvir a explicação")], e["ideias"][:3])
    ok("2: guarda quem disse", e["ideias"][0]["donos"] == [e["participantes"][0]["id"]] and e["ideias"][4]["donos"] == [e["participantes"][1]["id"]])
    pg.fill("#i_con_2", "aluno chega na hora"); ok("2: editar", est()["ideias"][1]["contraste"] == "aluno chega na hora")
    pg.click('[data-dono="2-2"]'); ok("2: marcar outro dono", len(est()["ideias"][1]["donos"]) == 2)
    pg.fill("#i_txt_4", "precisamos repetir a explicação porque muita gente perdeu o começo da aula e ficou sem entender nada")
    av = pg.inner_text("#avisoIdeia_4"); ok("2: avisos de frase longa, causa junto e 'precisamos'", "palavras" in av and "causa e um efeito" in av and "Experimente" in av, av)
    pg.fill("#i_txt_4", "repetir a explicação"); ok("2: o aviso some", pg.inner_text("#avisoIdeia_4") == "")
    pg.fill("#novas", "ideia sem uso"); pg.click("#btnAddIdeias"); pg.click('[data-remover-ideia="6"]')
    ok("13: apagar pede confirmação", pg.is_visible("#modal")); pg.click("#modalCancelar"); ok("13: cancelar mantém", len(est()["ideias"]) == 6)
    pg.click('[data-remover-ideia="6"]'); pg.click("#modalOk"); ok("2: apagar", len(est()["ideias"]) == 5)

    # ---- 3 e 4: escada e ligações ----
    I = {o["num"]: o["id"] for o in est()["ideias"]}
    ir("e3"); pg.select_option("#escada_sel", I[2])
    pg.select_option("#esc_sobe", I[3]); ok("3: prévia da frase", "“aluno chega atrasado” pode levar a “perder o começo da aula”" in pg.inner_text("#esc_previa_sobe")); pg.click("#esc_add_sobe")
    pg.select_option("#esc_desce", I[1]); pg.click("#esc_add_desce")
    pg.fill("#esc_nova_desce", "mudar o horário do ônibus ... horário atual"); pg.click("#esc_neg_desce")
    ok("4: prévia da negativa usa o contraste", "“aluno chega na hora” (em vez de" in pg.inner_text("#esc_previa_desce")); pg.click("#esc_add_desce")
    I = {o["num"]: o["id"] for o in est()["ideias"]}
    ok("3: escada cria ligações para cima, para baixo e com ideia nova", lig() == sorted([(I[2], I[3], False), (I[1], I[2], False), (I[7], I[2], True)]) and est()["ideias"][-1]["contraste"] == "horário atual", lig())
    ok("4: a própria ideia e as já ligadas não aparecem para escolher", I[2] not in pg.evaluate("[...document.querySelector('#esc_sobe').options].map(o=>o.value)") and I[3] not in pg.evaluate("[...document.querySelector('#esc_sobe').options].map(o=>o.value)"))
    pg.evaluate("([a,b]) => { novaLigacao(a,b,false); }", [I[2], I[3]]); ok("4: recusa ligação repetida", "já existe" in pg.inner_text("#modalMsg")); pg.click("#modalOk")
    pg.evaluate("a => { novaLigacao(a,a,false); }", I[2]); ok("4: recusa ligar a ideia a ela mesma", "ela mesma" in pg.inner_text("#modalMsg")); pg.click("#modalOk")
    pg.click('[data-inverter="e2-3"]'); ok("4: inverter", (I[3], I[2], False) in lig()); pg.click('[data-inverter="e3-2"]')
    pg.click('[data-sinal="e2-3"]'); ok("4: trocar o sentido", (I[2], I[3], True) in lig()); pg.click('[data-sinal="e2-3"]')
    pg.select_option("#escada_sel", I[1]); pg.select_option("#esc_sobe", I[3]); pg.click("#esc_add_sobe")
    ok("3: pergunta quando a seta só resume um caminho", "1 → 2 → 3" in pg.inner_text("#modalMsg")); pg.click("#modalCancelar"); pg.wait_for_timeout(50); ok("3: 'só resume' não cria", len(lig()) == 3)
    pg.select_option("#escada_sel", I[3]); pg.select_option("#esc_sobe", I[5]); pg.click("#esc_add_sobe"); pg.wait_for_timeout(50)
    pg.select_option("#escada_sel", I[4]); pg.select_option("#esc_desce", I[3]); pg.click("#esc_add_desce"); pg.wait_for_timeout(50)
    ok("Etapa 3 completa", "completo" in bola(pg, "e3"), lig())
    pg.evaluate("document.querySelector('#listaLig').open = true"); ok("4: lista com a frase de cada ligação", pg.locator("#listaLig .lig-card").count() == 5)

    # ---- 5: mapa ----
    pos = pg.evaluate("SODA_TESTE.posicoes()")
    ok("5: setas para cima sem círculo", all(pos[a]["y"] > pos[b]["y"] for a, b, _ in lig()))
    no = pg.locator(f'#mapa g[data-ideia="{I[2]}"]'); no.scroll_into_view_if_needed(); bx = no.bounding_box()
    pg.mouse.move(bx["x"] + 40, bx["y"] + 20); pg.mouse.down(); pg.mouse.move(bx["x"] + 100, bx["y"] + 50, steps=5); pg.mouse.up()
    p2 = pg.evaluate("SODA_TESTE.posicoes()"); ok("5: arrastar muda a posição e guarda", abs(p2[I[2]]["x"] - pos[I[2]]["x"]) > 20 and I[2] in est()["posicoes"])
    pg.reload(); ok("5 e 15: a guarda automática mantém tudo", abs(pg.evaluate("SODA_TESTE.posicoes()")[I[2]]["x"] - p2[I[2]]["x"]) < 1 and len(est()["ligacoes"]) == 5)
    ir("e3"); pg.click("#btnArrumar"); pg.click("#modalOk"); pg.wait_for_timeout(50); ok("5: arrumar sozinho volta ao desenho automático", est()["posicoes"] == {} and pg.evaluate("SODA_TESTE.posicoes()") == pos)
    pg.locator(f'#mapa g[data-ideia="{I[2]}"]').click(); ok("5: clicar mostra o que está ligado", "Recebe de: 1, 7 (ao contrário)" in pg.inner_text("#mapaSel"), pg.inner_text("#mapaSel"))
    pg.click('[data-mover="direita"]'); ok("5: mover sem mouse", abs(est()["posicoes"][I[2]]["x"] - pos[I[2]]["x"] - 40) < 1); pg.click("#btnLimpar")

    # ---- 6, 7, 8 e 9: etapa 4 e 5 ----
    ir("e4"); pg.click('[data-filtro="2"]')
    vis = sorted(pg.evaluate("[...document.querySelectorAll('#mapa g.no-mapa')].map(g=>+g.getAttribute('data-num'))")); quem = est()["participantes"][1]["id"]
    ok("6: filtro mostra só as ideias da pessoa", vis == sorted(o["num"] for o in est()["ideias"] if quem in o["donos"]), vis)
    pg.click('[data-filtro="0"]')
    antes, ladoA = lig(), est()["ideias"]
    pg.select_option("#jun_a", I[2]); pg.select_option("#jun_b", I[5]); pg.click("#jun_fica_1"); e = est()
    ok("7: juntar mantém ligações e a frase guardada", (I[3], I[2], False) in lig() and not any(I[5] in l for l in lig()) and "aluno falta quando vai atrasar" in pg.inner_text("#juntadas"))
    ir("e2"); ir("e4"); pg.click('[data-desfazer="2"]')
    ok("7: desfazer volta tudo", lig() == antes and est()["ideias"] == ladoA)
    ir("e2"); pg.fill("#novas", "falta de sombra no ponto\nchuva forte"); pg.click("#btnAddIdeias"); ir("e4")
    ok("8: ideias soltas apontadas", pg.locator("[data-ilha]").count() == 2 and "completo" not in bola(pg, "e4"))
    pg.check("#sep_1"); ok("8: marcar como solta de propósito", len(est()["separadas"]) == 1)
    pg.fill("#tema_novo", "Transporte"); pg.click("#btnAddTema"); pg.select_option("#tema_de_1", label="T1: Transporte"); ok("9: tema da ideia", est()["ideias"][0]["tema"] == est()["temas"][0]["id"])
    pg.click('[data-remover-tema="1"]'); ok("13: apagar tema usado avisa", "1 ideia(s)" in pg.inner_text("#modalMsg")); pg.click("#modalOk"); pg.wait_for_timeout(50); ok("13: a ideia fica sem tema", est()["ideias"][0]["tema"] == "")
    ir("e5"); n = pg.locator("[data-sug]").count(); pg.click('[data-recusar="1"]'); pg.click('[data-aceitar="4"]')
    ok("9: aceitar e recusar sugestões", n >= 3 and pg.locator("[data-sug]").count() == n - 2 and est()["ideias"][3]["papel"] == "objetivo")
    pg.select_option("#papel_7", "opcao"); pg.select_option("#evitar_4", "1"); ok("9: papel escolhido e objetivo a evitar", est()["ideias"][3]["evitar"] and "1 opção" in pg.inner_text("#contaPapeis"))

    # ---- 12 e 13: acordo ----
    ir("e7"); pg.check("#acao_7"); pg.click('[data-apoio="7-1-sim"]'); pg.click('[data-apoio="7-2-nao"]'); pg.fill("#motivo_7_2", "Muda o horário da escola")
    pg.fill("#passo_7", "Falar com a empresa"); pg.fill("#resp_7", "Direção"); pg.fill("#prazo_7", "abril")
    ac = list(est()["acordo"].values())[0]; ok("12: registra o apoio e o motivo por participante", sorted(ac["apoio"].values()) == ["nao", "sim"] and "Muda o horário da escola" in ac["motivos"].values() and ac["resp"] == "Direção")
    ok("12: sem soma nem nota", not re.search(r"(total|soma|média|pontos)\s*:?\s*\d", pg.inner_text("#conteudo"), re.I))
    ir("e2"); pg.click('[data-remover-ideia="7"]'); m = pg.inner_text("#modalMsg"); ok("13: apagar ideia usada lista os efeitos", all(x in m for x in ["ligação", "papel", "combinado"]), m); pg.click("#modalCancelar")
    ir("e1"); pg.click('[data-remover-part="2"]'); m = pg.inner_text("#modalMsg"); ok("13: apagar participante lista os efeitos", "etapa 2" in m and "etapa 7" in m, m); pg.click("#modalCancelar")
    ir("e5"); pg.select_option("#papel_7", ""); ok("13: tirar o papel de opção do acordo avisa", "acordo" in pg.inner_text("#modalMsg")); pg.click("#modalCancelar"); pg.wait_for_timeout(50); ok("13: cancelar mantém o papel", pg.input_value("#papel_7") == "opcao")

    # ---- 10: contas conferidas à mão ----
    por(mapa("A B C D", "A>B B>C C>D")); a = ana()
    ok("10: domínio na linha A>B>C>D: 1, 2, 2, 1", [a["dominio"][k] for k in "ABCD"] == [1, 2, 2, 1])
    ok("10: centralidade na linha: A = 1 + 1/2 + 1/3; B = 2 + 1/2", abs(a["central"]["A"] - 11/6) < 1e-9 and abs(a["central"]["B"] - 2.5) < 1e-9, a["central"])
    por(mapa("X A B C D E F G H I J K L", "A>X B>X X>C A>D B>E C>F C>G D>H E>I F>J")); a = ana()   # vizinhas: 3; a dois passos: 4 (peso 1/2); a três: 3 (peso 1/3)
    ok("10: domínio ampliado 3 + 4/2 + 3/3 = 6", a["dominio"]["X"] == 3 and abs(a["central"]["X"] - 6) < 1e-9, a["central"]["X"])
    ok("10: ideias soltas têm zero", a["central"]["K"] == 0 and len(a["ilhas"]) == 3, a["ilhas"])
    por(mapa("A B C", "A>B B>C C>A A>C")); a = ana(); c = a["circulos"]["lista"]
    ok("10: dois círculos (A C e A B C), do mais curto ao mais longo", [len(x["ids"]) for x in c] == [2, 3], c)
    ok("10: centralidade conta cada ideia uma vez, mesmo em círculo", a["central"] == {"A": 2, "B": 2, "C": 2} and a["dominio"]["A"] == 3)
    for setas, neg, ref in [("A>B B>C C>A", 0, True), ("A-B B>C C>A", 1, False), ("A-B B-C C>A", 2, True), ("A-B B-C C-A", 3, False)]:
        por(mapa("A B C", setas)); x = ana()["circulos"]["lista"][0]; ok(f"10: círculo com {neg} seta(s) negativa(s) {'se reforça' if ref else 'se controla'}", x["negativas"] == neg and x["reforca"] is ref)
    def efeito(ids, setas):
        por(mapa(ids, setas)); a = ana(); return {k: [(e["id"], bool(e["ajuda"]), bool(e["atrapalha"])) for e in v] for k, v in a["efeitos"].items()}, a
    f, a = efeito("O:opcao M G:objetivo", "O>M M>G"); ok("10: caminho positivo ajuda", f["O"] == [("G", True, False)] and a["dilemas"] == [])
    f, a = efeito("O:opcao M G:objetivo", "O-M M>G"); ok("10: uma negativa atrapalha, e o objetivo fica sem ação", f["O"] == [("G", False, True)] and a["semAcao"] == [{"id": "G", "soAtrapalhado": True}], a["semAcao"])
    f, a = efeito("O:opcao M G:objetivo", "O-M M-G"); ok("10: duas negativas ajudam", f["O"] == [("G", True, False)] and a["semAcao"] == [])
    f, a = efeito("O:opcao M G:evitar", "O>M M>G"); ok("10: chegar a objetivo a evitar atrapalha", f["O"] == [("G", False, True)])
    f, a = efeito("O:opcao M G:evitar", "O-M M>G"); ok("10: afastar do objetivo a evitar ajuda", f["O"] == [("G", True, False)])
    f, a = efeito("O:opcao M N G:objetivo", "O>M M>G O-N N>G"); ok("10: dois caminhos opostos ao mesmo objetivo formam dilema", f["O"] == [("G", True, True)] and a["dilemas"] == ["O"])
    f, a = efeito("O:opcao G:objetivo H:objetivo", "O>G O-H"); ok("10: ajudar um objetivo e atrapalhar outro forma dilema", a["dilemas"] == ["O"])
    f, a = efeito("O:opcao A B G:objetivo", "O>A A>B B-A A>G"); ok("10: caminhos simples não dão a volta no círculo negativo", f["O"] == [("G", True, False)], f)
    f, a = efeito("P:opcao O:opcao G:objetivo H:objetivo", "P>G O>G O>H"); ok("10: a opção mais potente vem primeiro", a["potentes"] == ["O", "P"], a["potentes"])
    f, a = efeito("O:opcao G:objetivo H:objetivo", "O>G"); ok("10: objetivo sem nenhuma ação", a["semAcao"] == [{"id": "H", "soAtrapalhado": False}])

    # ---- 11: mapa grande ----
    import random; random.seed(7)
    ids = [{"id": f"i{k}", "num": k + 1, "texto": f"ideia número {k + 1} com algumas palavras", "contraste": "o contrário dela", "papel": "objetivo" if k < 6 else "opcao" if k > 169 else ""} for k in range(200)]
    pares = {(b, a) for b in range(1, 200) for a in [random.randrange(max(0, b - 25), b)]}
    while len(pares) < 300: a, b = random.sample(range(200), 2); pares.add((a, b)) if abs(a - b) < 40 else None
    g = {"formato": "guia-soda", "versao": 1, "ideias": ids, "ligacoes": [{"id": f"l{k}", "de": f"i{a}", "para": f"i{b}", "neg": k % 5 == 0} for k, (a, b) in enumerate(sorted(pares))]}
    ir("inicio"); por(g); tempos = {}
    for x in ["e2", "e3", "e4", "e5", "e6", "e7", "relatorio"]: t0 = time.time(); ir(x); pg.evaluate("document.body.offsetHeight"); tempos[x] = round(time.time() - t0, 2)
    ok("11: 200 ideias e 300 ligações, cada tela em menos de 5 s", max(tempos.values()) < 5, tempos)
    print("tempos com 200 ideias:", tempos)
    ir("e6"); ok("11: mostra 20 círculos e avisa que há outros", pg.locator("[data-circulo]").count() == 20 and pg.locator("#maisCirculos").count() == 1)
    ir("e2"); pg.fill("#novas", "mais uma"); pg.click("#btnAddIdeias"); ok("11: limite de 200 avisado", "limite" in pg.inner_text("#modalMsg") and len(est()["ideias"]) == 200); pg.click("#modalOk")

    # ---- 18: exemplo ----
    pg.click("#btnExemplo"); pg.click("#modalOk"); pg.wait_for_timeout(200); a = ana()
    ok("18: exemplo com as 7 etapas completas", all("completo" in bola(pg, f"e{i}") for i in range(1, 8)))
    ok("18: círculo, dilema e ideia juntada", len(a["circulos"]["lista"]) == 3 and len(a["dilemas"]) == 1 and any(o["fundidas"] for o in est()["ideias"]))
    ok("18: privacidade, sem nomes de pessoas (participantes por papel)", [p["nome"] for p in est()["participantes"]] == ["Pacientes", "Equipe do posto", "Secretaria de Saúde"])
    for i in range(1, 8):
        ir(f"e{i}"); tt = pg.evaluate("document.querySelector('#conteudo').textContent")
        ok(f"20: etapa {i} com selo técnico, 'Saiba mais' fechado", pg.locator(".selo-tec").count() + pg.locator("#conteudo .selo").count() > 0 and "Saiba mais" in tt or i == 6 and "O que isso quer dizer?" in tt)
    ir("e6"); pg.click("[data-circulo] button.link >> nth=0"); ok("Etapa 6: ver o círculo no mapa", pg.locator("#mapaDestaque").count() == 1)

    # ---- 14: relatório do exemplo ----
    ir("relatorio"); t = pg.inner_text("#relatorio")
    ok("14: capítulos, pendências e referências", all(x in t for x in ["Domínio e centralidade", "Não há pendências", "KELLY", "Ações combinadas"]) and t.count("Proposto por") == 8 and "undefined" not in t, t.count("Proposto por"))
    ok("14: 'objetivos sem ação' identificado como leitura da ferramenta", "criada para a ferramenta" in t)
    ok("14: PDF gerado", len(pg.pdf(format="A4")) > 30000)
    with pg.expect_download() as dlw: pg.click("#btnWord")
    ok("Word: nome termina em -relatorio.docx", dlw.value.suggested_filename.endswith("-relatorio.docx"))
    zw = zipfile.ZipFile(dlw.value.path()); docw = zw.read("word/document.xml").decode("utf-8")
    ok("Word: títulos com estilo", 'w:val="Heading1"' in docw and 'w:val="Heading2"' in docw and 'w:val="Caption"' in docw)
    ok("Word: tabelas de verdade", docw.count("<w:tbl>") == pg.locator("#relatorio table").count() > 5, docw.count("<w:tbl>"))
    ok("Word: 2 figuras como imagem", len([n for n in zw.namelist() if n.startswith("word/media/")]) == 2)
    alturas = [int(x) / 360000 for x in re.findall(r'<wp:extent cx="\d+" cy="(\d+)"', docw)]; ok("Word: o mapa usa a página inteira (mais de 14 cm)", max(alturas) > 14, alturas)
    ok("Word: sem travessões", "\u2014" not in docw and "\u2013" not in docw)

    # ---- 15: arquivo ----
    e1 = est()
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    ok("15: salva em .soda.json", dl.value.suggested_filename.endswith(".soda.json"), dl.value.suggested_filename)
    tmp = pathlib.Path(tempfile.mkdtemp()) / "a.soda.json"; dl.value.save_as(tmp)
    pg.click("#btnNovo"); pg.click("#modalOk"); pg.wait_for_timeout(100); ok("Resetar deixa em branco", est()["ideias"] == [])
    pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(400)
    ok("15: abrir devolve o mesmo estudo", est() == e1)
    ir("e4"); pg.click('[data-desfazer="6"]'); ok("7 e 15: a junção pode ser desfeita depois de abrir o arquivo", any(o["num"] == 11 for o in est()["ideias"]) and ("i11", "i07", False) in lig())
    d = json.loads(tmp.read_text(encoding="utf-8")); d["ideias"][0].update(texto=5, papel="x", donos=["zz", None]); d["ligacoes"] += [{"id": "z", "de": "i01", "para": "nada"}, {"id": "y", "de": "i01", "para": "i01"}, None, {"id": "w", "de": "constructor", "para": "i01"}]
    d["ideias"].append({"id": "i02", "texto": "repetida"}); d["ideias"].append({"id": "__proto__", "texto": "ruim"}); d["ideias"].append({"id": "semnum", "texto": "<img src=x onerror=alert(1)>"})
    d["posicoes"] = {"i01": {"x": "a", "y": 1}}; d["temas"] = "x"; d["acordo"] = [1]; d["circulos"] = {"i01": None}; d["leituras"] = None
    tmp = tmp.with_name("b.soda.json"); tmp.write_text(json.dumps(d), encoding="utf-8"); pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(200)
    if pg.is_visible("#modal"): pg.click("#modalOk")
    pg.wait_for_timeout(300); e = est()
    ok("15: arquivo com dados estragados é limpo", len(e["ligacoes"]) == len(e1["ligacoes"]) and len(e["ideias"]) == 25 and e["ideias"][0]["texto"] == "" and e["temas"] == [] and len({o["num"] for o in e["ideias"]}) == 25, (len(e["ligacoes"]), len(e["ideias"])))
    for x in [f"e{i}" for i in range(1, 8)] + ["relatorio"]: ir(x)
    ok("Texto do usuário nunca vira código", pg.locator("#conteudo img[src='x']").count() == 0 and "<img src=x" in pg.inner_text("#relatorio"))
    pg.set_input_files("#arquivo", str(ARQ)); pg.wait_for_timeout(300)
    n = 0
    while pg.is_visible("#modal") and n < 3: msg = pg.inner_text("#modalMsg"); pg.click("#modalOk"); pg.wait_for_timeout(150); n += 1
    ok("15: arquivo errado avisa e não muda nada", est() == e and "não" in msg.lower(), msg)

    # ---- apagar dados e tela estreita ----
    pg.click("#btnApagar"); pg.click("#modalOk"); pg.wait_for_timeout(200)
    while pg.is_visible("#modal"): pg.click("#modalOk"); pg.wait_for_timeout(100)
    ok("Apagar dados deste navegador", pg.evaluate("localStorage.length") == 0 and est()["ideias"] == [])
    pg.click("#btnExemplo"); pg.wait_for_timeout(200)
    if pg.is_visible("#modal"): pg.click("#modalOk"); pg.wait_for_timeout(200)
    pg.set_viewport_size({"width": 400, "height": 800})
    for x in ["inicio"] + [f"e{i}" for i in range(1, 8)] + ["relatorio"]:
        ir(x); larg = pg.evaluate("document.documentElement.scrollWidth"); ok(f"Tela estreita sem rolagem lateral ({x})", larg <= 402, larg)

    ok("19: interface em português nos botões", not re.search(r"\b(Save|Open|Delete|Next|Back)\b", pg.inner_text("body")))
    ok("17: nenhuma conexão externa automática", not externos, externos)
    ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados:
    print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
