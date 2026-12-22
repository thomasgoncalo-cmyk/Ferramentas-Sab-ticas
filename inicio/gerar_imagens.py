"""Gera as imagens de exemplo da tela inicial (inicio/imagens/<pasta>.png).

Abre cada guia, clica em "Carregar exemplo" e fotografa um pedaço do
resultado. Para um guia novo, acrescente uma linha em RECEITAS.

Uso: python inicio/gerar_imagens.py [pasta-do-guia ...]
     (sem nada, gera todas; variável CHROME = caminho do navegador, opcional)
"""
import os, pathlib, sys
from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
# pasta: (texto do botão do menu, o que fotografar, largura em pixels ou None)
#   "Tabela 9" ou "Figura 3" procura pela legenda do relatório; o resto é um seletor CSS.
RECEITAS = {
    "01-guia-ssm": ("Relatório", "#relatorio img[alt='Figura rica']", None),
    "02-guia-sca": ("Relatório", "Tabela 9", 760),
    "03-guia-csh": ("Relatório", "#relatorio svg, #relatorio img", None),
    "04-guia-vft": ("Relatório", "Figura 3", None),
    "05-guia-drama": ("Relatório", "Tabela 3", 640),
    "06-guia-soda": ("Relatório", "Figura 2", None),
    "07-guia-robustness": ("6. ", "#quadro_rob", 700),
    "08-guia-sast": ("6. ", "#mapaTodos svg", 700),
    "09-guia-vsm": ("7. ", "#modelo svg", 700),
    "10-guia-enlace": ("5. ", "#mapa svg", 760),
    "11-guia-ibis": ("Relatório", "Figura 3", 760),
    "12-guia-morfologica": ("5. ", "#quadro5", 960),
    "13-guia-interativo": ("5. ", "#escada svg", 760),
}
ACHAR = """n => {
  const leg = [...document.querySelectorAll('.titulo-tab,.legenda-fig')].find(e => e.innerText.startsWith(n + ':'));
  const tab = n.startsWith('Tabela'), alvo = tab ? 'table' : 'svg,img';
  let e = leg;
  while (e && !(e !== leg && (e.matches(alvo) || e.querySelector(alvo)))) e = tab ? e.nextElementSibling : e.previousElementSibling;
  if (!e) return leg.parentElement.querySelector(alvo);
  return e.matches(alvo) ? e : e.querySelector(alvo);
}"""

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=os.environ.get("CHROME") or None)
    for pasta in sys.argv[1:] or RECEITAS:
        menu, alvo, largura = RECEITAS[pasta]
        pg = nav.new_page(viewport={"width": 1300, "height": 900}, device_scale_factor=2 if largura else 1.6)
        pg.goto((RAIZ / pasta / "index.html").as_uri())
        pg.click("#btnExemplo"); pg.wait_for_timeout(300)
        ok = pg.locator("#modal button.primario:visible")
        if ok.count(): ok.first.click()
        pg.locator("nav button", has_text=menu).last.click(); pg.wait_for_timeout(800)
        if alvo.startswith(("Tabela", "Figura")): e = pg.evaluate_handle(ACHAR, alvo).as_element()
        else: e = pg.locator(alvo).first.element_handle()
        if largura: e.evaluate("(e, l) => { e.style.width = l + 'px'; e.style.maxWidth = 'none'; }", largura)
        destino = RAIZ / "inicio" / "imagens" / (pasta + ".png")
        e.screenshot(path=str(destino)); pg.close()
        print(pasta, destino.stat().st_size // 1024, "KB")
