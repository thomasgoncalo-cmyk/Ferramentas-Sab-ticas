"""Testes automáticos do Guia Drama Theory (Playwright): critérios de aceite da spec."""
import json, tempfile, pathlib, re, zipfile, copy
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
URL = ARQ.as_uri()
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

# ---- 22 e 14: sem travessões, arquivo único ----
fonte = ARQ.read_text(encoding="utf-8")
ok("22: arquivo sem travessões (— e –)", "—" not in fonte and "–" not in fonte)
ok("14: arquivo único, sem scripts ou estilos externos", not re.search(r'<script[^>]+src=|<link[^>]+stylesheet', fonte))

def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")

# Estudo mínimo para testar as regras dos dilemas: A e B, uma opção cada
def base(posA, posB, fut, prefA=None, prefB=None, duv=None, empA=None):
    def pref(o, emp=None):
        return {"ordem": o, "empate": {k: True for k in (emp or [])}, "ok": True} if o else {"ordem": [], "empate": {}, "ok": False}
    return {"formato": "guia-drama", "versao": 1, "cenaAtual": 0,
            "cenas": [{"id": "c1", "nome": "Cena 1",
                       "personagens": [{"id": "pA", "nome": "A", "quer": ""}, {"id": "pB", "nome": "B", "quer": ""}],
                       "opcoes": [{"id": "oA", "dono": "pA", "texto": "Fazer a coisa A?"}, {"id": "oB", "dono": "pB", "texto": "Fazer a coisa B?"}],
                       "posicoes": {"pA": dict(zip(["oA", "oB"], posA)), "pB": dict(zip(["oA", "oB"], posB))},
                       "futuro": dict(zip(["oA", "oB"], fut)),
                       "prefs": {"pA": pref(prefA, empA), "pB": pref(prefB)},
                       "duvidas": duv or {}, "dilemas": {}, "manuais": []}]}

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True)
    pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(URL)

    # ---- aviso de opção vaga ----
    ok("Aviso: 'Negociar melhor' parece vaga", pg.evaluate("DRAMA_TESTE.pareceVaga('Negociar melhor')"))
    ok("Aviso: 'Greve' (sem verbo) parece vaga", pg.evaluate("DRAMA_TESTE.pareceVaga('Greve?')"))
    ok("Aviso: 'Entrar em greve?' não parece vaga", not pg.evaluate("DRAMA_TESTE.pareceVaga('Entrar em greve?')"))

    # ---- 20 e 19: tela inicial enxuta, autoria ----
    abertos = pg.evaluate("[...document.querySelectorAll('#conteudo details')].filter(d => d.open).length")
    ok("20: Início com os blocos extras fechados", abertos == 0 and pg.locator("#conteudo details.recolhe").count() == 4)
    ok("20: boas-vindas, título e Começar", pg.locator("#cartaoComecar h2").inner_text() == "Bem-vindo ao Guia Drama Theory"
       and pg.locator("#f_titulo").count() == 1 and "Começar pela etapa 1" in pg.inner_text("#btnEmBranco"))
    ok("Início: aviso de que dá para voltar às etapas", "Volte a qualquer etapa" in pg.inner_text("#cartaoComecar"))
    ok("Cabeçalho sem frase de efeito", pg.locator("header h1").inner_text() == "Guia Drama Theory: Teoria do Drama e Análise de Confrontos" and pg.locator("header p").count() == 0)
    pg.click("#cartaoAutores summary")
    aut = pg.inner_text("#cartaoAutores")
    ok("19: Bennett, Bryant e Howard (2001) como texto-base", "TEXTO DE REFERÊNCIA (BASE)" in aut and "Drama theory and confrontation analysis" in pg.inner_text("#livroBase"))
    ok("19: demais obras (Howard 1971, 1994, 1999, Manifesto 1993, Bryant 2003 e 2016)", all(x in aut for x in ["Paradoxes of rationality", "Group Decision and Negotiation", "Confrontation analysis: how to win", "Systems Practice", "six dilemmas", "Acting strategically"]))
    ok("19: artigos com DOI", pg.locator('#cartaoAutores a[href="https://doi.org/10.1007/BF01061961"]').count() == 1
       and pg.locator('#cartaoAutores a[href="https://doi.org/10.1007/BF01384354"]').count() == 1)
    pg.click("#sobreDrama summary")
    ok("19: faixa de autoria", "Nigel Howard" in pg.inner_text("#faixaAutoria") and "Bryant" in pg.inner_text("#faixaAutoria"))
    ok("Figura do ciclo do drama", pg.locator("#figCiclo svg").count() == 1)
    ok("Início diz que serve para qualquer confronto", "Serve para qualquer confronto" in pg.inner_text("#sobreDrama"))

    # ---- 1 e 21: etapas livres, explicação por etapa ----
    for i in range(1, 8):
        pg.click(f'nav button[data-pagina="e{i}"]')
        txt = pg.evaluate(f"document.querySelector('#mais_e{i}').textContent")
        ok(f"1 e 21: etapa {i} abre com o estudo vazio, com 'O que é esta etapa?' e explicação fechada com os 4 pontos",
           "O que é esta etapa?" in pg.inner_text(".explica") and not pg.evaluate(f"document.querySelector('#mais_e{i}').open")
           and all(x in txt for x in ["Para que serve:", "Como fazer:", "Cuidado:"]) and txt.count(":") >= 4)

    # ---- etapa 1 ----
    pg.click('nav button[data-pagina="e1"]')
    pg.fill("#c_episodio", "Moradores e construtora disputam a praça do bairro.")
    pg.fill("#c_momento", "A audiência pública da próxima semana.")
    pg.click("#c_fase_aquecimento")
    ok("Etapa 1 completa com episódio e momento da verdade", "completo" in bola(pg, "e1"))
    ok("Etapa 1: fase marcada", pg.get_attribute("#c_fase_aquecimento", "aria-pressed") == "true")

    # ---- 2: personagens ----
    pg.click('nav button[data-pagina="e2"]')
    pg.fill("#pers_novo", "Associação de moradores"); pg.click("#btnAddPers")
    ok("Aviso com um personagem só", "Há só um personagem" in pg.inner_text("#avisosE2"))
    pg.fill("#pers_novo", "Construtora"); pg.press("#pers_novo", "Enter")
    pg.fill("#pers_novo", "Prefeitura"); pg.click("#btnAddPers")
    pg.fill("#pers_quer_1", "manter a praça")
    ok("2: três personagens cadastrados e etapa 2 completa", pg.input_value("#pers_nome_3") == "Prefeitura" and "completo" in bola(pg, "e2"))
    for n in ["Quarto", "Quinto", "Sexto"]: pg.fill("#pers_novo", n); pg.click("#btnAddPers")
    ok("2: limite de 6 personagens", pg.locator("#pers_novo").count() == 0)
    for _ in range(3):
        pg.click('[data-remover-pers="4"]'); pg.click("#modalOk")
    ok("2: apagar personagem pede confirmação e remove", pg.locator("#pers_nome_4").count() == 0)
    pg.fill("#c_afetados", "Comerciantes do bairro")

    # ---- 3: opções ----
    pg.click('nav button[data-pagina="e3"]')
    pg.fill("#opc_novo_1", "Entrar na Justiça?"); pg.click("#btnAddOpc_1")
    pg.fill("#opc_novo_1", "Melhorar o diálogo"); pg.click("#btnAddOpc_1")
    ok("Aviso de opção vaga na tela", pg.locator("#avisoOpc_1_2").count() == 1)
    pg.fill("#opc_1_2", "Ocupar a praça?")
    ok("Aviso some quando a opção é reescrita", pg.locator("#avisoOpc_1_2").count() == 0)
    pg.fill("#opc_novo_2", "Começar a obra?"); pg.click("#btnAddOpc_2")
    pg.fill("#opc_novo_2", "Doar outra área?"); pg.click("#btnAddOpc_2")
    pg.fill("#opc_novo_3", "Embargar a obra?"); pg.click("#btnAddOpc_3")
    for t in ["Opção 2?", "Opção 3?", "Opção 4?"]: pg.fill("#opc_novo_3", "Fazer " + t); pg.click("#btnAddOpc_3")
    ok("2: limite de 4 opções por personagem", pg.locator("#opc_novo_3").count() == 0)
    for _ in range(3): pg.click('[data-remover-opc="3_2"]'); pg.click("#modalOk") if pg.is_visible("#modal") else None
    ok("Etapa 3 completa e quadro inicial montado", "completo" in bola(pg, "e3") and pg.locator("table.quadro tbody tr").count() == 8)

    # ---- 3 e 4: posições e futuro ameaçado ----
    pg.click('nav button[data-pagina="e4"]')
    # opções: 1 Justiça (mor), 2 Ocupar (mor), 3 Começar obra (cons), 4 Doar área (cons), 5 Embargar (pref)
    P = {1: ["n", "n", "n", "s", "s"], 2: ["n", "n", "s", "n", "n"], 3: ["n", "n", "n", "s", "?"]}
    for N, ms in P.items():
        for K, m in enumerate(ms, 1): pg.select_option(f"#pos_{N}_{K}", m)
    ok("4: acordo ainda incompleto sem futuro ameaçado", "Para saber se há acordo" in pg.inner_text("#acordo"))
    pg.click("#btnRascunho")
    ok("4: rascunho do futuro ameaçado vem das próprias posições", pg.input_value("#fut_1") == "n" and pg.input_value("#fut_3") == "s" and pg.input_value("#fut_5") == "?")
    pg.select_option("#fut_1", "s"); pg.select_option("#fut_5", "n")
    ok("4: indica confronto quando a ameaça contraria posições", "Há confronto" in pg.inner_text("#acordo"))
    ok("3: quadro com uma coluna por posição e uma para o futuro ameaçado", pg.locator("#quadroE4 thead th").count() == 5 and "Futuro ameaçado" in pg.inner_text("#quadroE4 thead"))
    ok("Etapa 4 completa", "completo" in bola(pg, "e4"))

    # ---- 5: preferências e dúvidas ----
    pg.click('nav button[data-pagina="e5"]')
    ok("5: ordem começa não confirmada", "não confirmada" in pg.inner_text("#prefStatus_1"))
    pg.click("#desce_1_1")   # moradores: a posição da construtora fica acima da própria? não: desce a própria
    ok("5: subir e descer muda a ordem e confirma", "confirmada" in pg.inner_text("#prefStatus_1") and "A própria posição" in pg.inner_text("#pref_1 .linha-pref:nth-of-type(2)"))
    pg.click("#sobe_1_2")
    pg.check("#emp_1_2"); pg.uncheck("#emp_1_2")
    pg.click("#okPref_2"); pg.click("#okPref_3")
    ok("5: empate disponível e ordens confirmadas", "completo" in bola(pg, "e5"))
    ok("6: perguntas de dúvida com três respostas", pg.locator("#duv_1_1 option").count() == 3 if pg.locator("#duv_1_1").count() else False)
    pg.select_option("#duv_1_1", "consegue")
    ok("6: contagem de dúvidas", "1 dúvida(s)" in pg.inner_text("#contagemE5"))
    ok("6: dúvida aparece no quadro (□)", pg.evaluate("DRAMA_TESTE.estado().cenas[0].duvidas") != {})

    # ---- 7 e 8: regras dos seis dilemas (casos montados) ----
    def dil(d): pg.evaluate("d => DRAMA_TESTE.usar(d)", d); return pg.evaluate("DRAMA_TESTE.dilemas()")
    bkp = pg.evaluate("JSON.parse(JSON.stringify(DRAMA_TESTE.estado()))")
    X = (["n", "s"], ["s", "n"], ["n", "n"])   # posições que se chocam e futuro ameaçado
    r = dil(base(*X, prefA=["p:pA", "f", "p:pB"], prefB=["p:pB", "f", "p:pA"]))
    ok("7: persuasão quando B prefere o futuro ameaçado à posição de A", "persuasao|pA|pB" in r and "persuasao|pB|pA" in r)
    r = dil(base(*X, prefA=["p:pA", "f", "p:pB"], prefB=["p:pB", "p:pA", "f"]))
    ok("7: sem persuasão de A quando B prefere a posição de A", "persuasao|pA|pB" not in r)
    r = dil(base(*X, prefA=["p:pA", "p:pB", "f"], prefB=["p:pB", "p:pA", "f"]))
    ok("7: rejeição quando A prefere a posição de B ao futuro ameaçado", "rejeicao|pA|pB" in r)
    r = dil(base(*X, prefA=["p:pA", "f", "p:pB"], prefB=["p:pB", "p:pA", "f"], empA=["p:pB"]))
    ok("7: rejeição também no empate (A pode preferir)", "rejeicao|pA|pB" in r)
    r = dil(base(*X, prefA=["p:pA", "f", "p:pB"], prefB=["p:pB", "f", "p:pA"]))
    ok("7: sem rejeição quando A prefere o futuro ameaçado", "rejeicao|pA|pB" not in r)
    r = dil(base(*X, prefA=["p:pB", "p:pA", "f"], prefB=["p:pB", "p:pA", "f"]))
    ok("7: posicionamento quando A prefere a posição de B à própria", "posicionamento|pA|pB" in r and "posicionamento|pB|pA" not in r)
    r = dil(base(*X, prefA=["p:pA", "f", "p:pB"], prefB=["p:pB", "f", "p:pA"], duv={"pB|p|oA": "quer"}))
    ok("7: cooperação e confiança quando B duvida da promessa de A", "cooperacao|pA|pB" in r and "confianca|pB|pA" in r and "cooperacao|pB|pA" not in r)
    r = dil(base(*X, prefA=["p:pA", "f", "p:pB"], prefB=["p:pB", "f", "p:pA"], duv={"pB|f|oA": "consegue"}))
    ok("7: ameaça quando B duvida que A cumpra a ameaça", "ameaca|pA|pB" in r)
    r = dil(base(["n", "s"], ["?", "s"], ["n", "n"], prefA=["p:pA", "p:pB", "f"], prefB=["p:pB", "p:pA", "f"]))
    ok("7: posições compatíveis não geram persuasão, rejeição nem posicionamento", not any(x.split("|")[0] in ("persuasao", "rejeicao", "posicionamento") for x in r))
    r = dil(base(*X))
    ok("7: sem preferência confirmada, vira pendência", not r and len(pg.evaluate("DRAMA_TESTE.faltas()")) >= 1)
    dil(base(["n", "s"], ["n", "s"], ["n", "s"], prefA=["p:pA", "p:pB", "f"], prefB=["p:pB", "p:pA", "f"]))
    pg.click('nav button[data-pagina="e6"]')
    ok("8: teorema fundamental quando não há dilema", pg.locator("#teorema").count() == 1 and pg.evaluate("DRAMA_TESTE.acordo()") == "acordo")
    dil(base(*X, prefA=["p:pA", "f", "p:pB"], prefB=["p:pB", "f", "p:pA"]))
    ok("8: sem teorema enquanto há dilemas a confirmar", pg.locator("#teorema").count() == 0 and pg.locator("#pendentesDil").count() == 1)
    pg.click("#dilSim_1"); pg.click("#dilNao_2"); pg.fill("#dilCom_2", "Não pesa agora.")
    ok("7: confirmar e descartar com comentário", pg.get_attribute("#dilSim_1", "aria-pressed") == "true" and pg.get_attribute("#dilNao_2", "aria-pressed") == "true"
       and "1" in pg.inner_text("#mapaDil tbody"))
    pg.click("#btnAddManual"); pg.fill("#manTxt_1", "A Prefeitura teme perder votos.")
    ok("7: dilema anotado à mão", pg.locator("#man_1").count() == 1)
    pg.evaluate("d => DRAMA_TESTE.usar(d)", base(*X, prefA=["p:pA", "f", "p:pB"], prefB=["p:pB", "p:pA", "f"]) | {"cenas": [dict(base(*X)["cenas"][0], prefs={"pA": {"ordem": ["p:pA","f","p:pB"], "empate": {}, "ok": True}, "pB": {"ordem": ["p:pB","p:pA","f"], "empate": {}, "ok": True}}, dilemas={"persuasao|pA|pB": {"estado": "confirmado"}})]})
    pg.click('nav button[data-pagina="e6"]')
    ok("Dilema que deixou de valer aparece riscado, sem sumir", pg.locator("#dilAntigos s").count() == 1)

    # volta ao estudo feito na tela
    pg.evaluate("d => DRAMA_TESTE.usar(d)", bkp)

    # ---- 9 e 10: saídas e cenas ----
    pg.click('nav button[data-pagina="e6"]')
    n_sug = pg.locator(".dil-card[data-chave]").count()
    if n_sug: pg.click("#dilSim_1")
    pg.click('nav button[data-pagina="e7"]')
    ok("9: saídas típicas para o dilema confirmado", n_sug > 0 and pg.locator("#saida_1_1").count() == 1)
    if n_sug:
        pg.click("#saida_1_2")
        ok("9: clicar numa saída típica preenche a saída escolhida", len(pg.input_value("#saidaTxt_1")) > 10)
        pg.select_option("#emo_1", "raiva"); pg.fill("#hist_1", "Nova história.")
    pg.fill("#plano_acoes", "Propor uma praça menor com estacionamento.")
    pg.fill("#conclusao", "Conclusão do teste.")
    pg.click("#btnNovaCena")
    ok("10: nova cena criada a partir da anterior, com seletor de cena", pg.locator("#seletorCena").count() == 1 and pg.get_attribute("#cena_2", "aria-pressed") == "true"
       and pg.input_value("#pers_nome_1") == "Associação de moradores")
    pg.click('nav button[data-pagina="e3"]')
    pg.fill("#opc_novo_3", "Mediar o acordo?"); pg.click("#btnAddOpc_3")
    pg.click('nav button[data-pagina="e4"]')
    pg.select_option("#pos_1_2", "s")
    pg.click('nav button[data-pagina="e7"]')
    ok("10: comparação mostra mudanças e destaca células", pg.locator("#comparar_1 td.mudou").count() >= 1 and "Opção nova" in pg.inner_text("#cartao_e7") and pg.locator("#tabCenas tbody tr").count() == 2)
    pg.click("#btnNovaCena")
    pg.click('nav button[data-pagina="e7"]')
    ok("10: limite de 3 cenas", pg.is_disabled("#btnNovaCena") and pg.locator("#seletorCena button").count() == 3)
    pg.click("#btnApagarCena"); pg.click("#modalOk")
    ok("10: apagar cena com confirmação", pg.locator("#seletorCena button").count() == 2)
    pg.click("#cena_1")

    # ---- 11: apagar algo usado em outra etapa ----
    pg.click('nav button[data-pagina="e2"]')
    pg.click('[data-remover-pers="3"]')
    msg = pg.inner_text("#modalMsg")
    ok("11: apagar personagem com opções e posição avisa os efeitos", pg.is_visible("#modal") and "opção" in msg and "posição dele" in msg)
    pg.click("#modalCancelar")
    ok("11: cancelar mantém o personagem", pg.input_value("#pers_nome_3") == "Prefeitura")

    # ---- 13: guarda automática e arquivo ----
    pg.wait_for_timeout(500)
    guardado = pg.evaluate("localStorage.getItem('guia-drama-estudo')")
    ok("13: guarda automática no navegador", guardado and "Associação de moradores" in guardado)
    pg.click('nav button[data-pagina="relatorio"]')
    pg.fill("#f_autor", "Autor Fictício"); pg.wait_for_timeout(500)
    ok("Privacidade: autor fora da guarda automática", "Autor Fictício" not in pg.evaluate("localStorage.getItem('guia-drama-estudo')"))
    pg.reload()
    ok("13: estudo volta ao recarregar a página", "Associação" in pg.evaluate("localStorage.getItem('guia-drama-estudo')") and pg.evaluate("DRAMA_TESTE.estado().cenas.length") == 2)
    with pg.expect_download() as d: pg.click("#btnSalvar")
    dl = d.value
    tmp = pathlib.Path(tempfile.mkdtemp()) / dl.suggested_filename
    dl.save_as(tmp)
    dados = json.loads(tmp.read_text(encoding="utf-8"))
    ok("13: arquivo .drama.json salvo com o estudo", dl.suggested_filename.endswith(".drama.json") and dados["formato"] == "guia-drama" and len(dados["cenas"]) == 2)
    pg.click("#btnNovo"); pg.click("#modalOk")
    ok("Resetar volta ao estudo vazio", pg.evaluate("DRAMA_TESTE.estado().cenas[0].personagens.length") == 0)
    pg.set_input_files("#arquivo", str(tmp))
    pg.wait_for_timeout(300)
    ok("13: abrir arquivo recupera o estudo", pg.evaluate("DRAMA_TESTE.estado().cenas[1].opcoes.length") == 6)
    ruim = tmp.parent / "ruim.json"; ruim.write_text('{"formato":"outro"}', encoding="utf-8")
    pg.set_input_files("#arquivo", str(ruim)); pg.click("#modalOk"); pg.wait_for_timeout(200)
    ok("13: arquivo de outra ferramenta é recusado com mensagem", "não foi criado pelo Guia Drama Theory" in pg.inner_text("#modalMsg")); pg.click("#modalOk")

    # ---- 16: exemplo ----
    pg.click("#btnExemplo"); pg.click("#modalOk")
    completas = [bola(pg, f"e{i}") for i in range(1, 8)]
    ok("16: exemplo preenche as 7 etapas (cena 1)", all("completo" in b for b in completas), completas)
    ok("16: exemplo com 2 cenas", pg.evaluate("DRAMA_TESTE.estado().cenas.length") == 2)
    ok("Exemplo: dilemas da cena 1 conforme a spec", set(pg.evaluate("DRAMA_TESTE.dilemas()")) >= {"persuasao|pD|pS", "ameaca|pD|pS", "rejeicao|pD|pS"})

    # ---- 12: relatório em PDF e Word ----
    pg.click('nav button[data-pagina="relatorio"]')
    rel = pg.inner_text("#relatorio")
    ok("12: relatório com capítulos, comparação das cenas, pendências, glossário e referências",
       all(x in rel for x in ["Introdução", "Quadro de opções", "Dilemas identificados", "Comparação das cenas", "Quadro de pendências", "Glossário", "Referências", "Proposto por"]))
    ok("Relatório usa nomes técnicos", "futuro ameaçado" in rel and "dilema" in rel.lower())
    pdf = pg.pdf(format="A4")
    ok("12: PDF gerado", len(pdf) > 20000)
    with pg.expect_download() as d: pg.click("#btnWord")
    docx = pathlib.Path(tempfile.mkdtemp()) / "rel.docx"; d.value.save_as(docx)
    z = zipfile.ZipFile(docx); doc = z.read("word/document.xml").decode("utf-8")
    ok("12: Word com títulos (estilos), tabelas de verdade e figura", 'w:val="Heading1"' in doc and doc.count("<w:tbl>") >= 8 and any(n.startswith("word/media/") for n in z.namelist()))
    ok("12: quadro de opções com ✔ e ✘ no Word", "✔" in doc and "✘" in doc)
    pg.click("#btnNovo"); pg.click("#modalOk")
    pg.click('nav button[data-pagina="relatorio"]')
    ok("12: relatório sai com o estudo vazio, listando pendências", "Pendências por etapa" in pg.inner_text("#relatorio"))

    ok("15: nenhuma conexão externa", not externos, externos)
    ok("Sem erros no console", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados:
    print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
