# Amazon three-statement model and Take-Two LBO

Two finance models on real companies, built in Excel from SEC filings: a linked five-year forecast for Amazon and a hypothetical leveraged buyout of Take-Two Interactive.

**[Portfolio](https://stuartwelch.github.io/)** | **[Methodology](METHODOLOGY.md)** | **[Data sources](DATA_SOURCES.md)** | **[Verification](VERIFICATION.md)**

## Summary

| Model | Question | Answer (Base case) |
|---|---|---|
| Amazon (AMZN) three-statement | Can Amazon fund its data-center build from its own cash? | Not fully. Five-year free cash flow is −$189bn, and cash falls to $2.1bn in FY2029 with the revolver fully drawn. |
| Take-Two (TTWO) LBO | What could a buyer pay and still earn 20% a year? | About $123 a share, against a $209.97 price. At a 25% premium ($262.46) the deal returns −1.7% a year. |

The Take-Two case is a screening exercise. No bid is known or implied.

## Download the workbooks

| File | Contents |
|---|---|
| [AMZN_Three_Statement_Model.xlsx](https://github.com/stuartwelch/amazon-three-statement-take-two-lbo/raw/main/workbooks/AMZN_Three_Statement_Model.xlsx) | Income statement, balance sheet and cash flow, FY2025 actual to FY2030 |
| [TTWO_LBO_Model.xlsx](https://github.com/stuartwelch/amazon-three-statement-take-two-lbo/raw/main/workbooks/TTWO_LBO_Model.xlsx) | Sources and uses, debt schedule, IRR, MOIC and sensitivity tables |

## Amazon: key findings

- **Growth:** Revenue rises from $717bn to $1.39tn (14.2% a year) and EBITDA margin from 17.0% to 32.6%.
- **Capex:** Capital spending totals $1.54tn over five years, almost all of the $1.55tn of EBITDA. Free cash flow turns positive in FY2030.
- **The CASH GAP flag is a result, not an error:** Cash ends below the $50bn minimum in FY2028 and FY2029. Only debt already raised is included, so the model shows what is left to fund: roughly $48bn.

![Amazon three-statement dashboard](screenshots/AMZN_Three_Statement_Dashboard.png)

**Cash flow statement**

![Amazon cash flow statement](screenshots/AMZN_Cash_Flow.png)

## Take-Two: key findings

- **Price:** The offer is 54.7x trailing EBITDA, because the trailing year ends seven weeks before the GTA VI launch.
- **Growth cannot carry it:** EBITDA grows 2.7 times, but selling at 18.0x cancels the gain. A $44.2bn equity check returns $40.6bn.
- **Cases:** The highest price that earns 20% is about $163 a share in the Upside case and $65 in the Downside case. The **Returns** tab calculates it live, so it updates with any input.

![Take-Two LBO dashboard](screenshots/TTWO_LBO_Dashboard.png)

**Returns and sensitivity**

![Take-Two returns and sensitivity](screenshots/TTWO_Returns_and_Sensitivity.png)

## Limitations

- Forecasts beyond guidance and consensus are assumptions. Each one is labeled in the **Sources** tab.
- Interest is charged on opening balances, which avoids circular formulas but is less exact than average balances.
- The Amazon model leaves out 2026 investment gains and about $64bn of acquisitions and private investments, so real funding needs are higher.
- The Take-Two model uses net bookings as revenue and adds back stock compensation, with a cash replacement cost charged through capex. Covenants, a management option pool and rate hedges are left out.
- The Take-Two price and trailing figures are dated Dec 21, 2026 and Sept 30, 2026.

## How to use a workbook

1. Download the file and open it in Excel. Click **Enable Editing** if prompted.
2. Start on **Dashboard**. **Guide** explains the concepts.
3. Change the yellow cells on **Inputs**. The scenario cell switches every tab between Base, Upside and Downside.
4. Read **Checks** before relying on a result. **Sources** logs where each input came from.

## About

Built by Stuart Welch. [LinkedIn](https://www.linkedin.com/in/stuartwwelch/) | [Portfolio](https://stuartwelch.github.io/)

Educational analysis based on public information. Not investment advice. Results are dated and depend on the assumptions shown.
