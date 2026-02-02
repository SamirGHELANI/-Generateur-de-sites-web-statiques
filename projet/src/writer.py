from pathlib import Path
import shutil

def ecrire_html(resultat_generateur, repertoire_sortie, menu_str):
    

    # On crée l'objet Path pour le répertoire de sortie
    rep = Path(repertoire_sortie)
    rep.mkdir(parents=True, exist_ok=True)

    css_source = Path(__file__).parent.parent / "templates" / "style.css"
    css_dest = rep / "style.css"
    if css_source.exists():
        css_content = css_source.read_text(encoding="utf-8")
        css_dest.write_text(css_content, encoding="utf-8")

    for key , items in menu_str.items():

        if items is not None:
            ecrire_html(resultat_generateur , rep ,items )
        else :
            html_name =key.replace(".md", ".html")
            f = rep / html_name
        

            page_info = resultat_generateur[key]
            f.write_text(page_info , encoding ='utf-8')   


