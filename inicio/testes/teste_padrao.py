"""Teste da suíte inteira (Playwright): os guias seguem o mesmo padrão
(PADROES.md) e o pacote para baixar está em dia e abre sozinho.

Uso: python inicio/testes/teste_padrao.py
     (variável CHROME = caminho do navegador, opcional)
"""
import os, pathlib, re, sys, tempfile, zipfile
from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "inicio"))
sys.dont_write_bytecode = True
import montar_pacote
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

# 1. Pacote para baixar
atual = {f"{montar_pacote.PASTA}/{n}": d for n, d in montar_pacote.conteudo().items()}
with zipfile.ZipFile(montar_pacote.ZIP) as z:
    ok("pacote em dia (se falhar, rode inicio/montar_pacote.py)", {n: z.read(n) for n in z.namelist()} == atual)
    destino = pathlib.Path(tempfile.mkdtemp()); z.extractall(destino)
PACOTE = destino / montar_pacote.PASTA

chaves = []
with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=os.environ.get("CHROME") or None)
    # 2. Cada guia, aberto de dentro do pacote
    for app in sorted(PACOTE.glob("[0-9][0-9]-*/index.html")):
        g = app.parent.name; texto = app.read_text(encoding="utf-8")
        chaves += re.findall(r'CHAVE_LOCAL = "([^"]+)"', texto)
        ok(g + ": nenhum travessão", "\u2014" not in texto and "\u2013" not in texto)
        pg = nav.new_context(viewport={"width": 1280, "height": 900}, locale="pt-BR").new_page()
        erros, externos = [], []
        pg.on("pageerror", lambda e: erros.append(str(e)))
        pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
        pg.goto(app.as_uri())
        inicio = pg.inner_text("#conteudo")
        ok(g + ": boas-vindas, título e Começar", "Bem-vindo ao Guia" in inicio and "Título do estudo" in inicio and "Começar pel" in inicio)
        ok(g + ": textos longos fechados", all(s in inicio for s in ("O que é", "Como usar", "Autores e textos originais do método", "Glossário")) and pg.locator("#conteudo details[open]").count() == 0)
        barra = pg.locator("header button").all_inner_texts()
        ok(g + ": botões do alto", barra == ["Resetar", "Abrir arquivo", "Salvar arquivo", "Carregar exemplo", "Apagar dados deste navegador", "? Glossário"], barra)
        pg.click("#btnGlossario")
        ok(g + ": glossário abre", pg.locator("#conteudo dl.glossario dt").count() > 5)
        etapas = [e for e in pg.evaluate("ORDEM") if e not in ("inicio", "relatorio")]
        for vez in ("em branco", "com o exemplo"):
            if vez == "com o exemplo":
                pg.click("#btnExemplo")
                if pg.locator("#modal:not([hidden])").count(): pg.click("#modalOk")
                pg.wait_for_timeout(300)
            for e in etapas:
                pg.evaluate("p => irPara(p)", e)
                t = pg.inner_text("#conteudo"); mais = pg.locator("#mais_" + e); n = f"{g} {e} {vez}"
                ok(n + ": O que é esta etapa?", "O que é esta etapa?" in t)
                ok(n + ": título com dois-pontos", re.match(r"(Etapa|Estágio|Modo|Passo) \d: ", pg.locator("#conteudo h2").first.inner_text()))
                ok(n + ": explicação fechada, com os pontos", mais.count() == 1 and mais.get_attribute("open") is None
                   and all(x in mais.text_content() for x in ("Explicação mais detalhada", "Para que serve: ", "Cuidado: ")) and mais.locator("strong").count() >= 4)
            for larg in (1280, 768, 360):
                pg.set_viewport_size({"width": larg, "height": 800})
                for p in ["inicio"] + etapas + ["relatorio", "glossario"]:
                    pg.evaluate("p => irPara(p)", p)
                    sobra = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
                    ok(f"{g} {p} {vez}: cabe em {larg} px", sobra <= 0, sobra)
            pg.set_viewport_size({"width": 1280, "height": 900})
        pg.evaluate("irPara('relatorio')")
        botoes = pg.locator("#conteudo button").all_inner_texts()
        ok(g + ": relatório em PDF e Word", "Imprimir / Salvar em PDF" in botoes and "Baixar em Word (.docx)" in botoes)
        ok(g + ": sem erro e sem internet", not erros and not externos, erros + externos)
        pg.context.close()
    # 3. Um guia não apaga o estudo do outro
    ok("cada guia guarda o estudo num lugar próprio", len(chaves) == len(set(chaves)) == len(list(PACOTE.glob("[0-9][0-9]-*"))), chaves)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, _, extra in falhas: print("FALHOU:", nome, extra)
print(f"{len(resultados) - len(falhas)}/{len(resultados)} testes passaram")
sys.exit(bool(falhas))
