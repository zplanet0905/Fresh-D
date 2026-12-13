"""列出還沒寫的卡：掃描 raise NotImplementedError("卡號 卡名")。

用法（在 backend/ 底下）：python scripts/todo.py [M3]
只列某個功能就在後面加 M1／M2／M3…；--count 只印數量。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERN = re.compile(r'raise NotImplementedError\("([^"]+)"\)')
DEF = re.compile(r"^\s*def (\w+)")


def find_todos():
    rows = []
    for path in sorted(list((ROOT / "app").rglob("*.py")) + list((ROOT / "seed").rglob("*.py"))):
        lines = path.read_text(encoding="utf-8").splitlines()
        func = ""
        for i, line in enumerate(lines, 1):
            m = DEF.match(line)
            if m:
                func = m.group(1)
            hit = PATTERN.search(line)
            if hit:
                rows.append((hit.group(1), func, str(path.relative_to(ROOT)), i))
    return rows


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rows = find_todos()
    if args:
        rows = [r for r in rows if r[0].upper().startswith(args[0].upper())]
    if "--count" in sys.argv:
        print(len(rows))
    else:
        for card, func, path, line in rows:
            print(f"{card:<32} {func:<26} {path}:{line}")
        print(f"\n還沒寫：{len(rows)} 個函式")
