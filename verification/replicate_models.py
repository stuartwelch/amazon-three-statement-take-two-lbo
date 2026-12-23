"""Rebuild both models in plain Python and compare with the workbooks.

Run from the repository root: python verification/replicate_models.py
Only the Inputs tabs are read for assumptions. Requires openpyxl.
"""
import warnings
from pathlib import Path
import openpyxl

warnings.simplefilter("ignore")
BOOKS = Path(__file__).resolve().parent.parent / "workbooks"


def load(name):
    return openpyxl.load_workbook(BOOKS / name, data_only=True)


def three_statement(ws, case=0):
    """Return a list of yearly dicts. case: 0 base, 1 upside, 2 downside."""
    row = lambda r: [ws.cell(r, c).value for c in range(4, 9)]
    v = lambda ref: ws[ref].value
    g, cogs, sga = row(13 + case), row(18 + case), row(23 + case)
    da, capex, dso, dio, dpo, acc = (row(r) for r in range(30, 36))
    new_debt = row(70)
    days = v("C46")
    rev, cash, ar, inv, ppe, other = (v(x) for x in ("C49", "C56", "C57", "C58", "C59", "C60"))
    ap, accrued, revolver, debt, stock, re = (v(f"C{r}") for r in range(61, 67))
    legacy, issued = debt, 0.0
    out = []
    for t in range(5):
        rev *= 1 + g[t]
        cost = rev * cogs[t]
        ebitda = rev - cost - rev * sga[t]
        dep = rev * da[t]
        interest = legacy * v("C39") + issued * v("C71") + revolver * v("C40")
        pretax = ebitda - dep - interest + cash * v("C41")
        net = pretax - max(0, pretax) * v("C38")
        div = max(0, net) * v("C45")
        ar1, inv1 = rev * dso[t] / days, cost * dio[t] / days
        ap1, acc1 = cost * dpo[t] / days, rev * acc[t]
        cfo = net + dep - (ar1 - ar) - (inv1 - inv) + (ap1 - ap) + (acc1 - accrued)
        cx = rev * capex[t]
        repay = min(legacy, v("C44"))
        before = cash + cfo - cx + new_debt[t] - repay - div
        draw = min(max(v("C42") - before, -revolver), v("C43") - revolver)
        cash, revolver = before + draw, revolver + draw
        ar, inv, ap, accrued = ar1, inv1, ap1, acc1
        legacy, issued = legacy - repay, issued + new_debt[t]
        ppe, re = ppe + cx - dep, re + net - div
        gap = cash + ar + inv + ppe + other - (ap + accrued + revolver + legacy + issued + stock + re)
        out.append(dict(revenue=rev, ebitda=ebitda, net_income=net, fcf=cfo - cx, cash=cash,
                        revolver=revolver, term_debt=legacy + issued, balance_gap=gap))
    return out


def lbo(ws, case=0, entry=None, exit_multiple=None):
    """Return equity in, equity out, MOIC and IRR at the exit year on Inputs."""
    row = lambda r: [ws.cell(r, c).value for c in range(4, 9)]
    v = lambda ref: ws[ref].value
    g, margin = row(34 + case), row(39 + case)
    da, capex, nwc, tax = (row(r) for r in range(45, 49))
    years = v("C10")
    ev = (entry or v("C16")) * v("C15")
    senior0 = senior = v("C22") * v("C15")
    sub = v("C26") * v("C15")
    equity = ev * (1 + v("C17")) + v("C18") * (senior + sub) + v("C19") - senior - sub
    cash, rev = v("C19"), v("C14")
    wc = rev * nwc[0]
    for t in range(years):
        rev *= 1 + g[t]
        ebitda = rev * margin[t]
        interest = senior * v("C23") + sub * v("C27")
        taxes = max(0, ebitda - rev * da[t] - interest) * tax[t]
        fcf = ebitda - interest - taxes - rev * capex[t] - (rev * nwc[t] - wc)
        wc = rev * nwc[t]
        amort = min(senior, v("C24") * senior0)
        sweep = max(0, min(senior - amort, v("C25") * max(0, cash + fcf - amort - v("C19"))))
        senior -= amort + sweep
        cash += fcf - amort - sweep
    out = (exit_multiple or v("C30")) * ebitda - senior - sub + cash
    moic = out / equity
    return equity, out, moic, moic ** (1 / years) - 1


def max_entry(ws, case, target):
    """Highest entry multiple that still earns the target IRR, debt held fixed."""
    lo, hi = 8.0, 60.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lbo(ws, case, entry=mid)[3] > target else (lo, mid)
    return lo


def main():
    ok = True

    def check(label, mine, book, tol=1e-6):
        nonlocal ok
        good = abs(mine - book) <= tol * max(1, abs(book))
        ok &= good
        print(f"{'MATCH' if good else 'DIFF '}  {label:<44}{mine:>18,.4f}{book:>18,.4f}")

    wb = load("AMZN_Three_Statement_Model.xlsx")
    places = [("revenue", "Income Statement", "Revenue"), ("ebitda", "Income Statement", "EBITDA"),
              ("net_income", "Income Statement", "Net income"), ("fcf", "Cash Flow", "Free cash flow (CFO − capex)"),
              ("cash", "Balance Sheet", "Cash"), ("revolver", "Balance Sheet", "Revolver"),
              ("term_debt", "Balance Sheet", "Term debt")]
    print("Amazon three-statement model, Base ($mm)            Python          Workbook")
    years = three_statement(wb["Inputs"])
    for key, tab, label in places:
        r = next(c.row for c in wb[tab]["B"] if c.value == label)
        for t in range(5):
            check(f"{label}, Year {t + 1}", years[t][key], wb[tab].cell(r, 4 + t).value)
    for t in range(5):
        check(f"Balance gap, Year {t + 1}", years[t]["balance_gap"], 0, 1e-3)
    for case, name in enumerate(("Base", "Upside", "Downside")):
        y = three_statement(wb["Inputs"], case)
        short = sum(1 for d in y if d["cash"] < wb["Inputs"]["C42"].value - 0.01)
        print(f"{name}: 5-year FCF {sum(d['fcf'] for d in y):,.0f}, lowest cash {min(d['cash'] for d in y):,.0f}, "
              f"years below minimum {short}")

    wb = load("TTWO_LBO_Model.xlsx")
    ws, ret = wb["Inputs"], wb["Returns"]
    print("\nTake-Two LBO, Base                                  Python          Workbook")
    for label, mine, ref in zip(("Sponsor equity ($mm)", "Exit equity ($mm)", "MOIC", "IRR"), lbo(ws), ("C16", "C27", "C29", "C30")):
        check(label, mine, ret[ref].value)
    for r in range(53, 58):
        for c in range(3, 8):
            en, ex = ret.cell(r, 2).value, ret.cell(52, c).value
            check(f"IRR, entry {en:.1f}x, exit {ex:.0f}x", lbo(ws, entry=en, exit_multiple=ex)[3], ret.cell(r, c).value)
    for case, name in enumerate(("Base", "Upside", "Downside")):
        m = max_entry(ws, case, 0.20)
        price = (m * ws["C15"].value - ws["C54"].value) / ws["C53"].value
        if case == 0:
            check("Highest entry multiple for a 20% IRR", m, ret["C84"].value)
            check("Highest price per share for a 20% IRR", price, ret["C87"].value)
        _, _, moic, irr = lbo(ws, case)
        print(f"{name}: MOIC {moic:.2f}x, IRR {irr:.1%}; a 20% IRR needs entry at or below {m:.1f}x, about ${price:.0f} a share")
    print("\nALL MATCH" if ok else "\nDIFFERENCES FOUND")


if __name__ == "__main__":
    main()
