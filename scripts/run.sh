#!/usr/bin/env bash
set -euo pipefail

USAGE="Usage: $0 [all|convert|encoder|decoder|matrix_to_image|help] \n\nCommands:\n  all               Run the full pipeline (convert -> encoder -> decoder -> matrix_to_image)\n  convert           Run only convert_image.py\n  encoder           Run only encoder.py\n  decoder           Run only decoder.py\n  matrix_to_image   Run only matrix_to_image.py\n  help              Show this message\n\nExamples:\n  $0 all\n  $0 convert input.png input_image.txt\n  $0 encoder input_image.txt encoded.bin\n"

if [[ ${1-} == "" ]]; then
  cmd="all"
else
  cmd="$1"
fi

case "$cmd" in
  all)
    python3 convert_image.py
    python3 encoder.py
    python3 decoder.py
    python3 matrix_to_image.py
    ;;

  convert)
    python3 convert_image.py
    ;;

  encoder)
    python3 encoder.py
    ;;

  decoder)
    python3 decoder.py
    ;;

  matrix_to_image)
    python3 matrix_to_image.py
    ;;

  help|-h|--help)
    echo -e "$USAGE"
    ;;

  *)
    echo "Unknown command: $cmd" >&2
    echo -e "$USAGE" >&2
    exit 2
    ;;
esac
