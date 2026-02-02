from pathlib import Path

def load_markdown(path):
	# il existe ? 
    if not path.exists():
        raise FileNotFoundError(f"Path does not exist: {path}")
	# c'est un fichier .md ?
    md_files = {}
    if path.is_file():
        if path.suffix.lower() != ".md":
            raise ValueError(f"Not a markdown file: {path}")
        
        md_files[path.name] = path.read_text(encoding="utf-8")
        return md_files
	# repertoire alors ?
    if path.is_dir():
        
        for file in path.rglob("*.md"):
            md_files[file.name] = file.read_text(encoding="utf-8")

        if not md_files: 
            raise ValueError(f"No markdown files found in directory: {path}")
    
        return md_files
	#rien ? ok
    raise ValueError(f"Invalid path: {path}")
