from __future__ import annotations

import json
import os
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any, Dict, List

try:
    import yaml  # type: ignore
except Exception:  # fallback if pyyaml not installed
    yaml = None


@dataclass
class Line:
    description: str
    quantity: float
    unit_price: float

    @property
    def total(self) -> float:
        return round(self.quantity * self.unit_price, 2)


def _load(path: str | os.PathLike[str]) -> Dict[str, Any]:
    p = Path(path)
    with p.open("r", encoding="utf-8") as f:
        if p.suffix in (".yaml", ".yml") and yaml:
            return yaml.safe_load(f)
        return json.load(f)


def _render_html(data: Dict[str, Any]) -> str:
    lines: List[Line] = [
        Line(
            description=str(it.get("description", "")),
            quantity=float(it.get("quantity", 0)),
            unit_price=float(it.get("unit_price", 0)),
        )
        for it in data.get("lines", [])
    ]
    subtotal = round(sum(l.total for l in lines), 2)
    tax_rate = float(data.get("tax_rate", 0.0))
    tax = round(subtotal * tax_rate, 2)
    total = round(subtotal + tax, 2)

    def esc(s: str) -> str:
        return (
            s.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )

    items_html = "\n".join(
        f"<tr><td>{esc(l.description)}</td><td>{l.quantity:g}</td><td>{l.unit_price:.2f}</td><td>{l.total:.2f}</td></tr>"
        for l in lines
    )

    issued = esc(str(data.get("date", date.today().isoformat())))
    who = esc(str(data.get("to", "")))
    from_ = esc(str(data.get("from", "")))
    inv_id = esc(str(data.get("id", "invoice")))

    currency = str(data.get("currency", "USD"))

    return f"""
<!doctype html>
<meta charset='utf-8'>
<title>Invoice {inv_id}</title>
<style>
body {{ font-family: -apple-system, Segoe UI, Roboto, sans-serif; margin: 40px; }}
table {{ width: 100%; border-collapse: collapse; margin-top: 16px; }}
th, td {{ border-bottom: 1px solid #eee; padding: 8px; text-align: left; }}
.totals td {{ border: 0; }}
.right {{ text-align: right; }}
</style>
<h1>Invoice {inv_id}</h1>
<div>From: {from_}</div>
<div>To: {who}</div>
<div>Date: {issued}</div>

<table>
  <thead><tr><th>Description</th><th>Qty</th><th>Unit ({currency})</th><th>Total ({currency})</th></tr></thead>
  <tbody>
    {items_html}
  </tbody>
  <tfoot>
    <tr class='totals'><td colspan='3' class='right'>Subtotal</td><td>{subtotal:.2f}</td></tr>
    <tr class='totals'><td colspan='3' class='right'>Tax</td><td>{tax:.2f}</td></tr>
    <tr class='totals'><td colspan='3' class='right'><strong>Grand Total</strong></td><td><strong>{total:.2f}</strong></td></tr>
  </tfoot>
</table>
"""


def render(invoice_path: str) -> Path:
    data = _load(invoice_path)
    out = Path("dist")
    out.mkdir(parents=True, exist_ok=True)
    inv_id = str(data.get("id", Path(invoice_path).stem))
    html = _render_html(data)
    dest = out / f"{inv_id}.html"
    dest.write_text(html, encoding="utf-8")
    return dest


def main() -> None:
    import sys

    if len(sys.argv) < 2:
        print("Usage: python -m invoicemaker.render invoices/<file>.yml", file=sys.stderr)
        raise SystemExit(2)
    path = sys.argv[1]
    out = render(path)
    print(out)


if __name__ == "__main__":
    main()
