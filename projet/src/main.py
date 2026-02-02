import argparse
from pathlib import Path
from menu import menu_structure, generate_menu
from generateur import *
from reader import *
from writer import *
from converter import *
from assets import *

CURRENT_DIR = Path(__file__).parent
PROJECT_DIR = CURRENT_DIR.parent
DEFAULT_SOURCE = PROJECT_DIR / "dossier"
DEFAULT_OUTPUT = PROJECT_DIR / "build"

def main():
    parser = argparse.ArgumentParser(description="Générer un site HTML à partir de fichiers Markdown")
    parser.add_argument("-f", "--folder", type=str, default=DEFAULT_SOURCE)
    parser.add_argument("-s", "--sortie", type=str, default=DEFAULT_OUTPUT)

    args = parser.parse_args()

    source_path = Path(args.folder)
    sortie_path = Path(args.sortie)

    try:
        md_files = load_markdown(source_path)
    except FileNotFoundError:
        print("Dossier source introuvable")
        return
    except PermissionError:
        print("Permission refusée pour lire le dossier source")
        return
    except ValueError as e:
        print(e)
        return
    except Exception as e:
        print(f"Erreur lors de la lecture des fichiers markdown : {e}")
        return

    data_dict = convertir_markdown_dict(md_files)
    try:
        pages_html = generer_page_html(data_dict, source_path)
    except FileNotFoundError as e:
        print(e)
        return
    except PermissionError as e:
        print(e)
        return
    except TypeError as e:
        print(e)
        return
    except KeyError as e:
        print(e)
        return
    except RuntimeError as e:
        print(e)
        return
    except Exception as e:
        print(f"Erreur inattendue lors de la génération HTML : {e}")
        return
    menu = menu_structure(source_path)
    copier_images(source_path, sortie_path)
    ecrire_html(pages_html, sortie_path,menu )

    print(f"Site généré dans : {sortie_path}")

if __name__ == "__main__":
    main()
