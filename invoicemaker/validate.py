from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable, List

try:
    import yaml  # type: ignore
except Exception:
    yaml = None


REQUIRED_FIELDS = ["id", "from", "to", "date", "lines"]


def _iter_files(root: Path) -> Iterable[Path]:
    for p in root.rglob("*.yml"):
        yield p
    for p in root.rglob("*.yaml"):
        yield p
    for p in root.rglob("*.json"):
        yield p


def _load(p: Path) -> Dict[str, Any]:
    with p.open("r", encoding="utf-8") as f:
        if p.suffix in (".yaml", ".yml") and yaml:
            return yaml.safe_load(f)
        return json.load(f)


def validate_dir(root: str | Path) -> List[str]:
    rootp = Path(root)
    errors: List[str] = []
    for p in _iter_files(rootp):
        try:
            data = _load(p)
        except Exception as e:  # capture parse errors
            errors.append(f"{p}: parse error: {e}")
            continue
        for k in REQUIRED_FIELDS:
            if k not in data:
                errors.append(f"{p}: missing field '{k}'")
    return errors


def main() -> None:
    import sys

    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("invoices")
    errs = validate_dir(root)
    if errs:
        print("\n".join(errs))
        raise SystemExit(1)


if __name__ == "__main__":
    main()

