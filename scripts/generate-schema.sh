#!/usr/bin/env sh
# Render demo/schema.puml to demo/schema.svg with the official PlantUML image.
# Needs only Docker, no local Java or PlantUML install.
set -eu

cd "$(dirname "$0")/.."

docker run --rm \
    --user "$(id -u):$(id -g)" \
    -v "$PWD/demo:/data" \
    plantuml/plantuml:latest \
    -tsvg /data/schema.puml

echo "Generated demo/schema.svg"
