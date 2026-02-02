import markdown
from pathlib import Path


def extraire_entete_et_contenu(texte_md):
    """
    Sépare l'entête (entre --- ... ---)
    du reste du contenu Markdown.
    Retourne :
      - entete_dict : les clés/valeurs de l'entête
      - entete_lignes : les lignes brutes de l'entête
      - contenu_md : le contenu markdown
    """
    lignes = texte_md.splitlines()
    entete_dict = {}
    entete_lignes = []
    contenu_lignes = []

    # si le fichier commence par ---
    if lignes and lignes[0].strip() == "---":
        i = 1

        # on lit les lignes d'entête jusqu'à la deuxième ---
        while i < len(lignes) and lignes[i].strip() != "---":
            ligne = lignes[i]
            entete_lignes.append(ligne)

            # on essaye de découper "clé : valeur"
            if ":" in ligne:
                cle, valeur = ligne.split(":", 1)
                cle = cle.strip()
                valeur = valeur.strip()
                entete_dict[cle] = valeur

            i += 1

        # on saute la ligne --- de fin si elle existe
        if i < len(lignes) and lignes[i].strip() == "---":
            i += 1

        # le reste = contenu markdown
        contenu_lignes = lignes[i:]
    else:
        # pas d'entête, tout est du contenu
        contenu_lignes = lignes

    contenu_md = "\n".join(contenu_lignes)
    return entete_dict, entete_lignes, contenu_md


def convertir_markdown_dict(dict_fichiers_md):
   
    resultat = {}

    for nom_fichier, texte_md in dict_fichiers_md.items():
        # on récupère l'entête + le contenu
        entete_dict, entete_lignes, contenu_md = extraire_entete_et_contenu(texte_md)

        # titre : on essaye d'abord "title" ou "titre",
        # sinon on prend le nom de fichier sans extension
        titre = None
        if "title" in entete_dict:
            titre = entete_dict["title"]
        elif "titre" in entete_dict:
            titre = entete_dict["titre"]
        else:
            titre = Path(nom_fichier).stem.replace("_", " ").replace("-", " ").title()

        # construction de l'entête HTML
        # on respecte l'ordre des lignes d'origine
        # mais on enlève la ligne de titre
        lignes_entete_filtrees = []
        for ligne in entete_lignes:
            if not ligne.strip():
                continue

            if ":" in ligne:
                cle, valeur = ligne.split(":", 1)
                cle_strippe = cle.strip().lower()

                # on ne remet pas la ligne de titre dans l'entête HTML
                if cle_strippe in ("titre", "title"):
                    continue

                ligne_finale = f"{cle.strip()} : {valeur.strip()}"
            else:
                # si la ligne ne contient pas ":", on la garde telle quelle
                ligne_finale = ligne.strip()

            lignes_entete_filtrees.append(ligne_finale)

        entete_html = ""
        for ligne in lignes_entete_filtrees:
            entete_html += f"<p>{ligne}</p>"

        # conversion du contenu markdown en HTML
        content_html = markdown.markdown(
            contenu_md,
            extensions=["extra", "tables", "toc"]
        )

        # on stocke le résultat pour ce fichier
        resultat[nom_fichier] = {
            "titre": titre,
            "entete": entete_html,
            "content_html": content_html,
        }

    return resultat



