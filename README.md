# Lagos-Road-Safety-Analytics

A Streamlit and Plotly demonstration for reviewing road traffic safety and accident analysis concepts for Lagos State, Nigeria. The interface follows the supplied reference image's dark navy dashboard layout and includes the Lagos crest and skyline header, executive KPI cards, accident trends and hotspots, traffic signal performance, causes, severity, weather, peak periods, an illustrative risk index, and road safety recommendations.

## Data status

The bundled `data/lagos_road_incidents_synthetic.csv` contains 4,832 deterministic synthetic incident rows for 2025. It is generated for the dashboard demonstration and does not represent actual crash reports, real people, verified locations, traffic signal records, or official Lagos State statistics. Every dashboard view states this clearly. No accident rate is calculated because the dataset has no vehicle or vehicle-kilometre exposure denominator. The displayed risk index is a simple illustrative score, not a predictive model or forecast.

The 4,832 count and severity totals are illustrative values informed by the supplied design reference. They are not evidence about Lagos road safety. The Prediction page fits a scikit-learn multiclass logistic regression model to a chronological training split and compares its holdout accuracy with a most-common-class baseline. Its synthetic labels have little predictive signal, so its output is a software demonstration rather than an operational forecast.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

## Explore the data in Jupyter

Install the project dependencies, then start Jupyter from the project root:

```bash
python -m pip install -r requirements.txt
jupyter notebook notebooks/lagos_road_safety_analysis.ipynb
```

The notebook loads the CSV into a Pandas dataframe and presents data summaries and Matplotlib charts, followed by an exploratory severity-classification workflow. Its chronological holdout, majority-class baseline, and evaluation charts provide a starting point for future analysis. The bundled records are synthetic and should not be interpreted as official road safety statistics or used to make real-world predictions.

Regenerate the deterministic CSV with the Python standard library:

```bash
python3 src/build_demo_data.py
```

## Dashboard features

- Filters for time period, area, road type, and traffic signal status
- KPI cards for total incidents and fatal, serious, and minor severity categories
- Monthly trend, area volume ranking, causes, signal status, severity, and weather views
- Peak day and hour charts
- A synthetic risk index and recommendations framed as review prompts
- Filtered synthetic CSV export for further analysis

The hotspot panel uses the map image from the supplied visual reference. It is not generated from incident coordinates. Area counts elsewhere rank synthetic record volumes, not exposure-adjusted risk.

## Stakeholder report

[`reports/executive_decision_brief.md`](reports/executive_decision_brief.md) is the decision-led narrative companion. It explains the demo figures, challenges assumptions, lays out a staged business case, and asks stakeholders to validate the evidence before authorizing a focused pilot. The dashboard's **Executive interpretation and stakeholder decisions** panel gives a filtered summary and lets readers download the brief.

## Separate Power BI executive report

A Power BI handoff guide is in [`powerbi/README.md`](powerbi/README.md). Import the bundled CSV as a separate Power BI report source and use the guide's measures and page plan. Replace the demo file only with an approved source extract after its owner confirms definitions, coverage, severity coding, location fields, deduplication, privacy controls, and exposure denominators.
