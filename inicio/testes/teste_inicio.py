"""Teste automático da tela inicial (Playwright).

Confere que todos os guias do repositório estão na lista, com imagem, link e
relatório que existem, e que a página funciona no computador e no celular.

Uso: python inicio/testes/teste_inicio.py [pasta-para-fotos]
     (variável CHROME = caminho do navegador, opcional)
"""
import os, pathlib, sys
from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parents[2]
FOTOS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
resultados = []
def ok(nome, cond, extra=""): resultados.append((nome, bool(cond), extra))

pastas = sorted(p.parent.name for p in RAIZ.glob("[0-9][0-9]-*/index.html"))
texto = (RAIZ / "index.html").read_text(encoding="utf-8")
ok("nenhum travessão", "\u2014" not in texto and "\u2013" not in texto)

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=os.environ.get("CHROME") or None)
    pg = nav.new_page(viewport={"width": 1280, "height": 900}, locale="pt-BR")
    erros, externos = [], []
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("request", lambda r: externos.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
    inicio = (RAIZ / "index.html").as_uri()
    pg.goto(inicio)
    guias = pg.evaluate("GUIAS")
    ok("todos os guias do repositório estão na lista", [g["pasta"] for g in guias] == pastas, f"{[g['pasta'] for g in guias]} x {pastas}")
    ok("um cartão por guia", pg.locator(".guia").count() == len(pastas))
    ok("textos longos fechados", pg.locator("details[open]").count() == 0)
    for i, g in enumerate(guias):
        n, cartao = g["nome"], pg.locator(".guia").nth(i)
        ok(n + ": textos preenchidos", all(g.get(k) for k in ("metodo", "serve", "quando", "exemplo", "cor")))
        ok(n + ": imagem carrega", cartao.locator("img").evaluate("e => e.complete && e.naturalWidth > 600"))
        ok(n + ": relatório de exemplo existe", (RAIZ / g["pasta"] / "relatorio-exemplo.pdf").is_file())
        cartao.locator(".ver").click()
        ok(n + ": imagem amplia", pg.locator("#ampliada").is_visible() and g["pasta"] in pg.get_attribute("#ampliadaImg", "src"))
        pg.keyboard.press("Escape")
        ok(n + ": imagem fecha", not pg.locator("#ampliada").is_visible())
        cartao.locator(".abrir").click()
        ok(n + ": link abre o guia certo", pg.title().startswith(n), pg.title())
        pg.fill("#f_titulo", "Título de teste " + n); pg.click("#btnTodosGuias")
        ok(n + ": botão volta à tela inicial", pg.locator("#guias").count() == 1)
        pg.locator(".guia").nth(i).locator(".abrir").click()
        ok(n + ": nada se perde ao voltar", pg.input_value("#f_titulo") == "Título de teste " + n)
        pg.click("#btnTodosGuias")
    for larg in (1280, 768, 360):
        pg.set_viewport_size({"width": larg, "height": 800})
        ok(f"sem rolagem para o lado em {larg} px", pg.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        if FOTOS: FOTOS.mkdir(parents=True, exist_ok=True); pg.screenshot(path=str(FOTOS / f"inicio-{larg}.png"), full_page=True)
    ok("nenhum erro na página", not erros, erros)
    ok("nada é buscado na internet", not externos, externos)
    nav.close()

falhas = [r for r in resultados if not r[1]]
for nome, _, extra in falhas: print("FALHOU:", nome, extra)
print(f"{len(resultados) - len(falhas)}/{len(resultados)} testes passaram")
sys.exit(bool(falhas))
