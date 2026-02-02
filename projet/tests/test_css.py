def test_css_inclusion():
    from src.generateur import generer_page 
    html = generer_page("Test","<p>Hello</p>","<ul><li>Menu</li></ul>")
    assert '<link rel=stylesheet"' in html