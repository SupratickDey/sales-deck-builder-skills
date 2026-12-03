#!/usr/bin/env bash
set -euo pipefail

usage() {
  printf 'Usage: %s INPUT.pptx [OUTPUT_DIR]\n' "$0" >&2
  exit 2
}

[[ $# -ge 1 && $# -le 2 ]] || usage
input=$1
[[ "$input" == *.pptx ]] || { printf 'Input must be a .pptx file: %s\n' "$input" >&2; exit 1; }
[[ -s "$input" ]] || { printf 'Input PPTX is missing or empty: %s\n' "$input" >&2; exit 1; }
output_dir=${2:-"${input%.pptx}-rendered"}
mkdir -p "$output_dir"

command -v soffice >/dev/null 2>&1 || { printf 'LibreOffice (soffice) is required.\n' >&2; exit 1; }
command -v pdftoppm >/dev/null 2>&1 || { printf 'pdftoppm (Poppler) is required.\n' >&2; exit 1; }

input_abs=$(cd "$(dirname "$input")" && pwd)/$(basename "$input")
output_abs=$(cd "$output_dir" && pwd)
pdf="$output_abs/$(basename "${input%.pptx}").pdf"
soffice --headless --convert-to pdf --outdir "$output_abs" "$input_abs" >/dev/null
[[ -s "$pdf" ]] || { printf 'PDF conversion did not create %s\n' "$pdf" >&2; exit 1; }
pdftoppm -png -r 144 "$pdf" "$output_abs/slide" >/dev/null 2>&1
printf 'Rendered slides and PDF to %s\n' "$output_abs"
