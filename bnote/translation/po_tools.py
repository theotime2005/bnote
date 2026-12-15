#!/usr/bin/env python3
"""
Outils pour les fichiers de traduction gettext (.po / .pot) de bnote.

Ce module n'utilise que la bibliothèque standard de Python : il fonctionne sans
gettext installé et sans importer le paquet bnote.

Utilisation :
    python3 po_tools.py compile FICHIER.po FICHIER.mo
        Compile un fichier .po en .mo (les entrées non traduites et "fuzzy"
        sont ignorées, comme avec msgfmt).

    python3 po_tools.py compile-all DOSSIER_PO [DOSSIER_MO]
        Compile tous les bnote_*.po de DOSSIER_PO (dans DOSSIER_MO, par défaut
        le même dossier).

    python3 po_tools.py merge BASE OURS THEIRS [CHEMIN]
        Fusion à trois voies, entrée par entrée, de deux versions d'un fichier
        .po ou .pot. Le résultat est écrit dans OURS. C'est le format attendu
        par un "merge driver" git (voir bnote/translation/README.md) :
            git config merge.po.driver "python3 bnote/translation/po_tools.py merge %O %A %B %P"

Le compilateur est aussi utilisé par setup.py pour produire les .mo au moment du build.
"""

import ast
import array
import shutil
import struct
import subprocess
import sys
from pathlib import Path

# Options de mise en forme partagées avec update.sh : sortie stable, triée,
# sans numéros de ligne et sans retour à la ligne automatique.
GETTEXT_FORMAT_OPTIONS = ["--no-wrap", "--sort-output", "--add-location=file"]


class Entry:
    """Une entrée d'un fichier .po : ses lignes de commentaires et ses champs."""

    def __init__(self):
        self.comments = []  # lignes "#", "#.", "#:", "#,", "#|" (sans "\n")
        self.obsolete = False
        self.msgctxt = None
        self.msgid = None
        self.msgid_plural = None
        self.msgstr = {}  # index -> texte ; index 0 seul sans pluriel

    @property
    def flags(self):
        result = set()
        for line in self.comments:
            if line.startswith("#,"):
                result.update(flag.strip() for flag in line[2:].split(",") if flag.strip())
        return result

    @property
    def fuzzy(self):
        return "fuzzy" in self.flags

    def key(self):
        return self.obsolete, self.msgctxt, self.msgid

    def value(self):
        """Ce qui compte pour la fusion : la traduction et son état fuzzy."""
        return tuple(sorted(self.msgstr.items())), self.fuzzy, self.msgid_plural

    def is_translated(self):
        return any(self.msgstr.values())


def _unquote(text, path, line_number):
    text = text.strip()
    if not (len(text) >= 2 and text[0] == '"' and text[-1] == '"'):
        raise ValueError(f"{path}:{line_number}: chaîne attendue, trouvé {text!r}")
    # Les échappements des fichiers .po (\n, \t, \", \\...) sont ceux du C,
    # compatibles avec les littéraux Python.
    return ast.literal_eval(text)


def parse_po(text, path="<po>"):
    """Lit le contenu d'un fichier .po et retourne la liste de ses entrées."""
    entries = []
    entry = Entry()
    field = None  # (nom, index) du champ en cours, pour les lignes de suite

    def flush():
        nonlocal entry, field
        if entry.msgid is not None:
            entries.append(entry)
        elif entry.comments:
            # Commentaires isolés (ex. en fin de fichier) : on les ignore.
            pass
        entry = Entry()
        field = None

    for line_number, raw in enumerate(text.splitlines(), start=1):
        line = raw.rstrip("\r")
        stripped = line.strip()
        if not stripped:
            flush()
            continue
        obsolete = False
        if stripped.startswith("#~"):
            obsolete = True
            stripped = stripped[2:].strip()
            if stripped.startswith("|"):
                # "#~|" : ancienne version d'une entrée obsolète, gardée en commentaire.
                entry.comments.append(line)
                continue
            if not stripped:
                continue
        elif stripped.startswith("#"):
            if entry.msgid is not None and field is not None and field[0] != "msgid":
                # Un commentaire après un msgstr commence une nouvelle entrée.
                flush()
            entry.comments.append(stripped)
            continue

        if obsolete:
            entry.obsolete = True

        if stripped.startswith('"'):
            if field is None:
                raise ValueError(f"{path}:{line_number}: suite de chaîne inattendue")
            value = _unquote(stripped, path, line_number)
            name, index = field
            if name == "msgstr":
                entry.msgstr[index] += value
            else:
                setattr(entry, name, getattr(entry, name) + value)
            continue

        keyword, _, rest = stripped.partition(" ")
        if keyword in ("msgctxt", "msgid") and field is not None and field[0] == "msgstr":
            flush()
            if obsolete:
                entry.obsolete = True
        value = _unquote(rest, path, line_number)
        if keyword == "msgctxt":
            entry.msgctxt = value
            field = ("msgctxt", None)
        elif keyword == "msgid":
            entry.msgid = value
            field = ("msgid", None)
        elif keyword == "msgid_plural":
            entry.msgid_plural = value
            field = ("msgid_plural", None)
        elif keyword == "msgstr":
            entry.msgstr[0] = value
            field = ("msgstr", 0)
        elif keyword.startswith("msgstr[") and keyword.endswith("]"):
            index = int(keyword[7:-1])
            entry.msgstr[index] = value
            field = ("msgstr", index)
        else:
            raise ValueError(f"{path}:{line_number}: mot-clé inconnu {keyword!r}")
    flush()
    return entries


def read_po(path):
    path = Path(path)
    return parse_po(path.read_text(encoding="utf-8"), str(path))


# ----------------------------------------------------------------------------
# Compilation .po -> .mo
# ----------------------------------------------------------------------------


def compile_entries(entries):
    """Produit le contenu binaire d'un fichier .mo (format GNU, sans table de hachage)."""
    messages = {}
    for entry in entries:
        if entry.obsolete or entry.msgid is None:
            continue
        is_header = entry.msgid == "" and entry.msgctxt is None
        # L'en-tête est toujours gardé (jeu de caractères, formes plurielles).
        if not is_header and (entry.fuzzy or not entry.is_translated()):
            continue
        key = entry.msgid
        if entry.msgid_plural is not None:
            key += "\0" + entry.msgid_plural
            value = "\0".join(entry.msgstr[i] for i in sorted(entry.msgstr))
        else:
            value = entry.msgstr.get(0, "")
        if entry.msgctxt is not None:
            key = entry.msgctxt + "\x04" + key
        messages[key.encode("utf-8")] = value.encode("utf-8")

    keys = sorted(messages)
    ids = b""
    strs = b""
    offsets = []
    for key in keys:
        offsets.append((len(ids), len(key), len(strs), len(messages[key])))
        ids += key + b"\0"
        strs += messages[key] + b"\0"
    count = len(keys)
    keystart = 7 * 4 + 16 * count
    valuestart = keystart + len(ids)
    koffsets = []
    voffsets = []
    for o1, l1, o2, l2 in offsets:
        koffsets += [l1, o1 + keystart]
        voffsets += [l2, o2 + valuestart]
    header = struct.pack(
        "Iiiiiii",
        0x950412DE,  # magic
        0,  # révision
        count,
        7 * 4,  # début de la table des msgid
        7 * 4 + count * 8,  # début de la table des msgstr
        0,  # taille de la table de hachage
        0,  # position de la table de hachage
    )
    return header + array.array("i", koffsets + voffsets).tobytes() + ids + strs


def compile_file(po_path, mo_path):
    mo_path = Path(mo_path)
    mo_path.parent.mkdir(parents=True, exist_ok=True)
    mo_path.write_bytes(compile_entries(read_po(po_path)))


def compile_all(po_folder, mo_folder=None):
    po_folder = Path(po_folder)
    mo_folder = Path(mo_folder) if mo_folder else po_folder
    compiled = []
    for po_path in sorted(po_folder.glob("bnote_*.po")):
        mo_path = mo_folder / (po_path.stem + ".mo")
        compile_file(po_path, mo_path)
        compiled.append(mo_path)
    return compiled


# ----------------------------------------------------------------------------
# Fusion à trois voies
# ----------------------------------------------------------------------------


def _quote(text):
    escaped = (
        text.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\t", "\\t")
        .replace("\r", "\\r")
    )
    lines = escaped.split("\n")
    parts = [line + "\\n" for line in lines[:-1]]
    if lines[-1]:
        parts.append(lines[-1])
    if len(parts) <= 1:
        return '"' + (parts[0] if parts else "") + '"'
    return '""\n' + "\n".join('"' + part + '"' for part in parts)


def format_entry(entry):
    prefix = "#~ " if entry.obsolete else ""
    lines = list(entry.comments)

    def field(keyword, text):
        quoted = _quote(text).split("\n")
        lines.append(prefix + keyword + " " + quoted[0])
        lines.extend(prefix + part for part in quoted[1:])

    if entry.msgctxt is not None:
        field("msgctxt", entry.msgctxt)
    field("msgid", entry.msgid)
    if entry.msgid_plural is not None:
        field("msgid_plural", entry.msgid_plural)
        for index in sorted(entry.msgstr):
            field(f"msgstr[{index}]", entry.msgstr[index])
    else:
        field("msgstr", entry.msgstr.get(0, ""))
    return "\n".join(lines)


def merge_entries(base, ours, theirs):
    """
    Fusionne deux versions d'un catalogue à partir de leur ancêtre commun.

    Pour chaque message :
      - modifié d'un seul côté : on garde la modification ;
      - modifié des deux côtés de la même façon : on la garde ;
      - modifié des deux côtés différemment : on garde notre version et on le
        signale (retourné dans la liste des conflits) ;
      - ajouté d'un côté : ajouté ;
      - supprimé d'un côté sans être modifié de l'autre : supprimé.
    """
    base_map = {entry.key(): entry for entry in base}
    ours_map = {entry.key(): entry for entry in ours}
    theirs_map = {entry.key(): entry for entry in theirs}
    result = []
    conflicts = []
    keys = list(ours_map) + [key for key in theirs_map if key not in ours_map]
    for key in keys:
        b = base_map.get(key)
        o = ours_map.get(key)
        t = theirs_map.get(key)
        if o is not None and t is not None:
            if o.value() == t.value():
                chosen, conflict = o, False
            elif b is not None:
                if o.value() == b.value():
                    chosen, conflict = t, False
                elif t.value() == b.value():
                    chosen, conflict = o, False
                else:
                    chosen, conflict = o, True
            # Ajouté des deux côtés : une traduction vaut mieux qu'une entrée vide.
            elif not t.is_translated():
                chosen, conflict = o, False
            elif not o.is_translated():
                chosen, conflict = t, False
            else:
                chosen, conflict = o, True
            result.append(chosen)
            is_header = key[2] == "" and key[1] is None
            if conflict and not is_header:
                conflicts.append((o, t))
        elif o is not None:
            if b is not None and o.value() == b.value():
                continue  # supprimé de leur côté
            result.append(o)
        else:
            if b is not None and t.value() == b.value():
                continue  # supprimé de notre côté
            result.append(t)
    return result, conflicts


def write_po(path, entries):
    path = Path(path)
    for entry in entries:
        # Le fichier est toujours écrit en UTF-8 : l'en-tête doit le dire
        # (les .pot produits par xgettext contiennent "charset=CHARSET").
        if entry.msgid == "" and entry.msgctxt is None and not entry.obsolete:
            entry.msgstr[0] = entry.msgstr.get(0, "").replace("charset=CHARSET", "charset=UTF-8")
    path.write_text("\n\n".join(format_entry(entry) for entry in entries) + "\n", encoding="utf-8")


def normalize_with_gettext(path):
    """Remet le fichier au format de update.sh, si msgcat est disponible."""
    msgcat = shutil.which("msgcat")
    if not msgcat:
        return False
    subprocess.run(
        [msgcat, *GETTEXT_FORMAT_OPTIONS, "--use-first", "-o", str(path), str(path)],
        check=True,
    )
    return True


def merge_files(base_path, ours_path, theirs_path, display_path=None):
    display_path = display_path or ours_path
    base = read_po(base_path) if Path(base_path).stat().st_size else []
    ours = read_po(ours_path)
    theirs = read_po(theirs_path)
    result, conflicts = merge_entries(base, ours, theirs)
    write_po(ours_path, result)
    normalize_with_gettext(ours_path)
    for o, t in conflicts:
        print(
            f"{display_path}: traduction modifiée des deux côtés, la nôtre est gardée : "
            f"{o.msgid[:60]!r} -> {o.msgstr.get(0, '')[:40]!r} (autre : {t.msgstr.get(0, '')[:40]!r})",
            file=sys.stderr,
        )
    return conflicts


def main(argv):
    if len(argv) >= 3 and argv[0] == "compile":
        compile_file(argv[1], argv[2])
        return 0
    if len(argv) in (2, 3) and argv[0] == "compile-all":
        for mo_path in compile_all(*argv[1:]):
            print(f"Compilé : {mo_path}")
        return 0
    if len(argv) in (4, 5) and argv[0] == "merge":
        try:
            merge_files(*argv[1:])
        except Exception as error:  # le fichier reste en conflit pour git
            print(f"Fusion des traductions impossible : {error}", file=sys.stderr)
            return 1
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
