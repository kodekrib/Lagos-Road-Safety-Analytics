"""Build deterministic illustrative Lagos road incident records."""
from pathlib import Path
import csv
import random
from datetime import date, timedelta

SEED = 20261229
TOTAL = 4832


def build_data() -> list[dict]:
    rng = random.Random(SEED)
    areas = ["Ikeja", "Surulere", "Lagos Island", "Lekki", "Apapa", "Yaba", "Ojota", "Agege", "Ikorodu", "Badagry"]
    cause_names = ["Speeding", "Reckless driving", "Poor road condition", "Distracted driving", "Drink driving", "Other"]
    def weighted(items, weights):
        return rng.choices(items, weights=weights, k=1)[0]

    rows = []
    severity_pool = ["Fatal"] * 612 + ["Serious"] * 1248 + ["Minor"] * 1972 + ["Property only"] * 1000
    rng.shuffle(severity_pool)
    for i in range(TOTAL):
        month = weighted(range(1, 13), [.075,.072,.078,.076,.083,.080,.082,.078,.079,.085,.102,.110])
        incident_date = date(2025, month, rng.randint(1, 28))
        hour = weighted(range(24), [.015,.01,.008,.006,.005,.008,.02,.055,.075,.055,.035,.03,.03,.032,.035,.04,.055,.085,.11,.105,.075,.055,.04,.025])
        area = weighted(areas, [.16,.14,.13,.12,.11,.10,.09,.07,.05,.03])
        cause = weighted(cause_names, [.32,.27,.18,.10,.08,.05])
        weather = weighted(["Dry", "Rainy"], [.77,.23])
        signal = weighted(["Functioning", "Faulty", "Non-operational", "No signal nearby"], [.72*.41,.18*.41,.10*.41,.59])
        rows.append({"Incident ID": f"LAG-{i+1:05d}", "Date": incident_date.isoformat(), "Month": incident_date.strftime("%Y-%m"),
                     "Area": area, "Severity": severity_pool[i], "Cause": cause, "Weather": weather,
                     "Traffic signal status": signal, "Road type": weighted(["Arterial","Local","Expressway","Intersection"],[.34,.28,.18,.20]),
                     "Hour": hour, "Day of week": weighted(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],[.14,.14,.14,.14,.17,.14,.13]),
                     "Near traffic signal": signal != "No signal nearby"})
    return rows


if __name__ == "__main__":
    destination = Path(__file__).resolve().parents[1] / "data" / "lagos_road_incidents_synthetic.csv"
    destination.parent.mkdir(parents=True, exist_ok=True)
    rows = build_data()
    with destination.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {TOTAL:,} synthetic records to {destination}")
