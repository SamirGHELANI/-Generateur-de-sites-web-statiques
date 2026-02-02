# tests/test_convertisseur.py
import sys
from pathlib import Path

 On ajoute le dossier src au PYTHONPATH
ROOT = Path(__file__).resolve().parents[1]  # dossier racine du projet (grp)
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from convertisseur import extraire_entete_et_contenu, convertir_markdown_dict


def test_extraire_entete_et_contenu_avec_entete():
    texte_md = """---
titre: Accueil
date: 2025-11-22
auteur: Melissa
---

# Bonjour
Ceci est un test.
"""
    entete, contenu = extraire_entete_et_contenu(texte_md)

    assert entete == {
        "titre": "Accueil",
        "date": "2025-11-22",
        "auteur": "Melissa",
    }

    assert contenu.startswith("# Bonjour")
    assert "titre: Accueil" not in contenu
    assert "auteur: Melissa" not in contenu


def test_extraire_entete_et_contenu_sans_entete():
    texte_md = """# Titre
Ceci est une page sans entete.
"""
    entete, contenu = extraire_entete_et_contenu(texte_md)

    assert entete == {}
    assert contenu.startswith("# Titre")
    assert "sans entete" in contenu


def test_convertir_markdown_dict_avec_et_sans_entete():
    dict_markdown = {
        "accueil.md": """---
titre: Accueil
date: 2025-11-22
---

# Bonjour
Bienvenue sur mon site.
""",
        "simple.md": """# Page simple

Ceci est une page sans entete.
"""
    }

    resultat = convertir_markdown_dict(dict_markdown)

    assert "accueil.md" in resultat
    assert "simple.md" in resultat

    accueil = resultat["accueil.md"]

    assert accueil["entete"]["titre"] == "Accueil"
    assert accueil["entete"]["date"] == "2025-11-22"

    html_accueil = accueil["html"]
    assert "<h1>Accueil</h1>" in html_accueil
    assert "<h1>Bonjour</h1>" in html_accueil

    simple = resultat["simple.md"]
    assert simple["entete"] == {}

    html_simple = simple["html"]
    assert "<h1>Simple</h1>" in html_simple
    assert "<h1>Page Simple</h1>" in html_simple or "<h1>Page simple</h1>" in html_simple


def test_convertir_markdown_dict_nom_fichier_complexe():
    dict_markdown = {
        "ma-page_super.md": """# Contenu

Texte.
"""
    }

    resultat = convertir_markdown_dict(dict_markdown)

    assert "ma-page_super.md" in resultat
    page = resultat["ma-page_super.md"]

    assert page["entete"] == {}

    html_page = page["html"]
    assert "<h1>Ma Page Super</h1>" in html_page
