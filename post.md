# Lagos Road Safety Analytics: Turning a Dashboard Brief into an Evidence-Aware Analytics Product

Road safety analysis depends on more than attractive charts. Decision-makers need to explore incident patterns, compare locations, understand what the data can support, and see where stronger evidence is still needed.

I developed the **Lagos Road Safety Analytics Dashboard** as a portfolio project to demonstrate that end-to-end workflow. It brings incident summaries, filters, visual analysis, and a trained model into one Streamlit application, while making the limits of the sample data clear.

## The problem

A useful road safety dashboard needs to answer practical questions:

- Where are the most incident records?
- How do severity, reported causes, weather, traffic signals, and time of day vary?
- Can users narrow the analysis to a period, area, road type, or signal status?
- Does the available data support an accident-risk prediction?

The starting point was a design reference, not a verified operational dataset. It included no confirmed crash coordinates or traffic-exposure measures, so it could not support a real hotspot map or exposure-adjusted risk rates. The challenge was to build an interactive analysis experience without presenting illustrative data as official Lagos statistics.

## How I approached it

I created a Streamlit dashboard with nine sections: Overview, Accident Hotspots, Traffic Lights, Causes & Factors, Environmental, Severity Analysis, Traffic Flow, Prediction, and About.

The app uses a deterministic synthetic dataset of **4,832 incident rows across 10 Lagos areas for 2025**. Sidebar filters update the dashboard’s charts and summaries. The hotspot view lets users select an area and inspect its record count, severity breakdown, and generated cause labels. Because the records contain no verified coordinates, the map image is clearly identified as a reference visual; area counts are shown as counts, not location-risk rankings.

For prediction, I trained a regularized logistic regression model in NumPy using an 80/20 stratified training and holdout split. The model estimates the probability that a generated incident row is labeled Fatal or Serious, based on selected scenario conditions. The Prediction page also reports holdout metrics so users can assess whether the model has useful signal.

I refined the interface with Lagos branding, responsive charts, visible navigation, chart legends, fixed header spacing, and light and dark appearance options.

## Results and what the analysis showed

The result is a working, filterable dashboard that brings several forms of incident analysis into one place. Users can compare generated records across areas and explore severity, cause labels, weather, signals, and time periods.

The model evaluation produced a **ROC AUC of about 0.525**. Its holdout accuracy was about **61.5%**, matching the majority-class baseline, and its log loss was marginally worse than the baseline. In other words, the model trained successfully, but these synthetic records provide little predictive signal. The dashboard makes that outcome visible instead of presenting the estimate as a dependable forecast.

## Outcome

The project demonstrates both the product work and the analytical judgment needed for a road safety dashboard:

- Built an interactive analytics experience with global filters and multiple analysis views.
- Added area-level exploration while distinguishing record volume from actual hotspot risk.
- Trained and evaluated a severity model, then surfaced its weak results honestly.
- Documented the evidence needed for a stronger future analysis: verified crash records, coordinates, consistent severity definitions, traffic exposure, and time-based validation.

The main lesson is that a polished dashboard cannot compensate for weak or synthetic evidence. A responsible analytics product should help people explore what is available while making clear what the data cannot yet establish.

**Tools:** Python, Streamlit, pandas, NumPy, and Plotly.

**Data note:** All bundled incident records are synthetic and for demonstration only. They are not official Lagos State crash statistics, and the dashboard’s outputs should not be used to guide real-world road safety decisions.
