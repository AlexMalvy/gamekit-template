import ast
from pathlib import Path


def test_main_imports_pygame_for_pygbag():
    # pygbag decides which packages to download by scanning main.py's own import lines only.
    # pygame-ce is only imported inside gamekit, so main.py must import it explicitly, or the
    # browser gets an empty `pygame` module.
    tree = ast.parse((Path(__file__).parent.parent / "main.py").read_text())
    imported = {alias.name.split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}
    assert "pygame" in imported
