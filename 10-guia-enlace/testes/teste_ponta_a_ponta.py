"""Teste de ponta a ponta do Guia Enlace Causal (Playwright).

Preenche pela tela, do zero, um caso fictício novo (uma horta comunitária que
parou de crescer), passa pelas 7 etapas, gera o relatório em PDF e em Word e
guarda imagens das telas. Mostra que a ferramenta serve para qualquer caso, e
não só para o exemplo.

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

FATORES = ["comida colhida", "interesse do bairro", "espera por ferramentas", "satisfação dos voluntários", "reuniões de organização", "chuva", "cor da cerca"]
# de, para, sentido, demora, certeza (1 é o fator central, "voluntários ativos")
SETAS = [(1, 2, "mais", 0, "dados"), (2, 3, "mais", 0, "experiencia"), (3, 1, "mais", 0, "experiencia"), (1, 4, "mais", 1, "dados"), (4, 5, "menos", 0, "experiencia"), (5, 1, "mais", 0, "palpite"), (4, 6, "mais", 1, "experiencia"), (6, 4, "menos", 0, "palpite"), (7, 2, "mais", 1, "dados")]

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    ctx = nav.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}, locale="pt-BR", device_scale_factor=1.5)
    pg = ctx.new_page(); erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    ir = lambda p: pg.click(f'nav button[data-pagina="{p}"]')
    foto = lambda n: pg.screenshot(path=str(SAIDA / n), full_page=True)
    pg.goto(ARQ.as_uri()); foto("01-inicio.png")
    pg.fill("#f_titulo", "Por que a horta da Vila Serena parou de crescer? (caso fictício)"); pg.click("#btnEmBranco")

    pg.fill("#c_problema", "A horta comunitária ganhava voluntários todo mês. Agora entra gente nova e sai gente antiga, e o número não sobe mais.")
    pg.fill("#c_central", "voluntários ativos"); pg.fill("#tent_nova", "Fazer mais divulgação no bairro"); pg.click("#btnAddTent"); pg.fill("#tentd_1", "Veio mais gente, que ficou pouco tempo.")
    pg.fill("#p_atras", "3"); pg.fill("#p_frente", "2"); pg.select_option("#p_unidade", "ano")
    for x in ["Voluntários antigos", "Voluntários novos", "Coordenação da horta"]: pg.fill("#part_novo", x); pg.click("#btnAddPart")
    pg.click("#modo_grupo"); pg.click("#modo_entrevistas"); ok("Etapa 1 completa", "completo" in bola(pg, "e1")); foto("02-etapa1.png")

    ir("e2"); pg.click('[data-forma="estaciona"]'); pg.select_option("#s_teme", "desce2"); pg.select_option("#s_deseja", "sobe"); pg.click('[data-fonte="dados"]'); pg.fill("#c_fonteObs", "lista de presença"); ok("Etapa 2 completa", "completo" in bola(pg, "e2")); foto("03-etapa2.png")

    ir("e3"); pg.fill("#novos", "\n".join(FATORES)); pg.click("#btnAddFatores")
    for n in range(2, 8): pg.click(f'[data-faz="{n}-sim"]')
    pg.click('[data-faz="8-nao"]'); pg.check("#ext_7"); ok("Etapa 3 completa", "completo" in bola(pg, "e3")); foto("04-etapa3.png")

    ir("e4"); ids = {f["num"]: f["id"] for f in pg.evaluate("ENLACE_TESTE.estado().fatores")}
    for a, b, s, d, c in SETAS:
        pg.select_option("#foco_sel", ids[a]); pg.select_option("#sefeito_sel", ids[b]); pg.click("#sefeito_" + s)
        if d: pg.check("#sefeito_demora")
        pg.select_option("#sefeito_certeza", c); pg.click("#sefeito_add"); pg.wait_for_timeout(30)
    pg.select_option("#foco_sel", ids[1]); ok("Etapa 4 completa", "completo" in bola(pg, "e4")); foto("05-etapa4.png")

    ir("e5"); l = [(c["reforca"], c["demora"], [int(k) for k in pg.evaluate("ids => ids.map(i => ENLACE_TESTE.estado().fatores.filter(f => f.id === i)[0].num)", c["ids"])]) for c in pg.evaluate("ENLACE_TESTE.analise().ciclos.lista")]
    ok("Etapa 5: ciclos conferidos à mão", l == [(False, True, [4, 6]), (True, False, [1, 2, 3]), (False, True, [1, 4, 5])], l)
    for i, n in enumerate(["Reunir para organizar", "Horta que chama gente", "Fila das ferramentas"], 1): pg.click(f'[data-sentido="{i}-sim"]'); pg.fill(f"#cn_{i}", n)
    pg.fill("#meta_1", "Ninguém esperar mais de dez minutos. Meta da coordenação."); pg.click('[data-tipo="2-virtuoso"]'); pg.fill("#meta_3", "Quantos voluntários as ferramentas atendem. Ninguém definiu.")
    ok("Etapa 5 completa", "completo" in bola(pg, "e5")); ok("Etapa 5: siglas na ordem dos nomes", pg.evaluate("ENLACE_TESTE.ciclos()") == ["B1 Reunir para organizar", "R1 Horta que chama gente", "B2 Fila das ferramentas"]); foto("06-etapa5.png")

    ir("e6"); ok("Etapa 6: a linha combina com os ciclos", pg.locator("#formaOk").count() == 1)
    ok("Etapa 6: reconhece o limite ao sucesso, e só ele", [p["tipo"] for p in pg.evaluate("ENLACE_TESTE.analise().padroes")] == ["limite"]); pg.click('[data-resp="1-sim"]')
    pg.click("#btnComeco"); pg.fill("#c_explicacao", pg.input_value("#c_explicacao") + "a colheita chama gente (R1), mas faltam ferramentas. A espera cansa os voluntários, e eles saem (B2)."); pg.fill("#c_errado", "Se quem saiu disser que o motivo foi outro."); pg.fill("#expl_1", "A divulgação empurra R1, e o freio B2 aperta mais.")
    ok("Etapa 6 completa", "completo" in bola(pg, "e6")); foto("07-etapa6.png")

    ir("e7")
    for i, (t, tipo, alvo, m) in enumerate([("Fazer um rodízio de horários para usar as ferramentas", "regra", f"s:{ids[1]}>{ids[4]}", "diminuir"), ("Fazer mais divulgação", "numero", f"f:{ids[3]}", "aumentar")], 1):
        pg.fill("#a_nova", t); pg.click("#btnAddAcao"); pg.select_option(f"#a_tipo_{i}", tipo); pg.select_option(f"#a_alvo_{i}", alvo); pg.click(f'[data-mudanca="{i}-{m}"]')
    t1, t2 = pg.inner_text('[data-efeitos="1"]'), pg.inner_text('[data-efeitos="2"]')
    ok("Etapa 7: efeitos conferidos à mão", "4. espera por ferramentas: pode diminuir" in t1 and "1. voluntários ativos: pode aumentar (4 → 5 → 1)" in t1 and "4. espera por ferramentas: pode aumentar, com demora" in t2 and "5. satisfação dos voluntários: pode diminuir" in t2, t1 + t2)
    pg.fill("#a_col_1", "Alguns não podem nos horários do rodízio."); pg.fill("#a_col_2", "A fila das ferramentas aumenta."); pg.click("#a_esc_1"); pg.fill("#a_passo_1", "Montar a escala com os voluntários"); pg.fill("#a_resp_1", "Coordenação da horta"); pg.fill("#a_prazo_1", "em um mês"); pg.select_option("#a_acomp_1", ids[5]); pg.click('[data-confere="1-muda"]')
    ok("Etapa 7 completa", "completo" in bola(pg, "e7")); foto("08-etapa7.png")

    ir("relatorio"); pg.fill("#f_inst", "Associação da Vila Serena (fictícia)"); t = pg.inner_text("#relatorio"); foto("09-relatorio.png")
    ok("Relatório sem pendências", "Não há pendências" in t, t[t.find("10. Quadro"):][:400]); ok("Relatório é só do caso novo, sem nada do exemplo", not any(x in t for x in ["Telhas", "máquina", "conserto de emergência", "horas extras"]))
    pg.pdf(path=str(SAIDA / "relatorio-teste.pdf"), prefer_css_page_size=True, format="A4", print_background=True)
    with pg.expect_download() as dl: pg.click("#btnWord")
    dl.value.save_as(SAIDA / "relatorio-teste.docx"); ok("Word íntegro", zipfile.ZipFile(SAIDA / "relatorio-teste.docx").testzip() is None)
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    dl.value.save_as(SAIDA / "estudo-teste.enlace.json")
    ok("Nenhuma conexão externa", not externos, externos); ok("Sem erros de JavaScript", not erros, erros)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, passou, extra in resultados: print(("✔ " if passou else "✘ ") + nome + ("" if passou else f"   → {extra}"))
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} testes aprovados")
sys.exit(1 if falhas else 0)
