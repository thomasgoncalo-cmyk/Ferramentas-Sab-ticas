#!/bin/sh
# Calcula o resumo digital (hash SHA-512) do Guia CSH para o pedido no INPI.
# Uso: entre na pasta 03-guia-csh e rode:  sh registro/gerar-hash.sh
# Resultado: registro/hashes-AAAA-MM-DD.txt
set -e
cd "$(dirname "$0")/.."
DATA=$(date +%Y-%m-%d)
SAIDA="registro/hashes-$DATA.txt"
{
  echo "Guia CSH — resumos SHA-512 gerados em $DATA"
  echo
  echo "== Código-fonte (index.html) =="
  sha512sum index.html
  echo
  echo "== Arquivos da pasta (exceto registro/) =="
  find . -type f ! -path './registro/*' ! -name '*.pyc' | LC_ALL=C sort | xargs sha512sum
} > "$SAIDA"
LISTA=$(find . -type f ! -path './registro/*' ! -name '*.pyc' | LC_ALL=C sort | xargs sha512sum)
TOTAL=$(printf '%s\n' "$LISTA" | sha512sum | cut -d' ' -f1)
{ echo; echo "== Pasta inteira (hash da lista acima) =="; echo "$TOTAL"; } >> "$SAIDA"
echo "Pronto: $SAIDA"
echo "Código-fonte: $(sha512sum index.html | cut -d' ' -f1)"
echo "Pasta:        $TOTAL"
