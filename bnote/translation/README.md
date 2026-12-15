# Traductions de bnote

Les textes de l'interface sont traduits avec gettext :

- `bnote.pot` : le modèle, la liste de tous les textes à traduire extraits du code (`_("...")`) ;
- `bnote_xx_XX.po` : la traduction d'une langue, modifiable avec Poedit ou un éditeur de texte ;
- `bnote_xx_XX.mo` : la version compilée utilisée par bnote. **Ces fichiers ne sont pas suivis par git** :
  ils sont produits au moment du build et par `update.sh`.

## Outils

- gettext, pour extraire les textes : `sudo apt install gettext`
- Poedit (facultatif), pour traduire : `sudo apt install poedit`

## Mettre à jour les traductions

Après avoir ajouté ou modifié des textes dans le code :

```
./bnote/translation/update.sh
```

Le script se lance depuis n'importe quel dossier. Il :

1. extrait les textes de tous les fichiers `.py` vers `bnote.pot` ;
2. met à jour chaque `.po` (nouveaux textes ajoutés non traduits, textes supprimés marqués obsolètes,
   propositions approximatives marquées « fuzzy », c'est-à-dire « à vérifier ») ;
3. compile les `.mo`.

Ouvrez ensuite le `.po` de votre langue dans Poedit, traduisez les nouvelles entrées et enregistrez.

**N'utilisez pas « Mettre à jour depuis le code » dans Poedit** : l'extraction se fait uniquement avec
`update.sh`, sinon les fichiers changent de format et créent des conflits.

Réglages conseillés dans Poedit (Préférences) :

- désactiver le retour à la ligne automatique des textes longs ;
- la compilation automatique du `.mo` à l'enregistrement peut rester active : le `.mo` est ignoré par git.

Pour seulement compiler les `.mo` (par exemple pour lancer bnote depuis les sources après un `git pull`,
sans gettext installé) :

```
./bnote/translation/update.sh mo
```

## Compilation au moment du build

`setup.py` compile les `.po` en `.mo` à chaque build (`python -m build`, `generate.sh`, `pip install`) :

- dans le wheel (qui ne contient pas les `.po`) ;
- dans le paquet source `.tar.gz`, car `deploy.sh` lance bnote depuis ce dossier.

La compilation utilise `po_tools.py`, écrit uniquement avec la bibliothèque standard de Python :
gettext n'est pas nécessaire pour construire une version.

## Format des fichiers et conflits git

Pour qu'une modification ne touche que les lignes concernées, `update.sh` produit des fichiers stables :

| Réglage | Effet |
|---|---|
| `--sort-output` | entrées triées par ordre alphabétique : deux branches qui ajoutent des textes différents les insèrent à des endroits différents |
| `--add-location=file` | références sans numéro de ligne (`#: ../apps/edt/editor_app.py`) : ajouter une ligne de code ne modifie plus toutes les références |
| `--no-wrap` | pas de coupure des textes longs, donc pas de différence entre gettext et Poedit |
| sans `POT-Creation-Date` | la date ne change plus à chaque exécution |
| `--backup=off` | pas de fichiers `.po~` |

Exécuter `update.sh` deux fois de suite ne modifie rien la seconde fois.

### Travailler par branche

Dans chaque branche de fonctionnalité :

1. écrire le code ;
2. lancer `update.sh` ;
3. traduire les nouveaux textes (au moins les langues que vous maîtrisez) ;
4. committer le code et les traductions ensemble.

### Pilote de fusion (recommandé)

Il reste un conflit fréquent : Poedit écrit la date d'enregistrement (`PO-Revision-Date`) dans l'en-tête,
donc deux branches qui traduisent la même langue entrent en conflit sur cette ligne. Le pilote de fusion
fourni règle ce cas et fusionne les fichiers entrée par entrée. À activer une fois dans chaque clone du dépôt :

```
git config merge.po.name "gettext translations"
git config merge.po.driver "python3 bnote/translation/po_tools.py merge %O %A %B %P"
```

`.gitattributes` l'associe déjà aux fichiers `.po` et `.pot`. Sans cette configuration, git fait sa fusion
habituelle ligne par ligne.

Pour chaque texte, le pilote :

- garde une traduction modifiée d'un seul côté ;
- ajoute les textes ajoutés d'un côté ;
- retire les textes supprimés d'un côté et inchangés de l'autre ;
- si une même traduction a été modifiée différemment des deux côtés, garde celle de la branche courante
  et l'affiche dans le terminal pour vérification.

Le résultat est remis au format de `update.sh` (si gettext est installé). Le pilote fonctionne aussi
quand l'autre version utilise l'ancien format (références avec numéros de ligne, autre ordre), par exemple
lors de la récupération d'une nouvelle version du dépôt officiel. Lancer `update.sh` après une telle
fusion remet le `.pot` à jour à partir du code.

## Règle importante

Ne modifiez pas un texte déjà traduit dans le code (`_("...")`) sans raison : le texte est la clé de la
traduction. Même un changement de majuscule fait perdre la traduction de ce texte dans toutes les langues.
