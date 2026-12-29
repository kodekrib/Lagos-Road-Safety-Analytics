# Lagos Road Safety Analytics — Executive Decision Brief

**Audience:** Lagos State transport and road-safety leadership, traffic operations, emergency services, data owners, and implementation partners  
**Purpose:** Agree the first evidence-building action and the conditions for a focused road-safety pilot  
**Data status:** Demonstration only. Every number below comes from deterministic synthetic records and is not a Lagos State statistic.

## Decision requested

Approve a short, owned data-validation and hotspot-review phase, then decide whether a tightly scoped safety pilot is justified. Nominate one accountable sponsor and one data steward to assemble a verified crash extract with reliable dates, severity, geocoding, contributing-factor definitions, and traffic exposure.

Do not commit large infrastructure or enforcement spend from this dashboard. The current records can show how a decision report might work; they cannot show where Lagos residents face the highest actual risk or which intervention will prevent crashes.

## The problem to solve

Road-safety teams need to decide where scarce engineering, signal-maintenance, enforcement, and public-education resources can prevent the greatest harm. Raw incident counts are useful for finding workload and places to inspect, but they do not distinguish a busy corridor from a dangerous one. A defensible investment decision needs severity, location confidence, traffic exposure, intervention cost, and a credible way to compare outcomes over time.

The dashboard is intended to make those questions visible in one operating view. Its commercial value is decision quality: direct attention to the most consequential and supportable opportunities, test interventions, and avoid scaling spend on a misleading ranking.

## What the demonstration numbers say

The seed dataset contains **4,832 synthetic incident rows for 2025**. Its assigned severity categories are:

| Demonstration category | Rows | Share | What the number can illustrate |
|---|---:|---:|---|
| Fatal | 612 | 12.7% | The layout can keep the most consequential category visible |
| Serious | 1,248 | 25.8% | The layout can separate serious from minor outcomes |
| Minor | 1,972 | 40.8% | The layout can show the largest injury-severity category in this seed |
| Property only | 1,000 | 20.7% | The full record total includes incidents without an injury category |

Fatal plus serious categories total **1,860 rows (38.5%)** in this synthetic file. These are incident-row labels, not verified people injured or deaths. This share is not a measured Lagos severity rate.

The generated cause labels assign **Speeding** to 1,567 rows (32.4%) and **Reckless driving** to 1,329 rows (27.5%). Together, the two categories make up 59.9% of the synthetic records. This is a useful way to demonstrate a cause-mix chart. It is not evidence that driver behaviour explains 59.9% of real crashes: cause coding is not sourced or validated, and contributing factors may overlap in real reporting.

The synthetic area counts are highest in Ikeja (747), Surulere (682), and Lagos Island (647). Together they represent 43.0% of the demonstration rows. These are **record volumes**, not area risk. There are no verified coordinates, road lengths, traffic volumes, or vehicle-kilometres in the file. The hotspot image on the dashboard is a visual from the supplied design reference, not a map of these rows.

The dashboard shows **12.4 per 10,000 vehicles** to match the illustrative design. It is a fixed template example, not calculated from this dataset. Without a validated numerator and a matching vehicle-exposure denominator, it must not be reported as an accident rate.

The synthetic hourly allocation peaks at 18:00 (501 rows). This can demonstrate a peak-period view. It does not establish that 18:00 is Lagos’s highest-risk period: the file has no traffic-volume denominator and no validated times. Similarly, 1,992 rows (41.2%) are assigned “near traffic signal,” but that does not mean 41.2% of signalized sites are faulty or that signals caused those incidents.

## Commercial judgement and business case

The strongest near-term case is for **sequencing investment**:

1. **Validate first.** A short data-quality phase costs less than deploying citywide measures based on a fabricated ranking. It establishes whether the observed burden, severity, and location patterns are decision-grade.
2. **Target only after validation.** If verified records and exposure-adjusted analysis show persistent high-harm clusters, shortlist a small number of sites for a defined treatment such as signal repair, junction redesign, speed management, lighting, or a combined package.
3. **Measure before scaling.** Compare the pilot with its own baseline and, where feasible, a suitable comparison corridor. Track severe outcomes and exposure, intervention fidelity, and cost. Scale only when the evidence supports it.

This creates an investable case without promising an unsupported return. Once finance and programme teams validate local unit costs, the core value measure can be **cost per exposure-adjusted fatal or serious incident avoided**. The calculation must account for changes in traffic volume, reporting completeness, seasonality, and any concurrent interventions. Monetised avoided-harm benefits should use an approved local methodology rather than invented savings.

## Opportunities worth testing with real data

- **High-harm corridor review:** overlay geocoded fatal and serious crashes with road design, speed environment, pedestrian activity, and traffic exposure. This can distinguish high counts from elevated risk.
- **Signal reliability:** join crash records to signal inventory, fault logs, and uptime by intersection. Measure outages and near-miss or crash outcomes against the number of operating signalized sites.
- **Peak-period operations:** verify timestamps and compare crashes per vehicle-kilometre by hour. If a real evening peak persists, test targeted speed management, visibility, or traffic-control changes.
- **Behaviour and infrastructure mix:** validate how cause is assigned and allow multiple factors. Pair enforcement or communications with engineering review rather than presuming a single cause.
- **Weather resilience:** connect crash times and locations to rainfall, drainage, visibility, and road-condition records. Compare risk during wet and dry exposure, not just incident counts.

These are investigation opportunities, not findings from the synthetic demo.

## Assumptions to challenge before action

- **A count is not a risk rate.** More crashes may reflect more traffic, more reporting, or longer roads. Obtain vehicle-kilometres, traffic counts, or another defensible exposure denominator.
- **A row may not be a unique crash.** Agree the unit of record and deduplication rules. Establish whether severity represents a crash, a casualty, or the most severe outcome in a crash.
- **A label is not a cause.** Define who codes cause, when, under what evidence, and whether factors can co-occur. Avoid causal language until the process supports it.
- **A map point is not a hotspot.** Confirm coordinate accuracy, geocoding coverage, road-segment matching, and boundary definitions.
- **A before/after change is not automatically an intervention effect.** Account for traffic exposure, seasonality, reporting changes, enforcement shifts, construction, and regression to the mean.
- **The current top areas are not a priority list.** The seed allocation intentionally generates different counts by area; it has no epidemiological or policy meaning.

## 90-day action plan

| Timing | Owner | Action | Evidence to bring back |
|---|---|---|---|
| Days 0–15 | Executive sponsor | Appoint a cross-agency data steward and decision group; agree scope and decision rights | Named owners, source inventory, agreed unit of record |
| Days 15–45 | Data steward and source agencies | Produce a governed crash extract; document severity, cause, duplicate, date, and location rules; report coverage and missingness | Reconciled counts, data dictionary, coverage and quality scorecard |
| Days 30–60 | Traffic operations and planning | Add traffic exposure, road network, signal inventory and uptime, and relevant weather data | Exposure-ready rates; validated corridor and intersection shortlist |
| Days 60–75 | Road-safety programme lead and finance | Cost two or three feasible interventions and select measurable outcomes | Pilot options, delivery owner, cost assumptions, evaluation design |
| Days 75–90 | Sponsor and delivery partners | Decide whether to launch a bounded pilot, revise the evidence plan, or stop | Explicit go/no-go decision and review date |

## Measures for the next decision

Use a small, auditable scorecard rather than a long list of dashboard tiles:

- Fatal and serious crashes per defined traffic-exposure unit, with numerator and denominator shown.
- Share of records with validated location, severity, and date; duplicate rate and reporting lag.
- Signal uptime across inventoried signalized intersections, with fault duration and location.
- Speed compliance or another intervention-specific leading indicator, measured consistently.
- Pilot cost, delivery fidelity, and exposure-adjusted outcome change against baseline and comparison.

Set targets only after the verified baseline and responsible agency standards are known.

## Stakeholder close

**Approve the evidence phase now; reserve implementation spend for the next decision.** The dashboard shows the questions a road-safety programme should be able to answer, not verified answers about Lagos today. A named owner, a reconciled source dataset, and exposure-adjusted measures turn this demonstration into a credible investment instrument. If the data confirms concentrated severe harm, the programme can move quickly to a focused pilot and scale on measured results.
