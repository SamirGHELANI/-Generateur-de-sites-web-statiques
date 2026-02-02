from pathlib import Path
 
def menu_structure(path):
    p = Path(path)
    result = {}

    for entry in p.iterdir():
        if entry.is_dir():
            sous_dossier = menu_structure(entry)
            if sous_dossier:
                result[entry.name] = sous_dossier
        elif entry.is_file() and entry.suffix.lower()==".md":
            result[entry.name] = None

    return result

def generate_menu(d):
    html = ""
    for key, items in d.items():
        if items is None:  # fichier
            html += f'<li><a href="{key.replace(".md",".html")}">{key.replace(".md","")}</a></li>'
        else:  # dossier
            html += f'<li>{key}<ul>'
            html += generate_menu(items)  # appel récursif directement sur le sous-dictionnaire
            html += '</ul></li>'
    return html