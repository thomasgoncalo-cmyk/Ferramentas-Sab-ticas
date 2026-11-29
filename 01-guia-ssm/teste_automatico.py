import json, sys, pathlib
from playwright.sync_api import sync_playwright
url = pathlib.Path(sys.argv[1]).resolve().as_uri()
img = str(pathlib.Path(sys.argv[2]).resolve())
ok=[]
def check(n,c): ok.append(bool(c)); print(("OK   " if c else "FALHA"), n)
with sync_playwright() as pw:
    b=pw.chromium.launch(); ctx=b.new_context(accept_downloads=True); pg=ctx.new_page()
    erros=[]; pg.on("pageerror",lambda e: erros.append(str(e)))
    rede=[]; pg.on("request", lambda r: rede.append(r.url) if not r.url.startswith(("file:","data:","blob:")) else None)
    dialogos=[]; pg.on("dialog", lambda d: (dialogos.append(d.type), d.accept()))
    def modal(texto=None):
        pg.wait_for_selector("#modal:not([hidden])")
        if texto is not None: pg.fill("#modalEntrada", texto)
        pg.click("#modalOk"); pg.wait_for_selector("#modal", state="hidden")
    pg.goto(url)
    check("abre sem erros", not erros)
    check("início: autores com 6 links para as fontes", pg.locator("#autoria a.link-ext").count()==6)
    check("menu com 7 estágios + relatório", pg.locator("nav button").count()==9)
    # estágio 1
    pg.click("nav button[data-pagina=e1]")
    pg.fill("#f_e1_descricao","Situação de teste")
    check("estágio 1: quadro 'Quem propôs' com Checkland (1972)", "Checkland (1972)" in pg.inner_text(".origem"))
    check("estágio 1: saiba mais com exemplos de atores", "Quem faz o trabalho" in pg.inner_html("#saibaAtores"))
    check("estágio 1: campos em blocos separados", pg.locator("section.cartao .campo").count()>=5)
    pg.click("button:has-text(\"+ Ator\")"); pg.fill("#listaAtores .linha-ator input >> nth=0","Estudantes")
    pg.wait_for_timeout(500)
    check("status em andamento (amarelo)", "andamento" in pg.locator("nav button[data-pagina=e1] .bola").get_attribute("class"))
    # estágio 2 - imagem
    pg.click("nav button[data-pagina=e2]")
    pg.set_input_files("#arqImagem", img); pg.wait_for_timeout(800)
    src = pg.locator("#caixaFigura img").get_attribute("src") or ""
    check("figura rica carregada", src.startswith("data:image/jpeg"))
    check("imagem reduzida (<1600px)", pg.evaluate("new Promise(r=>{const i=new Image();i.onload=()=>r(Math.max(i.width,i.height));i.src=estado.e2.imagem})")<=1600)
    # estágio 3
    pg.click("nav button[data-pagina=e3]")
    pg.fill("#f_P","servir refeições"); pg.fill("#f_A","equipe")
    check("definição-raiz montada", pg.inner_text("#defraiz")=="Um sistema, operado por equipe, para servir refeições.")
    check("estágio 3 organizado em 6 passos", pg.locator(".passo").count()==6)
    check("prévia acompanha o preenchimento", "servir refeições" in pg.inner_text("#previa"))
    check("comparação de perspectivas recolhida", pg.evaluate("!document.getElementById('detComparar').open"))
    check("aviso W vazio", "visão de mundo (W) está vazia" in pg.inner_text("#avisos"))
    pg.click("#btnAddPersp"); modal("Visão teste"); check("nova perspectiva", pg.locator(".aba").count()==2)
    # relatório com autor
    pg.click("nav >> text=Relatório (PDF)"); pg.fill("#f_autor","Autor Fictício")
    pg.wait_for_timeout(500)
    guardado = pg.evaluate("localStorage.getItem('guia-ssm-estudo')") or ""
    check("guarda automática funcionou", "Situação de teste" in guardado)
    check("autor NÃO está na guarda automática", "Autor Fictício" not in guardado)
    # recarregar a página
    pg.reload(); pg.wait_for_timeout(300)
    check("trabalho volta ao reabrir", pg.evaluate("estado.e1.descricao")=="Situação de teste" and pg.evaluate("estado.e2.imagem!==null"))
    check("autor não volta ao reabrir", pg.evaluate("autor")=="")
    # apagar dados
    pg.click("#btnApagar"); modal()
    check("apagar dados do navegador", pg.evaluate("localStorage.getItem('guia-ssm-estudo')") is None and pg.evaluate("estado.e1.descricao")=="")
    # exemplo + salvar/abrir com autor
    pg.click("#btnExemplo"); modal()
    check("exemplo: estágios 1-3 completos", all("completo" in pg.locator(f"nav button[data-pagina={e}] .bola").get_attribute("class") for e in ["e1","e2","e3"]))
    pg.click("nav >> text=Relatório (PDF)"); pg.fill("#f_autor","Autor Fictício")
    antes = pg.evaluate("JSON.stringify(estado)")
    with pg.expect_download() as dl: pg.click("#btnSalvar")
    caminho = dl.value.path(); salvo = json.load(open(caminho, encoding="utf-8"))
    check("arquivo salvo contém autor", salvo.get("autor")=="Autor Fictício")
    pg.click("#btnNovo"); modal(); check("resetar limpa", pg.evaluate("estado.e1.descricao")=="")
    pg.set_input_files("#arquivo", caminho); modal(); pg.wait_for_timeout(400)
    check("salvar e reabrir idêntico (com imagem)", json.loads(antes)==json.loads(pg.evaluate("JSON.stringify(estado)")))
    check("autor recuperado do arquivo", pg.evaluate("autor")=="Autor Fictício")
    # relatório
    pg.click("nav >> text=Relatório (PDF)"); rel = pg.inner_text("#relatorio")
    for parte in ["Relatório de aplicação da Soft Systems Methodology","Autor(es): Autor Fictício","Sumário","1. Introdução","Figura 1 —","Tabela 1 —","Quadro de pendências","Glossário","Referências","CHECKLAND","SMYTH, D. S.","https://doi.org/10.1002"]:
        check("relatório contém: "+parte, parte in rel)
    check("relatório: figura rica aparece", pg.locator("#relatorio img").count()==1)
    pg.screenshot(path="tela_relatorio.png", full_page=True)
    pg.emulate_media(media="print"); pg.pdf(path="relatorio_exemplo.pdf", format="A4", print_background=True)
    pg.emulate_media(media="screen")
    for p in ["e1","e2","e3","inicio"]:
        pg.click(f"nav button[data-pagina={p}]" if p!="inicio" else "text=Início — como usar"); pg.screenshot(path=f"tela_{p}.png", full_page=True)
    # cancelar não apaga nada
    pg.click("#btnNovo"); pg.wait_for_selector("#modal:not([hidden])"); pg.click("#modalCancelar")
    check("cancelar em Resetar mantém o estudo", pg.evaluate("estado.e1.descricao")!="")
    # Novo mostra estudo em branco
    pg.click("#btnNovo"); modal()
    check("Resetar: confirma e vai ao Estágio 1", "Estudo resetado" in pg.inner_text("#avisoLocal") and "Estágio 1" in pg.inner_text("#conteudo h2"))
    pg.click("#btnNovo"); pg.wait_for_timeout(200)
    check("Resetar com estudo vazio: vai ao Estágio 1 sem perguntar", pg.locator("#modal").is_hidden() and "Estágio 1" in pg.inner_text("#conteudo h2") and "pronto para preencher" in pg.inner_text("#avisoLocal"))
    pg.click("button:has-text('Próximo: Estágio 2')")
    check("botão Próximo leva ao Estágio 2", "Estágio 2" in pg.inner_text("#conteudo h2"))
    pg.click("text=Início — como usar"); pg.click("button.grande")
    check("Início: botão Começar leva ao Estágio 1", "Estágio 1" in pg.inner_text("#conteudo h2"))
    check("Resetar: estudo em branco, estágios cinza", all(pg.locator(f"nav button[data-pagina={e}] .bola").get_attribute("class")=="bola vazio" for e in ["e1","e2","e3"]))
    pg.screenshot(path="tela_novo.png", full_page=False)
    # menu na lateral em tela estreita
    pg.set_viewport_size({"width":700,"height":900}); pg.wait_for_timeout(200)
    bn=pg.locator("nav").bounding_box(); bc=pg.locator("#conteudo").bounding_box()
    check("menu na lateral em tela estreita", bn["x"]+bn["width"] <= bc["x"]+1 and abs(bn["y"]-bc["y"])<5)
    pg.screenshot(path="tela_estreita.png", full_page=False)
    check("nenhuma janelinha do navegador usada", not dialogos)
    check("nenhuma conexão com a internet", not rede)
    check("sem erros de JavaScript", not erros)
    if erros: print(erros)
    b.close()
print(f"\n{sum(ok)}/{len(ok)} testes passaram")
