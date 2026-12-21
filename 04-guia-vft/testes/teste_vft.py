"""Testes automáticos do Guia VFT (Playwright): critérios de aceite da spec."""
import json, tempfile, sys, pathlib, re, zipfile
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
URL = ARQ.as_uri()
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

# ---- 20: sem travessões no arquivo ----
fonte = ARQ.read_text(encoding="utf-8")
ok("20: arquivo sem travessões (— e –)", "—" not in fonte and "–" not in fonte)
ok("12: arquivo único, sem scripts ou estilos externos", not re.search(r'<script[^>]+src=|<link[^>]+stylesheet', fonte))

def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True)
    pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(URL)

    # ---- avisos de texto ----
    ok("Aviso: 'Contratar monitores' parece alternativa", pg.evaluate("VFT_TESTE.pareceAlternativa('Contratar monitores')"))
    ok("Aviso: 'Reduzir a evasão' não parece alternativa", not pg.evaluate("VFT_TESTE.pareceAlternativa('Reduzir a evasão')"))
    ok("Aviso: 'Não baixar a exigência' parece restrição", pg.evaluate("VFT_TESTE.pareceRestricao('Não baixar a exigência')"))

    # ---- 18: tela inicial enxuta ----
    abertos = pg.evaluate("[...document.querySelectorAll('#conteudo details')].filter(d => d.open).length")
    ok("18: Início com os blocos extras fechados", abertos == 0 and pg.locator("#conteudo details.recolhe").count() == 4)
    ok("18: boas-vindas, título e Começar", pg.locator("#cartaoComecar h2").inner_text() == "Bem-vindo ao Guia VFT"
       and pg.locator("#f_titulo").count() == 1 and "Começar pela etapa 1" in pg.inner_text("#btnEmBranco"))
    ok("Início: aviso de que dá para voltar às etapas", "Volte a qualquer etapa" in pg.inner_text("#cartaoComecar"))
    ok("Cabeçalho sem frase de efeito", pg.locator("header h1").inner_text() == "Guia VFT: Pensamento Focado em Valores" and pg.locator("header p").count() == 0)
    pg.click("#cartaoAutores summary")
    aut = pg.inner_text("#cartaoAutores")
    ok("17: livro de Keeney (1992) como texto-base", "LIVRO DE REFERÊNCIA (BASE)" in aut and "Value-focused thinking: a path to creative decisionmaking" in pg.inner_text("#livroBase"))
    ok("17: demais obras (Keeney e Raiffa, 1996, 1994, Keeney e Gregory, Bond et al.)", all(x in aut for x in ["RAIFFA", "European Journal of Operational Research", "Sloan", "GREGORY", "BOND"]))
    ok("17: artigos com DOI", pg.locator('#cartaoAutores a[href="https://doi.org/10.1287/opre.1040.0158"]').count() == 1
       and pg.locator('#cartaoAutores a[href^="https://doi.org/10.1016/0377-2217"]').count() == 1)
    pg.click("#sobreVFT summary")
    ok("17: faixa de autoria", "Ralph L. Keeney" in pg.inner_text("#faixaAutoria") and "Raiffa" in pg.inner_text("#faixaAutoria"))
    ok("Figura 'valores primeiro'", pg.locator("#figVft svg").count() == 1)

    # ---- 1 e 19: etapas livres, explicação por etapa ----
    for i in range(1, 8):
        pg.click(f'nav button[data-pagina="e{i}"]')
        ex = pg.locator(f"#mais_e{i}")
        txt = pg.evaluate(f"document.querySelector('#mais_e{i}').textContent")
        ok(f"1 e 19: etapa {i} abre com o estudo vazio, com 'O que é esta etapa?' e explicação fechada com os 4 pontos",
           "O que é esta etapa?" in pg.inner_text(".explica") and ex.count() == 1 and not pg.evaluate(f"document.querySelector('#mais_e{i}').open")
           and all(x in txt for x in ["Para que serve:", "Como fazer:", "Cuidado:"]) and txt.count(":") >= 4)

    # ---- etapa 1 ----
    pg.click('nav button[data-pagina="e1"]')
    pg.click("#c_tipo_oportunidade")
    pg.fill("#c_decisao", "Como melhorar a ida dos estudantes ao campus?")
    pg.fill("#c_decisores", "Pró-reitoria de assuntos estudantis")
    ok("Etapa 1 completa com tipo, decisão e decisores", "completo" in bola(pg, "e1"))
    pg.fill("#est_novo", "Ampliar o acesso à universidade"); pg.click("#btnAddEst")
    ok("Etapa 1: objetivo estratégico acrescentado", pg.input_value("#est_1") == "Ampliar o acesso à universidade")

    # ---- 2 e 3: etapa 2 ----
    pg.click('nav button[data-pagina="e2"]')
    ok("3: as dez perguntas de Keeney", pg.locator("#mapaPerguntas button").count() == 10 and "Pergunta 1 de 10" in pg.inner_text("#pergAtual"))
    pg.fill("#v_novo", "Ônibus sempre lotado"); pg.click("#btnAddValor")
    for _ in range(2): pg.click("#btnPergProx")
    ok("3: carrossel avança para a pergunta 3", "Pergunta 3 de 10: Problemas e falhas" in pg.inner_text("#pergAtual"))
    pg.fill("#v_resp", "Atrasos nas aulas da manhã"); pg.click("#btnAddResp")
    pg.click('[data-perg="8"]'); pg.fill("#v_resp", "Gastar pouco"); pg.press("#v_resp", "Enter")
    ok("2: cada valor guarda a pergunta que o gerou", "objetivos genéricos" in pg.inner_text("#listaValores") and "problemas e falhas" in pg.inner_text("#listaValores"))
    pg.fill("#obj_v_1", "Comprar mais ônibus")
    ok("Aviso 'parece alternativa' ao escrever o objetivo", "parece uma alternativa" in pg.inner_text("#avisoObj_v_1"))
    pg.fill("#obj_v_1", "Reduzir a lotação")
    ok("Aviso some quando o objetivo é reescrito", "parece" not in pg.inner_text("#avisoObj_v_1"))
    pg.fill("#obj_v_2", "Reduzir os atrasos"); pg.fill("#obj_v_3", "Reduzir o custo")
    pg.fill("#obj_novo", "Aumentar a frequência dos ônibus"); pg.click("#btnAddObj")
    ok("Contagem de valores e objetivos", "3 valor(es) anotado(s) → 4 objetivo(s) escrito(s)" in pg.inner_text("#contaValores"))
    ok("Etapa 2 completa", "completo" in bola(pg, "e2"))

    # ---- 4: etapa 3 (teste do por quê) ----
    pg.click('nav button[data-pagina="e3"]')
    pg.click('[data-fim="2"]'); pg.click('[data-fim="3"]')
    pg.click('[data-meio="1"]'); pg.click('[data-ajuda="1-2"]')
    pg.click('[data-meio="4"]'); pg.click('[data-ajuda="4-1"]')
    ok("4: meios ligados, fins marcados (etapa 3 completa)", "completo" in bola(pg, "e3"), pg.inner_text("#resumoFM"))
    pg.click('[data-ajuda="1-4"]'); pg.wait_for_timeout(200)
    ok("4: ligação em círculo é bloqueada e explicada", not pg.is_hidden("#modal") and "círculo" in pg.inner_text("#modalMsg"))
    pg.click("#modalOk")
    pg.fill("#novofim_4", "Aumentar a pontualidade"); pg.click('[data-add-fim="4"]')
    ok("Novo fim escrito pelo meio fica ligado a ele", "F5" in pg.inner_text("#resumoFM") and "M4" in pg.inner_text("#resumoFM"))
    pg.fill("#como_3", "Negociar tarifa com a empresa"); pg.click('[data-add-meio="3"]')
    ok("Teste do como cria um meio ligado ao fim", "M6: Negociar tarifa com a empresa → ajuda F3" in pg.inner_text("#resumoFM").replace("\n", " "))

    # ---- 5: etapa 4 ----
    pg.click('nav button[data-pagina="e4"]')
    pg.fill("#f_geral", "Melhorar a ida ao campus")
    pg.select_option("#pai_5", value=pg.evaluate("VFT_TESTE.estado().objetivos[1].id"))
    ok("5: hierarquia em figura (topo e 3 fins)", pg.locator("#figHier .no-geral").count() == 1 and pg.locator("#figHier .no-fim").count() == 3)
    ok("5: rede meios-fins é figura separada, com meios e setas", pg.locator("#figRede .no-meio").count() == 3 and pg.locator("#figRede .seta-rede").count() == 4)
    ok("Hierarquia: F5 detalha F2 (folhas F5 e F3)", pg.evaluate("VFT_TESTE.folhas().length") == 2)
    ok("Hierarquia não oferece o próprio objetivo nem os de baixo", pg.locator("#pai_2 option", has_text="F5").count() == 0)
    ok("Etapa 4 completa", "completo" in bola(pg, "e4"))
    pg.check("#prop_completo")

    # ---- 6: etapa 5 ----
    pg.click('nav button[data-pagina="e5"]')
    ok("6: medidas só para os fins da ponta", pg.locator("[data-medida]").count() == 2)
    pg.fill("#m_nome_5", "Atrasos por semana"); pg.click('[data-mtipo="5-natural"]')
    pg.fill("#m_pior_5", "10"); pg.fill("#m_melhor_5", "0")
    pg.fill("#m_nome_3", "Satisfação com o custo"); pg.click('[data-mtipo="3-construida"]')
    ok("6: medida construída começa com 3 níveis", pg.locator("[id^=m_niv_3_]").count() == 3)
    pg.click('[data-add-niv="3"]'); pg.click('[data-add-niv="3"]')
    ok("6: no máximo 5 níveis", pg.locator("[id^=m_niv_3_]").count() == 5 and pg.locator('[data-add-niv="3"]').count() == 0)
    for j in range(1, 4): pg.fill(f"#m_niv_3_{j}", f"Nível {j} descrito")
    pg.fill("#m_pior_3", "nível 1"); pg.fill("#m_melhor_3", "nível 5")
    ok("Etapa 5 completa", "completo" in bola(pg, "e5"))
    pg.click('[data-mtipo="3-indireta"]')
    ok("Aviso de medida indireta sem observação", pg.locator("#avisoInd_3").count() == 1)
    pg.click('[data-mtipo="3-construida"]')

    # ---- 7: etapa 6 ----
    pg.click('nav button[data-pagina="e6"]')
    pg.fill("#alt_mesa", "Comprar dois ônibus"); pg.click("#btnAddMesa")
    pg.fill("#ideia_5", "Horários escalonados"); pg.click('[data-add-ideia="5"]')
    pg.fill("#ideia_4", "Ônibus extra às 7h"); pg.click('[data-add-ideia="4"]')
    pg.check("#comb_2"); pg.check("#comb_3"); pg.fill("#comb_nome", "Horários escalonados com ônibus extra"); pg.click("#btnJuntar")
    ok("7: combinação vira alternativa com origem 'combinada'", "Origem: combinada: Horários escalonados + Ônibus extra às 7h" in pg.inner_text('[data-alt="4"]'))
    pg.check("#final_1")
    ok("Etapa 6 completa (criada a partir de valores e 2 na lista final)", "completo" in bola(pg, "e6"))
    pg.fill("#op_est_1", "Criar transporte noturno para cursos da noite"); pg.click('[data-add-op="1"]')
    ok("7: oportunidade de decisão em lista própria, ligada ao objetivo estratégico", "A partir de: Ampliar o acesso à universidade" in pg.inner_text("#listaOport"))

    # ---- 8: etapa 7 ----
    pg.click('nav button[data-pagina="e7"]')
    ok("8: tabela com todos os fins (F2 de cima, F5 e F3 da ponta) e 2 alternativas", pg.locator("#tabCons tbody tr").count() == 3 and pg.locator("#tabCons thead th").count() == 3
       and pg.locator("#tabCons tr.linha-pai").count() == 1 and "resume F5" in pg.inner_text("#tabCons tr.linha-pai"))
    ok("8: objetivo de cima aparece para avaliar, com aviso de que resume os de baixo", pg.locator("#cq_n_1_2").count() == 1 and "Avaliação geral: resume F5" in pg.inner_text('[data-aval="1"]'))
    pg.select_option("#cq_n_1_5", "2"); pg.fill("#cq_t_1_5", "6 por semana")
    ok("8: avaliação em palavras aparece na tabela, sem soma", "ruim" in pg.inner_text("#tabCons") and "6 por semana" in pg.inner_text("#tabCons")
       and not re.search(r"(?i)\btotal\b|\bsoma\b|pontuação", pg.inner_text("#tabCons")))
    for A, K, n in [(1, 3, "3"), (4, 5, "5"), (4, 3, "4")]: pg.select_option(f"#cq_n_{A}_{K}", n)
    ok("Etapa 7 ainda incompleta sem a avaliação do objetivo de cima", "andamento" in bola(pg, "e7"))
    for A, n in [(1, "2"), (4, "4")]: pg.select_option(f"#cq_n_{A}_2", n)
    ok("Etapa 7 completa", "completo" in bola(pg, "e7"))
    pg.click('[data-melhorada="1"]')
    ok("Alternativa melhorada criada na etapa 6", any("(melhorada)" in a["nome"] for a in pg.evaluate("VFT_TESTE.estado().alternativas")))

    # ---- 9: apagar com aviso ----
    pg.click('nav button[data-pagina="e3"]')
    pg.click('[data-obj="5"] [data-remover-obj="5"]')
    msg = pg.inner_text("#modalMsg")
    ok("9: apagar objetivo usado em outras etapas avisa o que será afetado", "medida" in msg and "tabela de consequências" in msg and "alternativa" in msg, msg)
    pg.click("#modalCancelar")
    ok("9: cancelar não apaga", pg.locator('[data-obj="5"]').count() == 1)

    # ---- 11: guarda automática e arquivo ----
    pg.wait_for_timeout(500)
    est = json.loads(pg.evaluate("localStorage.getItem('guia-vft-estudo')"))
    ok("11: guarda automática no navegador", est["formato"] == "guia-vft" and len(est["objetivos"]) == 6)
    pg.click('nav button[data-pagina="relatorio"]'); pg.fill("#f_autor", "Pessoa Fictícia"); pg.wait_for_timeout(400)
    ok("Privacidade: autor fora da guarda automática", "Pessoa Fictícia" not in pg.evaluate("localStorage.getItem('guia-vft-estudo')"))
    with pg.expect_download() as dl:
        pg.click("#btnSalvar")
    ok("11: salvar arquivo .vft.json", dl.value.suggested_filename.endswith(".vft.json"))
    salvo = json.loads(pathlib.Path(dl.value.path()).read_text(encoding="utf-8"))
    ok("Arquivo salvo leva o autor", salvo.get("autor") == "Pessoa Fictícia")
    # arquivo com dados estranhos
    ruim = dict(salvo)
    ruim["objetivos"] = salvo["objetivos"] + [{"id": "x1", "texto": "círculo", "tipo": "meio", "ajuda": ["x2"]}, {"id": "x2", "texto": "volta", "tipo": "meio", "ajuda": ["x1"]},
                                              {"id": "x3", "texto": "pai errado", "tipo": "fim", "pai": "naoexiste"}, {"id": "bad id!", "texto": "id ruim"}]
    ruim["contexto"] = dict(salvo["contexto"], tipo="qualquer")
    ruim["consequencias"] = {"zz|yy": {"n": 9}}
    tmp = pathlib.Path(tempfile.mkdtemp()) / "estranho.vft.json"
    tmp.write_text(json.dumps(ruim), encoding="utf-8")
    pg.click("#btnNovo"); pg.click("#modalOk")
    pg.set_input_files("#arquivo", str(tmp)); pg.wait_for_timeout(400)
    est = pg.evaluate("VFT_TESTE.estado()")
    ids = [o["id"] for o in est["objetivos"]]
    ok("11: abrir arquivo recupera o estudo", len(est["alternativas"]) == 5 and "x3" in ids)
    x1 = [o for o in est["objetivos"] if o["id"] == "x1"][0]; x2 = [o for o in est["objetivos"] if o["id"] == "x2"][0]
    ok("Arquivo: círculo desfeito, id inválido e valores estranhos descartados",
       not (x1["ajuda"] and x2["ajuda"]) and "bad id!" not in ids and est["contexto"]["tipo"] == "" and "zz|yy" not in est["consequencias"]
       and [o for o in est["objetivos"] if o["id"] == "x3"][0]["pai"] == "")
    pg.set_input_files("#arquivo", str(ARQ)); pg.click("#modalOk"); pg.wait_for_timeout(300)
    ok("Arquivo errado mostra mensagem", "Não foi possível abrir" in pg.inner_text("#modalMsg")); pg.click("#modalOk")

    # ---- 10: relatório incompleto lista pendências ----
    pg.click("#btnNovo"); pg.click("#modalOk")
    pg.click('nav button[data-pagina="relatorio"]')
    rel = pg.inner_text("#relatorio")
    ok("10: relatório sai com o estudo vazio e lista pendências", "10. Quadro de pendências" in rel and "Pelo menos 3 valores anotados" in rel)

    # ---- 14: exemplo preenche as 7 etapas ----
    pg.click("#btnExemplo")
    ok("14: exemplo com as 7 etapas preenchidas", all("completo" in bola(pg, f"e{i}") for i in range(1, 8)))
    pg.click('nav button[data-pagina="e4"]')
    ok("Exemplo: hierarquia com 7 fins e rede com 6 meios", pg.locator("#figHier .no-fim").count() == 7 and pg.locator("#figRede .no-meio").count() == 6)
    pg.click('nav button[data-pagina="relatorio"]')
    rel = pg.inner_text("#relatorio")
    ok("Relatório: capítulos das 7 etapas e das oportunidades", all(x in rel for x in ["2. Contexto de decisão", "3. Valores e objetivos", "4. Objetivos fundamentais", "5. Hierarquia", "6. Atributos", "7. Alternativas", "8. Oportunidades de decisão", "9. Tabela de consequências"]))
    ok("Relatório: 'Proposto por' em cada capítulo", rel.count("Proposto por:") >= 9)
    ok("Relatório: figuras e tabelas numeradas", "Figura 2: Hierarquia" in rel and "Figura 3: Rede meios-fins" in rel and "Tabela 1:" in rel)
    ok("Relatório: escala construída e medida indireta registradas", "Escala construída para" in rel and "Medida indireta" in rel)
    ok("Relatório do exemplo sem pendências", "Não há pendências." in rel)
    ok("Relatório: tabela de consequências com o objetivo de cima", "(resume F6, F7)" in rel and "avaliação geral" in rel)
    ok("Relatório: referências com DOI", "DOI: 10.1287/opre.1040.0158" in rel and "DOI: 10.1287/mnsc.1070.0754" in rel)
    ok("Relatório: origem das alternativas e contagem", "O estudo partiu de 2 alternativa(s) inicial(is) e chegou a 10" in rel)

    # ---- 10: Word ----
    with pg.expect_download() as dlw:
        pg.click("#btnWord")
    ok("Word: nome termina em -relatorio.docx", dlw.value.suggested_filename.endswith("-relatorio.docx"), dlw.value.suggested_filename)
    zw = zipfile.ZipFile(dlw.value.path())
    docw = zw.read("word/document.xml").decode("utf-8")
    ok("Word: zip íntegro", zw.testzip() is None)
    ok("Word: Título 1 e Título 2", 'w:val="Heading1"' in docw and 'w:val="Heading2"' in docw)
    ok("Word: tabelas de verdade", docw.count("<w:tbl>") == pg.locator("#relatorio table").count(), docw.count("<w:tbl>"))
    ok("Word: as 3 figuras como imagens", len([n for n in zw.namelist() if n.startswith("word/media/")]) == 3)
    ok("Word: legendas com o estilo Legenda", 'w:val="Caption"' in docw and "Figura 2: Hierarquia" in docw)
    ok("Word: sem travessões", "—" not in docw and "–" not in docw)

    # ---- tela estreita ----
    pg.set_viewport_size({"width": 400, "height": 800})
    for pag in ["inicio", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "relatorio"]:
        pg.click(f'nav button[data-pagina="{pag}"]')
        larg = pg.evaluate("document.documentElement.scrollWidth")
        ok(f"Tela estreita sem rolagem lateral ({pag})", larg <= 402, larg)

    ok("15: interface em português (sem textos em inglês nos botões)", not re.search(r"\b(Save|Open|Delete|Next|Back)\b", pg.inner_text("body")))
    ok("13: nenhuma conexão externa automática", not externos, externos)
    ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados:
    print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
