"""
Configuration du build (le projet est décrit dans pyproject.toml).

Ce fichier ajoute une seule chose : la compilation des traductions. Les fichiers .mo
ne sont pas suivis par git ; ils sont produits ici à partir des .po, à chaque build
(python -m build, generate.sh, pip install...), sans avoir besoin de gettext :
  - dans le wheel (build_py) ;
  - dans le paquet source .tar.gz (sdist), car deploy.sh lance bnote depuis ce dossier.
"""

import importlib.util
from pathlib import Path

from setuptools import setup
from setuptools.command.build_py import build_py
from setuptools.command.sdist import sdist

ROOT = Path(__file__).resolve().parent
TRANSLATION_DIR = ROOT / "bnote" / "translation"


def load_po_tools():
    # Chargé par son chemin : importer le paquet bnote demanderait le matériel du bnote.
    spec = importlib.util.spec_from_file_location("po_tools", TRANSLATION_DIR / "po_tools.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BuildPyWithTranslations(build_py):
    def run(self):
        super().run()
        target = Path(self.build_lib) / "bnote" / "translation"
        compiled = load_po_tools().compile_all(TRANSLATION_DIR, target)
        print(f"{len(compiled)} fichiers de traduction compilés dans {target}")


class SdistWithTranslations(sdist):
    def make_release_tree(self, base_dir, files):
        super().make_release_tree(base_dir, files)
        target = Path(base_dir) / "bnote" / "translation"
        compiled = load_po_tools().compile_all(TRANSLATION_DIR, target)
        print(f"{len(compiled)} fichiers de traduction compilés dans {target}")


setup(cmdclass={"build_py": BuildPyWithTranslations, "sdist": SdistWithTranslations})
