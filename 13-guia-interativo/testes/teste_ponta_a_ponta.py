"""Teste de ponta a ponta do Guia Planejamento Interativo (Playwright).

Preenche pela tela, do zero, um caso fictício novo (o mercado público de uma
cidade pequena), passa pelas 7 etapas, conserta um prazo que não cabe, gera o
relatório em PDF e em Word e guarda imagens das telas. Mostra que a ferramenta
serve para qualquer assunto.

Uso: python teste_ponta_a_ponta.py [pasta-de-saida]
"""
import sys, pathlib, zipfile
from playwright.sync_api import sync_playwright

ARQ = (pathlib.Path(__file__).resolve().parent.parent / "index.html")
SAIDA = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent / "saida")
SAIDA.mkdir(parents=True, exist_ok=True)
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))
def bola(pg, p): return pg.get_attribute(f'nav button[data-pagina="{p}"] .bola', "class")

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}, locale="pt-BR", device_scale_factor=1.5)
    pg = ctx.new_page(); pg.set_default_timeout(8000); erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]'); op = lambda x: pg.click(f'[data-op="{x}"]'); txt = lambda s: pg.inner_text(s); ha = lambda s: pg.locator(s).count() > 0
    foto = lambda n: pg.screenshot(path=str(SAIDA / n), full_page=True)
    falta = lambda i: pg.evaluate(f"itensEtapa('e{i}').filter(x => !x[1]).map(x => x[0])")
    def mais(k, *l): pg.fill(f"#{k}_novo", "\n".join(l)); pg.click(f"#btnAdd_{k}")
    def fim(i, nome): ok(f"Etapa {i} completa", "completo" in bola(pg, f"e{i}"), falta(i)); foto(nome)
    pg.goto(ARQ.as_uri()); foto("01-inicio.png")
    pg.fill("#f_titulo", "O mercado público de Olho d'Água, refeito hoje (caso fictício)"); pg.click("#btnEmBranco")

    pg.fill("#c_sistema", "O mercado público: as bancas, o prédio, a limpeza e a administração."); pg.fill("#c_fora", "A feira de sábado, na praça."); pg.fill("#c_maior", "O centro da cidade e os sítios que produzem alimento.")
    mais("passo", "O feirante descarrega na rua", "Monta a banca", "O freguês compra", "A sobra vai para o lixo")
    mais("afet", "Feirantes", "Fregueses", "Equipe de limpeza")
    for n, p in [(1, "desenha"), (2, "comenta"), (3, "ainda")]: op(f"afet_part_{n}-{p}")
    mais("med", "Bancas abertas"); pg.fill("#med_hoje_1", "40"); pg.fill("#med_un_1", "bancas"); fim(1, "02-etapa1.png")

    ir("e2"); mais("obst", "Ninguém responde pelo prédio"); op("obst_tipo_1-regra"); pg.select_option("#c_anos", "4")
    pg.select_option("#proj_dir_1", "cai"); pg.fill("#proj_taxa_1", "50"); pg.select_option("#proj_modo_1", "pct"); pg.select_option("#proj_lado_1", "min"); pg.fill("#proj_lim_1", "10")
    # à mão: 40, 20, 10, 5, 2,5. O limite de 10 é cruzado no ano 3, e não no 2, quando é só atingido
    ok("Conferido à mão: 2,5 bancas em 4 anos, limite cruzado no ano 3", "2,50 bancas" in txt("#frase_1") and "cruzado no ano 3" in txt("#frase_1"), txt("#frase_1"))
    mais("amea", "O mercado fecha por falta de bancas"); op("amea_med_1-1"); op("amea_obst_1-1"); pg.click("#btnCenario"); fim(2, "03-etapa2.png")

    ir("e3"); pg.fill("#c_missao", "Pôr comida fresca dos sítios de Olho d'Água na mesa da cidade.")
    for q in ["unica", "medir", "todos", "anima"]: op(f"missao_{q}-sim")
    mais("qual", "A comida não estraga", "Alguém responde pelo prédio", "Nada vai para o lixo")
    mais("peca", "Câmara fria de uso comum", "Gestão eleita pelos feirantes, com contas no mural", "Sobra vira adubo para os sítios")
    for n, a in [(1, "instalacoes"), (2, "gestao"), (3, "externas")]: pg.select_option(f"#peca_area_{n}", a); op(f"peca_qual_{n}-Q{n}"); op(f"peca_tec_{n}-sim"); op(f"peca_viavel_{n}-sim")
    op("impede_D1_A1"); op("impede_D2_A1"); pg.fill("#c_aprende", "Toda mudança é testada por um mês e discutida na reunião das bancas."); pg.click("#btnVersao"); pg.fill("#versao_c_1", "Os fregueses pediram horário até a noite."); fim(3, "04-etapa3.png")

    ir("e4"); mais("lac", "Conservação", "Gestão", "Sobra")
    for n, (h, s, i, p) in enumerate([("Gelo em caixas", "Gelo em caixas", "Câmara fria para todos", "9"), ("Ninguém responde", "Ninguém responde", "Gestão eleita", "3"), ("Vai para o lixo", "Vai para o lixo", "Vira adubo", "12")], 1):
        op(f"lac_peca_{n}-D{n}"); pg.fill(f"#lac_hoje_{n}", h); pg.fill(f"#lac_nada_{n}", s); pg.fill(f"#lac_ideal_{n}", i); pg.fill(f"#lac_prazo_{n}", p)
    op("lac_fechar_3-perto"); pg.fill("#lac_ate_3", "metade da sobra"); fim(4, "05-etapa4.png")

    ir("e5"); mais("meio", "Eleger a gestão", "Comprar a câmara fria", "Combinar a coleta da sobra", "Alugar um caminhão frigorífico")
    for n, (t, l) in enumerate([("acao", 2), ("projeto", 1), ("pratica", 3), ("acao", 1)], 1):
        pg.select_option(f"#meio_tipo_{n}", t); op(f"meio_lac_{n}-L{l}"); op(f"meio_sit_{n}-" + ("desc" if n == 4 else "esc"))
    pg.fill("#meio_motivo_4", "O aluguel de um ano paga a câmara")
    pg.fill("#meses_M1", "4"); pg.fill("#meses_M2", "6"); pg.fill("#meses_M3", "2"); op("antes_M2-M1"); op("antes_M3-M1")
    # à mão: a gestão leva 4 e a lacuna 2 pede 3. A câmara começa até 9 - 6 = 3, e a gestão até 3 - 4 = -1
    t = txt("#prazoFrase_M1"); ok("Conferido à mão: a gestão precisaria ter começado 1 mês antes de hoje", "Não cabe" in t and "1 mês antes de hoje" in t, t); foto("06-etapa5-nao-cabe.png")
    pg.fill("#meses_M1", "2"); t = txt("#prazoFrase_M1"); ok("Conferido à mão: com 2 meses, folga de 1, por causa da lacuna e da câmara", "Folga: 1 mês" in t and "L2" in t and "M2" in t, t)
    # à mão: câmara de 2 a 8, folga 1; coleta de 2 a 4, pode começar até 10, folga 8
    p = pg.evaluate("(() => { const p = INTER_TESTE.plano(); return estado.meios.filter(m => p[m.id]).map(m => [p[m.id].ini, p[m.id].fim, p[m.id].tarde, p[m.id].folga]); })()"); ok("Conferido à mão: os três prazos", p == [[0, 2, 1, 1], [2, 8, 3, 1], [2, 4, 10, 8]], p); fim(5, "07-etapa5.png")

    ir("e6"); pg.select_option("#c_nper", "2"); pg.select_option("#c_per", "6"); mais("rec", "Dinheiro", "Como cuidar de uma câmara fria"); pg.fill("#rec_un_1", "R$ mil"); pg.fill("#tem_1_p1", "30"); pg.fill("#tem_1_p2", "20")
    pg.select_option("#rec_tipo_2", "info"); op("rec_sabe_2-nao"); pg.fill("#rec_como_2", "Treino com quem vender a câmara")
    pg.click("#btnAdd_nec"); pg.select_option("#nec_meio_1", label="M2. Comprar a câmara fria"); pg.fill("#nec_1_p1", "45"); pg.fill("#nec_1_p2", "5")
    ok("Conferido à mão: o total fecha (50 e 50), mas faltam 15 no primeiro semestre", "semestre 1: 15" in txt("#avisoFalta") and "semestre 2" not in txt("#avisoFalta"), txt("#avisoFalta"))
    pg.click("#btnAdd_aj"); pg.select_option("#aj_tipo_1", "adiar"); pg.fill("#aj_nome_1", "Pagar parte da câmara no semestre 2"); pg.fill("#aj_1_p1", "-15"); pg.fill("#aj_1_p2", "15"); ok("Adiar 15 resolve os dois semestres", ha("#semFalta")); fim(6, "08-etapa6.png")

    ir("e7")
    for k, q in [("M1", "Associação dos feirantes"), ("M2", "Gestão eleita"), ("M3", "Equipe de limpeza")]:
        pg.click(f"#faz_{k} summary")
        for c, v in [("quem", q), ("onde", "Mercado"), ("efeito", "As bancas param de fechar"), ("medida", "Bancas abertas no mês"), ("aposta", "Os feirantes aceitam dividir a conta"), ("quando", "Em 6 meses"), ("senao", "Rever o desenho")]: pg.fill(f"#{c}_{k}", v)
    pg.fill("#ouvir_2", "Caixa de sugestões na entrada"); pg.fill("#ouvir_3", "Conversa no fim do turno"); pg.fill("#c_revisao", "A cada seis meses"); pg.click("#btnAdd_diario"); pg.fill("#d_texto_1", "Eleição marcada"); op("d_feito_1-parte"); op("d_efeito_1-cedo"); pg.fill("#d_porque_1", "Faltou lista de votantes"); fim(7, "09-etapa7.png")

    ir("relatorio"); pg.fill("#f_inst", "Prefeitura de Olho d'Água (fictícia)"); t = txt("#relatorio"); foto("10-relatorio.png")
    ok("Relatório sem pendências, com o meio descartado e o diário", "Não há pendências" in t and "O aluguel de um ano paga a câmara" in t and "Faltou lista de votantes" in t and "undefined" not in t)
    ok("Relatório é só do caso novo, sem nada do exemplo", not any(x in t for x in ["Serra Mansa", "leite", "queij"]))
    pg.pdf(path=str(SAIDA / "relatorio-teste.pdf"), prefer_css_page_size=True, format="A4", print_background=True)
    with pg.expect_download() as dl: pg.click("#btnWord")
    dl.value.save_as(SAIDA / "relatorio-teste.docx"); ok("Word íntegro", zipfile.ZipFile(SAIDA / "relatorio-teste.docx").testzip() is None)
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    dl.value.save_as(SAIDA / "estudo-teste.interativo.json")
    ok("Nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
