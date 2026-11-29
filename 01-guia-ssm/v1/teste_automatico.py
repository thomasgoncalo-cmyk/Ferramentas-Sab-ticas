import json, sys, pathlib
from playwright.sync_api import sync_playwright
url = pathlib.Path(sys.argv[1]).resolve().as_uri()
ok = []
def check(nome, cond):
    ok.append(cond); print(("OK   " if cond else "FALHA"), nome)
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(accept_downloads=True)
    erros=[]; pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("dialog", lambda d: d.accept(d.default_value if d.type=="prompt" else None) if d.type!="prompt" else d.accept("Visão nova"))
    pg.goto(url)
    check("abre sem erros", not erros)
    check("interface em português", "Situação-problema" in pg.content())
    # criar perspectiva
    pg.click("#btnAddPersp"); check("criar perspectiva", pg.locator(".aba").count()==2)
    pg.fill("#f_P","servir refeições"); pg.fill("#f_A","equipe")
    d = pg.inner_text("#defraiz")
    check("definição atualiza na hora", d=="Um sistema, operado por equipe, para servir refeições.")
    av = pg.inner_text("#avisos")
    check("aviso T vazia", "transformação (T) está vazia" in av)
    check("aviso W vazio", "visão de mundo (W) está vazia" in av)
    pg.fill("#f_Tin","x"); check("aviso T sem saída", "sem saída" in pg.inner_text("#avisos"))
    # edição manual protegida
    pg.click("#btnEditarDef"); pg.fill("#txtDef","Meu texto."); pg.click("#btnSalvarDef")
    pg.fill("#f_Q","cardápio")
    check("texto manual preservado", pg.inner_text("#defraiz")=="Meu texto.")
    check("aviso de campos mudados", "mudaram depois" in pg.inner_text("#avisos"))
    # renomear e excluir
    pg.click("#btnRenomear"); check("renomear", "Visão nova" in pg.inner_text("#abas"))
    pg.click("#btnExcluir"); check("excluir", pg.locator(".aba").count()==1)
    # exemplo
    pg.click("#btnExemplo")
    check("exemplo com 3 perspectivas", pg.locator(".aba").count()==3)
    check("tabela com 3 colunas", pg.locator("#tabela thead th").count()==4)
    check("exemplo sem avisos", "Tudo preenchido" in pg.inner_text("#avisos"))
    check("cores na definição", pg.locator("#defraiz .trecho").count()>=10)
    antes = pg.evaluate("JSON.stringify(estado)")
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    caminho = dl.value.path(); check("nome do arquivo", dl.value.suggested_filename.endswith(".ssm.json"))
    pg.click("#btnNovo"); check("novo limpa", pg.locator(".aba").count()==1)
    pg.set_input_files("#arquivo", caminho); pg.wait_for_timeout(300)
    depois = pg.evaluate("JSON.stringify(estado)")
    check("salvar e reabrir idêntico", json.loads(antes)==json.loads(depois))
    pg.screenshot(path="/home/claude/testes/tela.png", full_page=True)
    pg.emulate_media(media="print"); pg.pdf(path="/home/claude/testes/impressao.pdf")
    pg.screenshot(path="/home/claude/testes/impressao.png", full_page=True)
    check("sem erros de JavaScript", not erros)
    # sem requisições externas
    b.close()
print(f"\n{sum(ok)}/{len(ok)} testes passaram")
