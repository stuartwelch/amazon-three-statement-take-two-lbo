# Verification

Checked December 22, 2026.

| Check | Result |
|---|---|
| All 1,006 formulas recalculated from scratch in a second spreadsheet engine. Saved Base values match, and the Upside and Downside cases run with no errors | Pass |
| Amazon revenue, EBITDA, net income, free cash flow, cash, revolver and debt rebuilt in Python for all five years | Match |
| Take-Two equity in, equity out, MOIC, IRR, the 25-cell IRR table and the highest price for a 20% IRR rebuilt in Python | Match |
| Built-in checks, Take-Two | 9 of 9 pass in the Base case. In the Downside case, cash falls below its \$1bn minimum and interest coverage dips to 1.4x, and the checks flag both |
| Built-in checks, Amazon | 8 of 9 pass in the Base and Upside cases and 7 of 9 in the Downside case. The others flag cash shortfalls, which are a finding |

Rerun with `python verification/replicate_models.py` (needs `openpyxl`). The last output is in [results.txt](verification/results.txt).
