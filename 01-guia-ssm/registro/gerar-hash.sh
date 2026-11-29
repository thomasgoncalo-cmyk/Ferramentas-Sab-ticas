#!/bin/sh
# Gera os resumos digitais (hash SHA-512) do Guia SSM para o pedido de registro no INPI.
# Uso: abra um terminal na pasta 01-guia-ssm e rode:  sh registro/gerar-hash.sh
# 1) hash do código-fonte (index.html);
# 2) hash de cada arquivo da pasta (exceto a própria pasta registro/);
# 3) hash da pasta inteira = SHA-512 da lista do item 2 (ordem alfabética).
set -e
cd "$(dirname "$0")/.."
echo "== Código-fonte =="
sha512sum index.html
echo
echo "== Arquivos da pasta (exceto registro/) =="
find . -type f ! -path "./registro/*" | LC_ALL=C sort | xargs sha512sum > /tmp/guia-ssm-manifesto.txt
cat /tmp/guia-ssm-manifesto.txt
echo
echo "== Pasta inteira (SHA-512 da lista acima) =="
sha512sum < /tmp/guia-ssm-manifesto.txt | cut -d' ' -f1
