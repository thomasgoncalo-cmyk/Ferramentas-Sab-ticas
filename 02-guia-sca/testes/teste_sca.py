"""Testes automáticos do Guia SCA (Playwright): critérios de aceite da spec."""
import json, tempfile, sys, pathlib, re, zipfile
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
URL = ARQ.as_uri()
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

# ---- 21: sem travessões no arquivo ----
fonte = ARQ.read_text(encoding="utf-8")
ok("Arquivo sem travessões (— e –)", "—" not in fonte and "–" not in fonte)
ok("Arquivo único, sem scripts ou estilos externos", not re.search(r'<script[^>]+src=|<link[^>]+stylesheet', fonte))

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True)
    pg = ctx.new_page()
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    pg.goto(URL)

    # ---- 5 e 6: AIDA com casos de resultado conhecido ----
    def caminhos(areas, compat, lig=None):
        return pg.evaluate("""([areas, compat, lig]) => {
            const f = lig ? (a, b) => lig.includes([a, b].sort().join('|')) : undefined;
            const r = SCA_TESTE.gerarCaminhos(areas.map(a => ({id:a[0], opcoes:a[1].map(o => ({id:o}))})), compat, f);
            return {total:r.total, cam:r.caminhos.map(c => c.opcoes.join(',') + (c.duvida ? '?' : ''))};
        }""", [areas, compat, lig])
    r = caminhos([["A", ["a1", "a2"]], ["B", ["b1", "b2"]]], {})
    ok("AIDA: 2x2 sem incompatibilidade dá 4 caminhos", r["total"] == 4 and len(r["cam"]) == 4, r)
    r = caminhos([["A", ["a1", "a2"]], ["B", ["b1", "b2"]]], {"a1|b1": "nao"})
    ok("AIDA: um par incompatível tira exatamente 1 caminho", r["cam"] == ["a1,b2", "a2,b1", "a2,b2"], r)
    r = caminhos([["A", ["a1", "a2"]], ["B", ["b1", "b2"]]], {"a1|b1": "nao", "a1|b2": "nao", "a2|b1": "nao", "a2|b2": "nao"})
    ok("AIDA: tudo incompatível dá zero caminhos", r["total"] == 4 and r["cam"] == [], r)
    r = caminhos([["A", ["a1", "a2"]], ["B", ["b1", "b2"]]], {"a1|b1": "talvez"})
    ok("AIDA: par 'talvez' fica, marcado com ?", "a1,b1?" in r["cam"] and len(r["cam"]) == 4, r)
    r = caminhos([["A", ["a1", "a2"]], ["B", ["b1"]], ["C", ["c1", "c2"]]], {"a1|c1": "nao", "b1|c2": "nao", "a2|b1": "talvez"})
    ok("AIDA: 3 áreas, caso conhecido (a1,b1,c2 e a2,b1,c2 fora; a2 com dúvida)", r["total"] == 4 and r["cam"] == ["a2,b1,c1?"], r)
    r = caminhos([["A", ["a1", "a2"]], ["B", ["b1", "b2"]]], {"a1|b1": "nao"}, [])
    ok("AIDA: incompatibilidade entre áreas não ligadas é ignorada", len(r["cam"]) == 4, r)
    # força bruta: confere 200 casos aleatórios
    conferidos = pg.evaluate("""() => {
        let falhas = 0, semente = 7;
        const rnd = () => (semente = (semente * 16807) % 2147483647) / 2147483647;
        for (let t = 0; t < 200; t++){
            const n = 2 + Math.floor(rnd() * 3), areas = [];
            for (let i = 0; i < n; i++){ const k = 1 + Math.floor(rnd() * 4); areas.push({id:'A'+i, opcoes:[...Array(k)].map((_, j) => ({id:'A'+i+'o'+j}))}); }
            const ops = areas.flatMap(a => a.opcoes.map(o => o.id)), compat = {};
            for (let x = 0; x < ops.length; x++) for (let y = x + 1; y < ops.length; y++){
                if (ops[x].slice(0,2) === ops[y].slice(0,2)) continue;
                const s = rnd(); if (s < .25) compat[[ops[x], ops[y]].sort().join('|')] = 'nao'; else if (s < .35) compat[[ops[x], ops[y]].sort().join('|')] = 'talvez';
            }
            const r = SCA_TESTE.gerarCaminhos(areas, compat);
            let esperado = [[]];
            areas.forEach(a => { esperado = esperado.flatMap(e => a.opcoes.map(o => e.concat([o.id]))); });
            const viaveis = esperado.filter(e => e.every((p, i) => e.every((q, j) => j <= i || compat[[p, q].sort().join('|')] !== 'nao')));
            const comDuvida = viaveis.filter(e => e.some((p, i) => e.some((q, j) => j > i && compat[[p, q].sort().join('|')] === 'talvez'))).length;
            if (r.caminhos.length !== viaveis.length || r.caminhos.filter(c => c.duvida).length !== comDuvida) falhas++;
        }
        return falhas;
    }""")
    ok("AIDA: 200 casos aleatórios conferidos com a contagem completa", conferidos == 0, conferidos)

    # ---- 19: tela inicial enxuta ----
    abertos = pg.evaluate("[...document.querySelectorAll('#conteudo details')].filter(d => d.open).length")
    ok("Início: blocos extras fechados", abertos == 0 and pg.locator("#conteudo details").count() >= 4)
    ok("Início: boas-vindas, título e Começar", pg.locator("#cartaoComecar h2").inner_text() == "Bem-vindo ao Guia SCA"
       and pg.locator("#f_titulo").count() == 1 and "Começar pelo modo 1" in pg.inner_text("#btnEmBranco"))
    ok("Início: aviso de que a SCA não é passo a passo", "A SCA não é um passo a passo" in pg.inner_text("#cartaoComecar"))
    ok("Cabeçalho sem frase de efeito", pg.locator("header h1").inner_text() == "Guia SCA: Abordagem da Escolha Estratégica" and pg.locator("header p").count() == 0)
    pg.click("#cartaoAutores summary")
    aut = pg.inner_text("#cartaoAutores")
    ok("18: Luckman (1967) como artigo original, com DOI", "LUCKMAN" in aut and pg.locator('#artigoOriginal a[href="https://doi.org/10.1057/jors.1967.68"]').count() == 1)
    ok("18: Friend e Jessop, Friend e Hickling e síntese", all(x in aut for x in ["FRIEND, J. K.; JESSOP", "HICKLING", "ROSENHEAD"]))
    pg.click("#sobreSCA summary")
    ok("18: faixa de autoria", "John Friend e Neil Jessop" in pg.inner_text("#faixaAutoria") and "Luckman" in pg.inner_text("#faixaAutoria"))
    ok("Figura dos 4 modos em ciclo", pg.locator("#figCiclo svg").count() == 1)

    # ---- 1: os 4 modos abrem com o estudo vazio ----
    for m in ["m1", "m2", "m3", "m4", "relatorio"]:
        pg.click(f'nav button[data-pagina="{m}"]')
        ok(f"1: {m} abre com o estudo vazio", pg.locator("#caixaErro").count() == 0 and pg.locator("main h2").count() >= 1)
    pg.click('nav button[data-pagina="m2"]')
    ok("Modo 2 sem foco explica o que fazer", "Escolher o foco no modo 1" in pg.inner_text("#semFoco"))

    # ---- 20 e 17: explicação por modo ----
    for m in ["m1", "m2", "m3", "m4"]:
        pg.click(f'nav button[data-pagina="{m}"]')
        ex = pg.locator(f"#mais_{m}")
        txt = ex.inner_text() if ex.count() else ""
        pg.click(f"#mais_{m} summary"); txt = ex.inner_text()
        ok(f"20: {m}: 'O que é esta etapa?' e explicação fechada com 4 pontos",
           "O que é esta etapa?" in pg.inner_text("main .explica")
           and all(x in txt for x in ["Para que serve:", "Como fazer:", "Cuidado:"]) and txt.count(":") >= 4)
        ok(f"17: {m}: pergunta-guia, nome técnico e passos com selo", pg.locator("main .guia").count() >= 1 and pg.locator("main .nomeTec").count() == 1
           and pg.locator("main .bloco .selo").count() >= 1 if m != "m2" else True)
    pg.reload()
    ok("Explicação detalhada começa fechada", pg.evaluate("!document.querySelector('#mais_m1') || !document.querySelector('#mais_m1').open"))

    # ---- 2, 3, 4: modo 1 ----
    pg.click("#btnEmBranco")
    for i in range(4): pg.click("#btnAddArea")
    dados = [("LOCAL", "Onde instalar?"), ("MODELO", "Como coletar?"), ("PARC", "Construir ecoponto no centro"), ("PRAZO", "Quando?")]
    for i, (r_, p_) in enumerate(dados, 1):
        pg.fill(f"#a_rot_{i}", r_); pg.fill(f"#a_perg_{i}", p_)
    ok("Aviso quando a pergunta parece solução", "parece uma solução" in pg.inner_text("#avisoSol_3") and pg.inner_text("#avisoSol_1") == "")
    pg.fill("#a_perg_3", "Com quem operar?")
    ok("Aviso some quando vira pergunta", pg.inner_text("#avisoSol_3") == "")
    pg.check("#a_urg_1"); pg.check("#a_imp_1"); pg.check("#a_imp_2")
    ok("3: mapa com 4 perguntas", pg.locator("#mapaM1 circle.no").count() == 4)
    ok("3: urgente e importante destacados", pg.locator("#mapaM1 circle.no.urgente").count() == 1 and pg.locator("#mapaM1 circle.no.importante").count() == 2)
    pg.click('[data-lig="1-2"]'); pg.click('[data-lig="2-3"]')
    ok("2: ligação é simétrica", pg.get_attribute('[data-lig="2-1"]', "aria-pressed") == "true")
    ok("3: mapa redesenhado com as ligações", pg.locator("#mapaM1 line.lig").count() == 2)
    ok("4: sugestão de foco (3 ou mais perguntas)", "LOCAL, MODELO, PARC" in pg.inner_text("#sugestaoFoco"))
    pg.click("#btnSugestao")
    ok("4: usar sugestão marca o foco", all(pg.is_checked(f"#foco_{i}") for i in [1, 2, 3]) and not pg.is_checked("#foco_4"))
    ok("Foco pronto (avisos ok)", "Foco pronto" in pg.inner_text("#avisosFoco"))
    ok("3: anel do foco no mapa", pg.locator("#mapaM1 circle.foco").count() == 3)
    pg.check("#foco_4")
    ok("4: aviso de pergunta desligada do foco", "PRAZO não está ligada" in pg.inner_text("#avisosFoco"))
    pg.click("#btnAddArea"); pg.fill("#a_rot_5", "EXTRA"); pg.fill("#a_perg_5", "Algo mais?"); pg.click('[data-lig="5-1"]'); pg.check("#foco_5")
    ok("4: aviso de foco com mais de 4 perguntas", "O foco tem 5 perguntas" in pg.inner_text("#avisosFoco"))
    pg.uncheck("#foco_5"); pg.uncheck("#foco_4")
    ok("Modo 1 completo (bolinha verde)", "completo" in pg.get_attribute('nav button[data-pagina="m1"] .bola', "class"))

    # ---- modo 2 ----
    pg.click('nav button[data-pagina="m2"]')
    ok("Modo 2 mostra só as perguntas do foco", pg.locator("[data-foco]").count() == 3)
    ok("Tabela de incompatibilidades só aparece com respostas", pg.locator("table.incomp").count() == 0)
    for na, n in [(1, 2), (2, 2), (3, 3)]:
        for k in range(n): pg.click(f'[data-add-op="{na}"]')
        for k in range(1, n + 1): pg.fill(f"#op_{na}_{k}", f"R{na}{k}")
    ok("Uma pergunta só no máximo 5 respostas (botão)", pg.locator('[data-add-op="3"]').is_enabled())
    ok("Tabelas só para pares ligados (2 pares)", pg.locator("table.incomp").count() == 2)
    ok("Contagem: 12 combinações, 12 possíveis", "12 combinações no total → 12 possíveis (0 com dúvida)" in pg.inner_text("#contagem"))
    pg.click('[data-cel="1.1-2.1"]')
    ok("Clique marca 'não combina'", "nao" in pg.get_attribute('[data-cel="1.1-2.1"]', "class"))
    ok("5: caminhos sem o par incompatível (9)", "→ 9 possíveis" in pg.inner_text("#contagem"))
    pg.click('[data-cel="2.2-3.3"]'); pg.click('[data-cel="2.2-3.3"]')
    ok("6: 'talvez' gera caminhos com ?", "talvez" in pg.get_attribute('[data-cel="2.2-3.3"]', "class") and "(2 com dúvida)" in pg.inner_text("#contagem")
       and pg.locator("#tabCaminhos .marca-duvida").count() == 2)
    for c in ["1.1-2.2", "1.2-2.1", "1.2-2.2"]: pg.click(f'[data-cel="{c}"]')
    ok("5: zero caminhos possíveis, com aviso do que fazer", "→ 0 possíveis" in pg.inner_text("#contagem") and "marcar algum par como “talvez”" in pg.inner_text("#semCaminho"))
    for c in ["1.1-2.2", "1.2-2.1", "1.2-2.2"]:
        pg.click(f'[data-cel="{c}"]'); pg.click(f'[data-cel="{c}"]')
    ok("Voltar para 'combina' devolve os caminhos", "→ 9 possíveis" in pg.inner_text("#contagem"), pg.inner_text("#contagem"))
    ok("Modo 2 completo", "completo" in pg.get_attribute('nav button[data-pagina="m2"] .bola', "class"))

    # ---- 7 e 8: modo 3 ----
    pg.click('nav button[data-pagina="m3"]')
    pg.click("#btnAddCrit"); pg.fill("#cr_nome_1", "Custo"); pg.click("#btnAddCrit"); pg.fill("#cr_nome_2", "Impacto social")
    pg.check("#fin_1"); pg.check("#fin_2")
    ok("Lista curta: 2 escolhidos", "2 caminhos escolhidos" in pg.inner_text("#contaFin"))
    pg.check("#fin_3"); pg.check("#fin_4"); pg.check("#fin_5")
    ok("Lista curta: no máximo 5", pg.is_disabled("#fin_6"))
    pg.uncheck("#fin_5"); pg.uncheck("#fin_4"); pg.uncheck("#fin_3")
    opcoes = pg.eval_on_selector("#nota_1_1", "s => [...s.options].map(o => o.text)")
    ok("7: escala verbal de 5 pontos", opcoes[1:] == ["muito ruim", "ruim", "regular", "bom", "muito bom"])
    pg.select_option("#nota_1_1", "4"); pg.select_option("#nota_1_2", "2"); pg.select_option("#nota_2_1", "5"); pg.select_option("#nota_2_2", "3")
    pg.fill("#com_1_1", "comentário fictício")
    ok("7: quadro da avaliação sem soma nem pesos", "bom" in pg.inner_text("#quadroAval") and "Total" not in pg.inner_text("#quadroAval") and "peso" not in pg.inner_text("#quadroAval").lower())
    ok("7: frente a frente com dois caminhos", pg.locator("#frA").count() == 1 and pg.locator('[data-fr="1"] [data-melhor]').count() == 3)
    pg.click('[data-fr="1"] [data-melhor="a"]'); pg.select_option("#conf_1", "alguma")
    ok("7: frente a frente registra vantagem", pg.get_attribute('[data-fr="1"] [data-melhor="a"]', "aria-pressed") == "true")
    pg.click("#btnAddInc"); pg.click('[data-inc="1"] [data-tipo="UV"]')
    ok("8: incerteza UV sugere consultar quem decide", "Consultar quem decide" in pg.inner_text("#sug_1"))
    pg.click('[data-inc="1"] [data-tipo="UE"]')
    ok("8: tipo UE sugere pesquisar", "Pesquisar ou levantar dados" in pg.inner_text("#sug_1"))
    pg.fill("#inc_desc_1", "Quanto custa a opção fictícia?"); pg.select_option("#inc_imp_1", "alta")
    pg.select_option("#inc_area_1", label="MODELO: Como coletar?")
    pg.click("#btnAddInc"); pg.click('[data-inc="2"] [data-tipo="UR"]')
    ok("8: tipo UR sugere coordenar", "coordenar com os outros decisores" in pg.inner_text("#sug_2"))
    pg.fill("#inc_desc_2", "Depende do órgão estadual fictício"); pg.select_option("#inc_imp_2", "media")
    ok("Siglas explicadas no modo 3", all(x in pg.inner_text("main") for x in ["UE: “Falta informação”", "UV: “Falta clareza sobre prioridades”", "UR: “Depende de outras decisões”"]))
    ok("Modo 3 completo", "completo" in pg.get_attribute('nav button[data-pagina="m3"] .bola', "class"))

    # ---- 9: modo 4 ----
    pg.click('nav button[data-pagina="m4"]')
    ok("9: pacote com as 4 colunas", all(pg.locator(f"#pk_{c}_1").count() == 1 for c in ["agora", "investigar", "depois", "contingencia"]))
    ok("Resumo: 1 incerteza alta sem investigação", pg.inner_text("#resAltas b") == "1")
    pg.click("#btnPuxar")
    ok("9: incertezas trazidas para 'Investigar antes' na linha certa", "Quanto custa a opção fictícia?" in pg.input_value("#pk_investigar_2")
       and "Depende do órgão estadual fictício" in pg.input_value("#pk_investigar_6"))
    ok("Resumo: nenhuma incerteza alta sem investigação", pg.inner_text("#resAltas b") == "0")
    ok("Botão indica que já trouxe todas", pg.is_disabled("#btnPuxar"))
    pg.fill("#pk_agora_1", "Decisão fictícia agora"); pg.fill("#pk_depois_2", "Adiar fictício"); pg.fill("#pk_rever_2", "2027-05-01")
    pg.fill("#pk_agora_3", "Outra decisão fictícia")
    ok("Responsáveis só para linhas preenchidas", pg.locator("#responsaveis tbody tr").count() == 4)
    for r_ in [1, 2, 3, 6]: pg.fill(f"#pk_resp_{r_}", "Secretaria fictícia")
    ok("Resumo: 2 agora e 1 depois", pg.inner_text("#resAgora b") == "2" and pg.inner_text("#resDepois b") == "1")
    ok("Modo 4 completo", "completo" in pg.get_attribute('nav button[data-pagina="m4"] .bola', "class"))

    # ---- 10: apagar algo usado em outro modo ----
    pg.click('nav button[data-pagina="m1"]')
    pg.click('[data-remover-area="1"]')
    msg = pg.inner_text("#modalMsg")
    ok("10: apagar pergunta usada avisa o que será afetado", all(x in msg for x in ["respostas possíveis", "foco", "lista curta", "pacote"]), msg)
    pg.click("#modalCancelar")
    ok("10: cancelar não apaga nada", pg.locator(".area").count() == 5)
    pg.click('nav button[data-pagina="m2"]'); pg.click('[data-remover-op="1_1"]')
    ok("10: apagar resposta usada avisa", "não combina" in pg.inner_text("#modalMsg") and "lista curta" in pg.inner_text("#modalMsg"))
    pg.click("#modalCancelar")
    pg.click('nav button[data-pagina="m3"]'); pg.click('[data-remover-crit="1"]')
    ok("10: apagar critério com avaliações avisa", "apaga as avaliações" in pg.inner_text("#modalMsg"))
    pg.click("#modalCancelar")
    pg.click('nav button[data-pagina="m1"]'); pg.click('[data-remover-area="5"]'); pg.click("#modalOk")
    ok("Apagar pergunta sem uso funciona", pg.locator(".area").count() == 4)

    # ---- 12: guarda automática e arquivo ----
    pg.wait_for_timeout(500)
    est = json.loads(pg.evaluate("localStorage.getItem('guia-sca-estudo')"))
    ok("12: guarda automática no navegador", len(est["areas"]) == 4 and len(est["foco"]) == 3 and len(est["incertezas"]) == 2)
    pg.click('nav button[data-pagina="relatorio"]'); pg.fill("#f_autor", "Autor Fictício"); pg.wait_for_timeout(500)
    ok("Nome do autor fora da guarda automática", "Autor Fictício" not in pg.evaluate("localStorage.getItem('guia-sca-estudo')"))
    pg.reload()
    pg.click('nav button[data-pagina="m2"]')
    ok("12: estudo volta ao reabrir a página", "→ 9 possíveis" in pg.inner_text("#contagem"))
    with pg.expect_download() as dl:
        pg.click("#btnSalvar")
    ok("Arquivo .sca.json", dl.value.suggested_filename.endswith(".sca.json"))
    salvo = json.load(open(dl.value.path(), encoding="utf-8"))
    salvo["areas"][0]["urgente"] = "<script>"; salvo["compat"]["x|y"] = "nao"; salvo["incertezas"][0]["tipo"] = "XX"
    caminho = tempfile.gettempdir() + "/sca.json"; json.dump(salvo, open(caminho, "w"))
    pg.click("#btnApagar"); pg.click("#modalOk")
    ok("Apagar dados deste navegador", pg.evaluate("localStorage.getItem('guia-sca-estudo')") is None)
    pg.set_input_files("#arquivo", caminho); pg.wait_for_timeout(400)
    est = json.loads(pg.evaluate("localStorage.getItem('guia-sca-estudo')"))
    ok("12: abrir arquivo recupera o estudo", len(est["areas"]) == 4 and len(est["finalistas"]) == 2)
    ok("Valores inválidos no arquivo são descartados", est["areas"][0]["urgente"] is False and "x|y" not in est["compat"] and est["incertezas"][0]["tipo"] == "")
    pg.set_input_files("#arquivo", str(ARQ)); pg.click("#modalOk"); pg.wait_for_timeout(300)
    ok("Arquivo errado mostra mensagem", "Não foi possível abrir" in pg.inner_text("#modalMsg")); pg.click("#modalOk")

    # ---- 11: relatório incompleto lista pendências ----
    pg.click("#btnNovo"); pg.click("#modalOk")
    pg.click('nav button[data-pagina="relatorio"]')
    rel = pg.inner_text("#relatorio")
    ok("11: relatório sai com o estudo vazio e lista pendências", "6. Quadro de pendências" in rel and "Pelo menos 2 perguntas" in rel)

    # ---- 15: exemplo preenche os 4 modos ----
    pg.click("#btnExemplo")
    ok("15: exemplo com os 4 modos preenchidos", all("completo" in pg.get_attribute(f'nav button[data-pagina="m{i}"] .bola', "class") for i in range(1, 5)))
    pg.click('nav button[data-pagina="m2"]')
    ok("Exemplo: 18 combinações, 6 possíveis, 2 com dúvida", "18 combinações no total → 6 possíveis (2 com dúvida)" in pg.inner_text("#contagem"))
    pg.click('nav button[data-pagina="m1"]')
    ok("Exemplo: sugestão de foco coincide com o foco escolhido", pg.locator("#btnSugestao").count() == 0 and "LOCAL, MODELO, PARCERIA" in pg.inner_text("#sugestaoFoco"))
    pg.click('nav button[data-pagina="relatorio"]')
    rel = pg.inner_text("#relatorio")
    ok("Relatório: capítulos dos 4 modos", all(x in rel for x in ["2. Moldar", "3. Desenhar", "4. Comparar", "5. Escolher"]))
    ok("Relatório: 'Proposto por' em cada capítulo", rel.count("Proposto por:") >= 5)
    ok("Relatório: nomes técnicos", all(x in rel for x in ["Área de decisão", "Esquemas viáveis", "UE", "Pacote de compromissos"]))
    ok("Relatório: figuras e tabelas numeradas", "Figura 2: Grafo de decisão" in rel and "Tabela 1:" in rel)
    ok("Relatório do exemplo sem pendências", "Não há pendências." in rel)
    ok("Relatório: referências com DOI de Luckman", "DOI: 10.1057/jors.1967.68" in rel)
    ok("Relatório: data de revisitar em formato brasileiro", "Revisitar em: 30/06/2027" in rel)

    # ---- mapa: nenhum círculo cortado nem em cima da legenda, com 2 a 8 perguntas ----
    cabe = pg.evaluate("""() => {
      const antes = estado, r = [];
      for (let n = 2; n <= 8; n++) {
        const as = Array.from({length:n}, (_, i) => ({...exemplo().areas[0], id:"t" + i, urgente:true}));
        estado = {...exemplo(), areas:as, ligacoes:[], foco:as.map(a => a.id)};
        const d = document.createElement("div"); d.innerHTML = mapaSVG();
        const h = d.firstChild.viewBox.baseVal.height;
        r.push([...d.querySelectorAll("circle.foco")].every(c => +c.getAttribute("cy") - +c.getAttribute("r") >= 2 && +c.getAttribute("cy") + +c.getAttribute("r") <= h - 27) && d.querySelectorAll("circle.foco").length === n);
      }
      estado = antes; return r; }""")
    ok("mapa: círculos inteiros com 2 a 8 perguntas", len(cabe) == 7 and all(cabe), cabe)

    # ---- 11: Word ----
    with pg.expect_download() as dlw:
        pg.click("#btnWord")
    ok("Word: nome termina em -relatorio.docx", dlw.value.suggested_filename.endswith("-relatorio.docx"), dlw.value.suggested_filename)
    zw = zipfile.ZipFile(dlw.value.path())
    docw = zw.read("word/document.xml").decode("utf-8")
    ok("Word: zip íntegro", zw.testzip() is None)
    ok("Word: Título 1 e Título 2", 'w:val="Heading1"' in docw and 'w:val="Heading2"' in docw)
    ok("Word: tabelas de verdade", docw.count("<w:tbl>") == pg.locator("#relatorio table").count(), docw.count("<w:tbl>"))
    ok("Word: as 2 figuras como imagens", len([n for n in zw.namelist() if n.startswith("word/media/")]) == 2)
    ok("Word: legendas com o estilo Legenda", 'w:val="Caption"' in docw and "Figura 2: Grafo de decisão" in docw)
    ok("Word: sem travessões", "—" not in docw and "–" not in docw)

    # ---- tela estreita ----
    pg.set_viewport_size({"width": 400, "height": 800})
    for pag in ["inicio", "m1", "m2", "m3", "m4", "relatorio"]:
        pg.click(f'nav button[data-pagina="{pag}"]')
        larg = pg.evaluate("document.documentElement.scrollWidth")
        ok(f"Tela estreita sem rolagem lateral ({pag})", larg <= 402, larg)

    ok("16: interface em português (sem textos em inglês nos botões)", not re.search(r"\b(Save|Open|Delete|Next|Back)\b", pg.inner_text("body")))
    ok("14: nenhuma conexão externa automática", not externos, externos)
    ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados:
    print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
