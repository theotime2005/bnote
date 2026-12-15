#!/bin/bash
# Met à jour bnote.pot à partir des sources, puis tous les fichiers .po.
#
# Utilisation (depuis n'importe quel dossier) :
#   ./bnote/translation/update.sh        extraire les textes, mettre à jour les .po et compiler les .mo
#   ./bnote/translation/update.sh mo     compiler seulement les .mo (pour lancer bnote depuis les sources)
#
# Les fichiers produits sont stables pour limiter les conflits git :
#   - entrées triées par ordre alphabétique (--sort-output) : deux branches qui ajoutent
#     des textes différents les insèrent à des endroits différents ;
#   - références sans numéro de ligne (--add-location=file) : modifier un fichier .py
#     ne change plus toutes les références ;
#   - pas de retour à la ligne automatique (--no-wrap) ;
#   - pas de date de création (POT-Creation-Date), qui changeait à chaque exécution ;
#   - pas de fichiers de sauvegarde .po~.
#
# Les .mo ne sont pas suivis par git : ils sont compilés au moment du build (setup.py).
# Voir bnote/translation/README.md.

set -e

TRANSLATION_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCES_DIR="$(dirname "$TRANSLATION_DIR")"
POT_FILE="$TRANSLATION_DIR/bnote.pot"
FORMAT_OPTIONS=(--no-wrap --sort-output --add-location=file)

compile_mo() {
    echo "Compilation des fichiers .mo"
    python3 "$TRANSLATION_DIR/po_tools.py" compile-all "$TRANSLATION_DIR" > /dev/null
}

if [ "$1" == "mo" ]; then
    compile_mo
    echo "Compilation terminée."
    exit 0
fi

for tool in xgettext msgmerge; do
    if ! command -v "$tool" > /dev/null; then
        echo "$tool est introuvable : installez gettext (sudo apt install gettext)." >&2
        exit 1
    fi
done

# Les chemins des références sont relatifs au dossier translation (../apps/...).
cd "$TRANSLATION_DIR"

echo "Extraction des textes vers bnote.pot"
find .. -name "*.py" -not -path "*/__pycache__/*" | LC_ALL=C sort | \
    xargs xgettext --language=Python --from-code=UTF-8 "${FORMAT_OPTIONS[@]}" \
        --package-name=bnote -o "$POT_FILE"
sed -i -e '/^"POT-Creation-Date: /d' \
       -e 's/^"Content-Type: text\/plain; charset=CHARSET\\n"$/"Content-Type: text\/plain; charset=UTF-8\\n"/' \
       "$POT_FILE"

for po_file in "$TRANSLATION_DIR"/*.po; do
    echo "Mise à jour de $(basename "$po_file")"
    msgmerge --quiet --update --backup=off "${FORMAT_OPTIONS[@]}" "$po_file" "$POT_FILE"
    sed -i '/^"POT-Creation-Date: /d' "$po_file"
done

compile_mo
echo "Mise à jour terminée."
