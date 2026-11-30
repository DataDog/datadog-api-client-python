#!/usr/bin/env bash
# Build every split package under packages/, and import all its modules in a fresh environment that has only the core.
set -euo pipefail
shopt -s nullglob

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

for dir in packages/*/; do
    python -m pip wheel --quiet --disable-pip-version-check --no-deps --wheel-dir "$work/dist" "$dir"
done

for dir in packages/*/; do
    name=$(basename "$dir")
    module="datadog_api_client_${name//-/_}"
    echo "Checking packages/$name"
    python -m venv --clear "$work/venv"
    wheels=("$work"/dist/datadog_api_client_core-*.whl)
    [ "$name" = core ] || wheels+=("$work"/dist/"$module"-*.whl)
    "$work/venv/bin/pip" install --quiet --disable-pip-version-check "${wheels[@]}"
    "$work/venv/bin/python" scripts/import-modules.py "$module"
done
