# Power BI executive reporting handoff

This project provides a separate Power BI reporting path. The Streamlit app is the interactive demonstration; it does not embed or require Power BI.

## Import the demo

1. In Power BI Desktop, choose **Get data → Text/CSV**.
2. Select `data/lagos_road_incidents_synthetic.csv` and load the `lagos_road_incidents_synthetic` table.
3. Confirm `Date` is a Date field, `Hour` is a whole number, and the other columns are text or Boolean as appropriate.
4. Add a date table and relate its date column to the incident `Date` column. Mark it as the model's date table.
5. Add slicers for date, area, road type, severity, cause, weather, and traffic signal status.

## Suggested executive pages

- **Executive overview:** incident count, fatal and serious counts, monthly trend, and an explicit synthetic-data banner.
- **Location and contributing factors:** area volume ranking, cause mix, and road type. Do not present area counts as risk without exposure denominators.
- **Severity and operating conditions:** severity categories, weather, peak hour/day, and signal status.
- **Data quality and definitions:** source coverage, missingness, duplicate handling, coding definitions, and exposure-data readiness.

## Starter measures (DAX)

```DAX
Incident Records = COUNTROWS(lagos_road_incidents_synthetic)
Fatal Records =
CALCULATE(
    [Incident Records],
    lagos_road_incidents_synthetic[Severity] = "Fatal"
)
Serious Records =
CALCULATE(
    [Incident Records],
    lagos_road_incidents_synthetic[Severity] = "Serious"
)
Minor Records =
CALCULATE(
    [Incident Records],
    lagos_road_incidents_synthetic[Severity] = "Minor"
)
Records Near Signals =
CALCULATE(
    [Incident Records],
    lagos_road_incidents_synthetic[Near traffic signal] = TRUE()
)
```

These count incident rows, not necessarily people injured or unique crashes in an operational source. Confirm the unit of record before reusing the measures. Do not label `Incident Records` as an accident rate without a valid exposure denominator. Do not use the Streamlit illustrative risk score as a Power BI forecast.

The demo file is synthetic and must remain labelled as such in any report or screenshot.

## Decision-led reporting

Use the project's [`reports/executive_decision_brief.md`](../reports/executive_decision_brief.md) as the narrative companion to the Power BI report. It covers the decision requested, interpretation of the demo figures, investment sequencing, assumptions to challenge, a 90-day evidence plan, and measures for a later pilot decision.

Structure each executive page around a decision:

- **What problem needs attention?** Show harm severity and trend, with the period, source coverage, numerator, and denominator visible.
- **Where should teams investigate?** Rank validated locations by severe outcomes and exposure-adjusted risk; show reporting completeness and uncertainty alongside the ranking.
- **What action is feasible?** Tie each shortlist item to a named owner, intervention, cost range, delivery date, and measurable outcome.
- **Did the intervention work?** Show baseline, comparison, exposure change, outcome change, implementation fidelity, and cost per adjusted severe outcome avoided.

Put a short decision statement near the top of every page. For example: “Approve the data-validation phase; defer site-level capital decisions until the location and exposure measures are verified.” Update that sentence when the evidence changes. A visual should either support the decision, explain uncertainty, or identify the next data requirement.

Do not convert synthetic values into management targets or savings claims. The current 12.4 per 10,000 vehicles figure and risk score are template illustrations only. The current area counts, cause allocation, traffic-signal status, and peak hour are generated inputs, not operational findings. Use verified local costs and an approved avoided-harm method before presenting a financial return.
