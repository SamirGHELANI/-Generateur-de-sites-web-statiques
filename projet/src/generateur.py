from menu import *
from jinja2 import Environment, FileSystemLoader
from pathlib import Path

def generer_page_html(data_dict, path):
    try:
        CURR_DIR = Path(__file__).parent
        PROJECT_DIR = CURR_DIR.parent
        TEMPLATE_DIR = PROJECT_DIR / "templates"
        env = Environment(loader=FileSystemLoader(str(TEMPLATE_DIR)))
        template = env.get_template('template.html')
        menu_html = generate_menu(menu_structure(path))
    except FileNotFoundError:
        raise FileNotFoundError("Templates introuvables")
    except PermissionError:
        raise PermissionError("Permission refusée pour accéder aux templates")
    except Exception as e:
        raise RuntimeError(f"Erreur lors du chargement du template : {e}")

    if not isinstance(data_dict, dict):
        raise TypeError("data_dict doit être un dictionnaire")

    pages_html = {}
    
    for page_name, page_info in data_dict.items():
            dict_f = {
                "titre": page_info["titre"],
                "entete": page_info["entete"],
                "menu": menu_html,
                "html": page_info["content_html"]
            }
            pages_html[page_name] = template.render(dict_f)
 
    return pages_html
