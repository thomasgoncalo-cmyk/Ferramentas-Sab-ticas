"""Monta o pacote da suíte para baixar e usar sem internet.

Junta num .zip a tela inicial, as imagens dela e, de cada guia, o app e o
relatório de exemplo. Cada guia continua na própria pasta: o pacote é só uma
cópia. Rodar de novo sempre que um guia ou a tela inicial mudar.

Uso: python inicio/montar_pacote.py
"""
import pathlib, zipfile

RAIZ = pathlib.Path(__file__).resolve().parents[1]
VERSAO = "1.0"
PASTA = "Ferramentas-Sabaticas"
ZIP = RAIZ / "baixar" / "ferramentas-sabaticas.zip"

LEIA_ME = f"""FERRAMENTAS SABÁTICAS, versão {VERSAO}

COMO USAR
1. Se você ainda está vendo estes arquivos dentro do .zip, extraia tudo antes
   (no Windows: botão direito no .zip, "Extrair tudo").
2. Na pasta extraída, abra o arquivo index.html com dois cliques. Ele abre no
   navegador (Chrome, Edge, Firefox ou Safari). Não precisa de internet.
3. Escolha um guia. Para voltar à lista, clique em "Todos os guias", no alto.

ONDE FICA O QUE VOCÊ ESCREVE
No navegador deste computador. Nada é enviado para fora. Para guardar uma
cópia ou levar a outro computador, use "Salvar arquivo" dentro do guia e, no
outro, "Abrir arquivo". O que foi escrito no site não aparece sozinho aqui, e
o que foi escrito aqui não aparece no site: use os mesmos dois botões.

NÃO MUDE AS PASTAS DE LUGAR
A tela inicial procura cada guia na pasta dele. Se quiser mudar de lugar, mova
a pasta inteira.

Versão no site (sempre a mais nova):
https://thomasgoncalo-cmyk.github.io/Ferramentas-Sab-ticas/
"""

def conteudo():
    """Devolve {caminho dentro do pacote: bytes}."""
    arquivos = [RAIZ / "index.html"] + sorted((RAIZ / "inicio" / "imagens").glob("*.png"))
    for app in sorted(RAIZ.glob("[0-9][0-9]-*/index.html")):
        arquivos += [app, app.parent / "relatorio-exemplo.pdf"]
    itens = {a.relative_to(RAIZ).as_posix(): a.read_bytes() for a in arquivos}
    itens["LEIA-ME.txt"] = LEIA_ME.replace("\n", "\r\n").encode("utf-8-sig")  # assim o Bloco de Notas mostra os acentos
    return itens

if __name__ == "__main__":
    ZIP.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for nome, dados in conteudo().items():
            info = zipfile.ZipInfo(f"{PASTA}/{nome}", (2026, 1, 1, 0, 0, 0))  # data fixa: mesmo conteúdo, mesmo arquivo
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, dados)
    print(f"{ZIP.relative_to(RAIZ)}: {ZIP.stat().st_size / 1e6:.1f} MB, {len(conteudo())} arquivos")
