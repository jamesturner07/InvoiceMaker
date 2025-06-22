#!/usr/bin/env bash
set -euo pipefail

mkdir -p invoices
cat > invoices/sample2.yml <<YML
id: INV-0002
from: James Turner
to: Beta LLC
date: 2025-06-21
tax_rate: 0.05
lines:
  - description: Feature work (sprint 2)
    quantity: 10
    unit_price: 120
  - description: Review + handoff
    quantity: 2
    unit_price: 120
YML

echo "wrote invoices/sample2.yml"

