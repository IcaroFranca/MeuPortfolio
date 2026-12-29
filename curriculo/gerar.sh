#!/usr/bin/env bash
# Gera curriculo-icaro-franca.pdf a partir de curriculo.html
cd "$(dirname "$0")/.." && W=$(cygpath -m "$PWD")
C="/c/Program Files/Google/Chrome/Application/chrome.exe"; [ -f "$C" ] || C="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
"$C" --headless=new --user-data-dir="$(cygpath -m "${TMPDIR:-/tmp}")/cv-chrome" --no-pdf-header-footer --print-to-pdf="$W/curriculo-icaro-franca.pdf" "file:///$W/curriculo/curriculo.html" 2>/dev/null
