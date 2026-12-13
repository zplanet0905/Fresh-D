"""檢查：功能之間只能 import 對方的 provides.py（docs/07、08）。CI 紅燈就是有人 import 了別人的 service.py 等。"""
import ast
import re
from pathlib import Path

APP = Path(__file__).resolve().parent.parent / "app"
MODULE = re.compile(r"^m\d_\w+$")


def _violations():
    bad = []
    for mod_dir in sorted(p for p in APP.iterdir() if p.is_dir() and MODULE.match(p.name)):
        for path in mod_dir.rglob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                targets = []
                if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                    parts = node.module.split(".")
                    targets.append(parts)
                    if parts[:2] == ["app", mod_dir.name] or len(parts) < 2:
                        continue
                    if len(parts) == 2 and MODULE.match(parts[1]):
                        # from app.m3_inventory import provides
                        names = {a.name for a in node.names}
                        if names - {"provides"}:
                            bad.append(f"{path.relative_to(APP)}:{node.lineno} import {node.module} {names}")
                        continue
                elif isinstance(node, ast.Import):
                    for a in node.names:
                        targets.append(a.name.split("."))
                for parts in targets:
                    if len(parts) >= 2 and parts[0] == "app" and MODULE.match(parts[1]) and parts[1] != mod_dir.name:
                        if not (len(parts) >= 3 and parts[2] == "provides"):
                            bad.append(f"{path.relative_to(APP)}:{node.lineno} import {'.'.join(parts)}")
    return bad


def test_only_import_provides():
    assert _violations() == []
