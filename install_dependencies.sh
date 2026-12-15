#!/bin/bash
# Installe ou met à jour, dans l'environnement Python de développement, toutes les
# dépendances déclarées dans pyproject.toml (section [project] dependencies).
#
# À lancer après un git pull ou un changement de branche, quand bnote est lancé depuis
# les sources (__main__.py / __main_debug__.py) :
#
#   ./install_dependencies.sh            utilise les paquets de whl/ et ~/whl, puis Internet si besoin
#   ./install_dependencies.sh --offline  sans Internet : uniquement whl/ et ~/whl
#
# Les paquets déjà installés dans la bonne version sont ignorés : la commande est rapide
# quand rien n'a changé.
# Variable VENV : dossier de l'environnement (par défaut : venv, dans le dossier du projet).

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"
VENV="${VENV:-venv}"

if [ ! -x "$VENV/bin/python" ]; then
    echo "Création de l'environnement $VENV"
    python3 -m venv "$VENV"
fi

PIP_OPTIONS=(--find-links "$PROJECT_DIR/whl")
if [ -d "$HOME/whl" ]; then
    PIP_OPTIONS+=(--find-links "$HOME/whl")
fi
if [ "$1" == "--offline" ]; then
    PIP_OPTIONS+=(--no-index)
fi

# Lecture des dépendances de pyproject.toml (tomllib : Python 3.11 et plus).
mapfile -t DEPENDENCIES < <("$VENV/bin/python" - <<'EOF'
import tomllib

with open("pyproject.toml", "rb") as file:
    for dependency in tomllib.load(file)["project"]["dependencies"]:
        print(dependency)
EOF
)

if [ ${#DEPENDENCIES[@]} -eq 0 ]; then
    echo "Aucune dépendance trouvée dans pyproject.toml." >&2
    exit 1
fi

echo "Installation de ${#DEPENDENCIES[@]} dépendances dans $VENV"
"$VENV/bin/pip" install "${PIP_OPTIONS[@]}" "${DEPENDENCIES[@]}"

echo "Vérification de la cohérence des paquets"
"$VENV/bin/pip" check
echo "Dépendances à jour."
