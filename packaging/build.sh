#!/usr/bin/env sh
# Build the single-file Felt Sharpener executable for this OS (macOS / Linux).
# Output: dist/FeltSharpener. Build tools go in a throwaway venv; the result needs no Python.
set -eu
cd "$(dirname "$0")/.."
PY="${PYTHON:-python3}"
"$PY" -m venv .build-venv
.build-venv/bin/python -m pip install --quiet --upgrade pip
.build-venv/bin/python -m pip install --quiet "pyinstaller>=6,<7"
.build-venv/bin/pyinstaller --noconfirm --clean --distpath dist --workpath build/pyinstaller packaging/felt-sharpener.spec
echo "Built dist/FeltSharpener"
