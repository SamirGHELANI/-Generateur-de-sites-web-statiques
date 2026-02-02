import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from reader import load_markdown

def test_load_file (tmp_path):
    file = tmp_path / "test.md"
    file.write_text("#salut md")
    result = load_markdown(file)
    assert result[0]["name"] == "test.md"
    assert "#salut md" in result[0]["content"]

def test_load_dir(tmp_path):
    (tmp_path /"a.md").write_text("a")
    (tmp_path /"b.md").write_text("b")
    result = load_markdown(tmp_path)
    names = [item["name"] for item in result]
    assert set(names) == {"a.md", "b.md"}
    assert "a" in result[1]["content"]
    assert "b" in result[0]["content"]

def test_load_not_md (tmp_path):
    file = tmp_path /"test.txt"
    file.write_text("not markdown")
    try :
        load_markdown(file)
        assert False, "Expected ValueError"
    except ValueError:
        pass    