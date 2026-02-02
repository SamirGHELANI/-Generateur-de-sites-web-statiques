import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from menu import menu_structure , generate_menu

def test_menu_str(tmp_path):
    base = Path(__file__).parent /"test_data"

    result = menu_structure(base)

    assert "a.md" in result
    assert "b.md" in result
    assert "sub" in result
    assert "c.md" in result["sub"]

    html = generate_menu(result)
    assert '<li>sub' in html
    assert '<a href="a.html">a</a>' in html
    assert '<a href="b.html">b</a>' in html
    assert '<a href="c.html">c</a>' in html
    