from pathlib import Path
import shutil

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"}

def copier_images(repertoire_entree, repertoire_sortie):
    rep_entree = Path(repertoire_entree)
    rep_sortie = Path(repertoire_sortie)
    rep_sortie.mkdir(parents=True, exist_ok=True)

    for fichier in rep_entree.rglob("*"):
        if fichier.is_file() and fichier.suffix.lower() in IMAGE_EXTENSIONS:
            rel = fichier.relative_to(rep_entree)
            dest = rep_sortie / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(fichier, dest)
