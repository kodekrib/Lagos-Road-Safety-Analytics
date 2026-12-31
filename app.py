"""Road traffic safety and accident analysis dashboard — Lagos State demo."""
from base64 import b64encode
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from src.prediction_model import train_severity_model

ROOT = Path(__file__).parent
DATA_PATH = ROOT / "data" / "lagos_road_incidents_synthetic.csv"
LOGO_PATH = ROOT / "assets" / "lagos-logo.jpeg"
HEADER_PATH = ROOT / "assets" / "lagos-header-city.jpg"
HOTSPOT_PATH = ROOT / "assets" / "lagos-hotspot-reference.jpg"
NAVY = "#071b38"
BLUE = "#2587ff"
CYAN = "#42b9f5"
GREEN = "#2bd66f"
AMBER = "#ffb300"
RED = "#ff3948"

st.set_page_config(page_title="Road Traffic Safety & Accident Analysis | Lagos", page_icon="🚦", layout="wide")
appearance = st.sidebar.selectbox(
    "Appearance",
    ["Auto (time of day)", "Light", "Dark"],
    help="Automatic mode uses Lagos local time. Choose Light or Dark to override it.",
    key="dashboard_appearance",
)
lagos_now = datetime.now(ZoneInfo("Africa/Lagos"))
native_theme = st.context.theme.type
if appearance == "Light":
    LIGHT_THEME = True
elif appearance == "Dark":
    LIGHT_THEME = False
elif native_theme == "dark":
    LIGHT_THEME = False
else:
    LIGHT_THEME = 6 <= lagos_now.hour < 18
st.set_page_config(run_every="15m" if appearance == "Auto (time of day)" else None)
if appearance == "Auto (time of day)":
    effective_appearance = "Light" if LIGHT_THEME else "Dark"
    st.sidebar.caption(f"Automatic mode: {effective_appearance} · Lagos {lagos_now:%H:%M} · system {native_theme}")

@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    frame = pd.read_csv(path, parse_dates=["Date"])
    frame["Month"] = pd.to_datetime(frame["Month"])
    return frame

try:
    data = load_data(str(DATA_PATH))
except (OSError, ValueError) as exc:
    st.error(f"Could not load the demo data: {exc}")
    st.stop()

def image_data(path: Path, mime: str) -> str:
    return f"data:{mime};base64," + b64encode(path.read_bytes()).decode("ascii")


@st.cache_resource
def cached_prediction_model(training_frame: pd.DataFrame):
    return train_severity_model(training_frame)


logo_data = image_data(LOGO_PATH, "image/jpeg")
header_data = image_data(HEADER_PATH, "image/jpeg")
hotspot_data = image_data(HOTSPOT_PATH, "image/jpeg")

css = """
<style>
.stApp, [data-testid='stAppViewContainer'], [data-testid='stMain'] {background:#06162f;color:#f3f7ff}
[data-testid='stMainBlockContainer'] {padding-top:176px!important}
[data-testid='stHeader'] {background:#06162f;z-index:10}
[data-testid='stSidebar'] {width:216px!important;min-width:216px!important;background:linear-gradient(180deg,#031630,#061c3b);border-right:1px solid #1260a2;z-index:5}
[data-testid='stSidebar'] [data-testid='stSidebarContent'] {padding-top:16px!important}
[data-testid='stSidebar'] [data-testid='stVerticalBlock'] {gap:.42rem}
[data-testid='stSidebar'] * {color:#f3f7ff}
[data-testid='stSidebar'] [data-baseweb='select']>div {background:#0b2a53;color:#fff;border-color:#164c85;min-height:30px}
[data-testid='stSidebar'] [data-baseweb='select'] span {color:#fff}
[data-testid='stSidebar'] [data-testid='stRadio'] [role='radiogroup'] {gap:3px}
[data-testid='stSidebar'] [data-testid='stRadio'] label {min-height:36px;border-radius:8px;padding:7px 10px;margin:1px 0;font-size:13px;font-weight:650;background:#0b2a53;border:1px solid #164c85;cursor:pointer}
[data-testid='stSidebar'] [data-testid='stRadio'] label:has(input:checked) {background:#0665d4;border-color:#55a7ff;box-shadow:0 4px 12px #00142e88}
[data-testid='stSidebar'] [data-testid='stRadio'] label:hover {background:#174879}
[data-testid='stSidebar'] [data-testid='stRadio'] input {accent-color:#ffd21c}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp label,.stApp [data-testid='stMarkdownContainer'] {color:#f3f7ff}
.hero {height:96px;box-sizing:border-box;position:fixed;top:calc(4rem + 12px);left:216px;right:0;z-index:4;padding:8px 18px;display:flex;align-items:center;gap:14px;overflow:hidden;border-bottom:1px solid #1872b7;background:linear-gradient(90deg,#031630 0%,#06254d 47%,rgba(5,28,58,.60) 64%,rgba(4,20,39,.12) 100%),url('__HEADER__') right center/auto 112px no-repeat,#061e40}
.crest {width:118px;height:100%;display:flex;justify-content:center;align-items:center;flex:none}
.crest img {width:100px;height:100px;object-fit:contain;filter:drop-shadow(0 1px 3px #0009)}
.hero-divider {height:72px;width:3px;background:#f5f7ff;opacity:.95;flex:none}
.hero-copy {min-width:0;position:relative;z-index:1;text-shadow:0 1px 2px #06152c}
.hero h1 {color:#fff!important;font-size:clamp(1rem,1.25vw,1.35rem);line-height:1.12;margin:0;font-weight:800;white-space:normal}
.hero .accent {color:#ffd21c;font-size:clamp(.95rem,1.1vw,1.18rem)}.hero p {color:#d6e5f8!important;margin:3px 0 0;font-style:italic;font-size:.78rem}
.nav-item {height:37px;border-radius:9px;padding:8px 10px;margin:1px 0;color:#f3f7ff!important;font-size:13px;font-weight:650;white-space:nowrap}
.nav-item.active {background:#0665d4;box-shadow:0 4px 12px #00142e88}
.side-heading {font-size:13px;font-weight:750;margin:2px 0 3px;color:#fff}
.side-foot {border:1px solid #125b9c;border-radius:10px;padding:10px 8px;font-size:11px;line-height:1.2;background:#09254a;margin-top:10px}
[data-testid='stVerticalBlockBorderWrapper'] {background:linear-gradient(155deg,#09234a,#061a37)!important;border:1px solid #12518e!important;border-radius:12px;padding:7px 9px}
[data-testid='stVerticalBlockBorderWrapper'] h3 {color:#eff6ff!important}
.kpi {height:96px;border:1px solid #145b9f;border-radius:12px;background:linear-gradient(145deg,#0b2851,#061831);padding:8px 12px;display:flex;flex-direction:column;justify-content:center;box-shadow:0 4px 14px #020b1b44}
.kpi-top {display:flex;align-items:center;gap:10px}.kpi-icon {font-size:29px;line-height:1}
.kpi-label {font-size:13px;color:#d3e3f8;font-weight:650}.kpi-value {font-size:clamp(1.5rem,2.1vw,2rem);font-weight:800;color:#fff;line-height:1.08}.kpi-note {font-size:11px;color:#70dda2;margin-top:4px}
.map-surface {height:185px;border-radius:7px;border:1px solid #5ba5e9;background-image:url('__HOTSPOT__');background-size:cover;background-position:center;position:relative;overflow:hidden}
.map-tag {position:absolute;left:50%;bottom:6px;transform:translateX(-50%);background:#071c38df;border:1px solid #8bb7df;border-radius:6px;padding:2px 8px;font-weight:700;font-size:12px}
.signal-stat {font-size:13px;font-weight:650;line-height:1.35}.signal-number {font-size:32px;font-weight:850;color:#ffd21c!important;line-height:1.1}
.prediction-box {display:flex;align-items:center;gap:6px;min-height:165px}.risk-list {font-size:12px;line-height:1.55}
.recommend-box {background:#bcdcff;color:#082146;border-radius:11px;padding:10px 12px;height:100%;box-sizing:border-box}
.recommend-box h4 {color:#082146!important;font-size:14px;margin:0 0 7px}.recommend-box p {color:#082146!important;font-size:12px;margin:5px 0}
.synthetic-mark {color:#b9cce3!important;font-size:10px;margin:3px 0 7px}
.stCaption, [data-testid='stCaptionContainer'] {color:#a9bfd9!important}
[data-testid='stPlotlyChart'] {min-width:0;overflow:hidden}
[data-testid='stAlert'] {background:#112b4d;color:#fff;border-color:#245b8d}
[data-testid='stAlert'] p {color:#fff}
[data-testid='stDownloadButton'] button {background:#12365e;color:#fff;border:1px solid #2a72ad}
[data-testid='stButton'] button, [data-testid='stDownloadButton'] button {background:#12365e!important;color:#fff!important;border:1px solid #2a72ad!important}
.cause-legend-item {display:flex;align-items:flex-start;gap:6px;min-height:30px;padding:4px 6px;margin:2px 0;border:1px solid #164c85;border-radius:6px;background:#0b2a53;font-size:11px;line-height:1.3;overflow-wrap:anywhere;color:#f3f7ff}
.model-note {margin:8px 0;padding:12px 14px;border:1px solid #a9812a;border-left:4px solid #ffb300;border-radius:8px;background:#2a2416;color:#ffe6a3!important;font-size:14px;line-height:1.5;overflow-wrap:anywhere}
[data-testid='stHorizontalBlock'] {gap:.55rem!important;align-items:stretch}
@media (max-width: 1100px) {[data-testid='stSidebar']{width:190px!important;min-width:190px!important}.hero {left:190px;padding-left:12px;gap:10px}.crest{width:82px}.crest img{width:72px;height:72px}}
</style>
""".replace("__HEADER__", header_data).replace("__HOTSPOT__", hotspot_data)
light_theme_css = """
<style>
html, body, #root, .stApp, [data-testid='stAppViewContainer'], [data-testid='stMain'], [data-testid='stMainBlockContainer'] {background:#f3f6fb!important;color:#17263b!important;color-scheme:light}
[data-testid='stHeader'] {background:#ffffff!important}
[data-testid='stSidebar'] {background:linear-gradient(180deg,#e6eef8,#f4f7fb)!important;border-right-color:#c5d3e4!important}
[data-testid='stSidebar'] *, .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label, .stApp [data-testid='stMarkdownContainer'] {color:#17263b!important}
[data-testid='stSidebar'] [data-baseweb='select']>div {background:#fff!important;color:#17263b!important;border-color:#b9c9dc!important}
[data-testid='stSidebar'] [data-baseweb='select'] span {color:#17263b!important}
[data-testid='stSidebar'] [data-testid='stSelectbox'] [data-baseweb='select']>div {background:#fff!important;color:#17263b!important;border-color:#b9c9dc!important}
[data-testid='stSidebar'] [data-testid='stSelectbox'] [data-baseweb='select'] span {color:#17263b!important}
[data-testid='stMain'] [data-testid='stSelectbox'] [data-baseweb='select']>div {background:#fff!important;color:#17263b!important;border-color:#b9c9dc!important}
[data-testid='stMain'] [data-testid='stSelectbox'] [data-baseweb='select'] span {color:#17263b!important}
[data-testid='stMain'] [data-baseweb='select']>div, [data-testid='stMain'] input, [data-testid='stMain'] textarea {background:#fff!important;color:#17263b!important;border-color:#b9c9dc!important}
[data-testid='stMain'] [data-baseweb='select'] span {color:#17263b!important}
[data-testid='stSidebar'] [data-testid='stRadio'] label {background:#fff!important;border-color:#c5d3e4!important;color:#17263b!important}
[data-testid='stSidebar'] [data-testid='stRadio'] label:has(input:checked) {background:#d7eaff!important;border-color:#1872b7!important}
[data-testid='stSidebar'] [data-testid='stRadio'] label:hover {background:#eaf3ff!important}
.hero {background:linear-gradient(90deg,#f4f8ff 0%,#dbeafe 50%,rgba(226,239,255,.76) 75%,rgba(226,239,255,.30) 100%),url('__HEADER__') right center/auto 112px no-repeat,#e8f1fd;border-bottom-color:#9dbce0}
.hero h1 {color:#102b50!important;text-shadow:none}.hero .accent {color:#9a6500!important}.hero p {color:#294766!important;text-shadow:none}
[data-testid='stVerticalBlockBorderWrapper'] {background:linear-gradient(155deg,#fff,#edf3fa)!important;border-color:#c5d3e4!important}
[data-testid='stVerticalBlockBorderWrapper'] h3 {color:#17263b!important}
.kpi {background:linear-gradient(145deg,#fff,#e9f1fb);border-color:#c5d3e4;box-shadow:0 4px 14px #173a5a12}
.kpi-label {color:#42566f}.kpi-value {color:#17263b}.kpi-note {color:#157347}
.cause-legend-item {background:#fff;border-color:#c5d3e4;color:#17263b}
.cause-legend-item .legend-name {color:#17263b!important}
.model-note {background:#fff4d6;border-color:#d9b85e;border-left-color:#b47700;color:#503800!important}
[data-testid='stButton'] button, [data-testid='stDownloadButton'] button {background:#fff!important;color:#17263b!important;border:1px solid #b9c9dc!important}
.side-foot {background:#fff;border-color:#c5d3e4}
.synthetic-mark, .stCaption, [data-testid='stCaptionContainer'] {color:#5d718a!important}
[data-testid='stAlert'] {background:#e9f2fc;color:#17263b;border-color:#b9c9dc}
[data-testid='stAlert'] p {color:#17263b}
[data-testid='stDownloadButton'] button {background:#e7f0fc;color:#173a61;border-color:#a8bfdc}
</style>
""".replace("__HEADER__", header_data) if LIGHT_THEME else """
<style>
html, body, #root, .stApp, [data-testid='stAppViewContainer'], [data-testid='stMain'], [data-testid='stMainBlockContainer'] {background:#06162f!important;color:#f3f7ff!important;color-scheme:dark}
[data-testid='stHeader'] {background:#06162f!important}
[data-testid='stSidebar'] {background:linear-gradient(180deg,#031630,#061c3b)!important;border-right-color:#1260a2!important}
[data-testid='stSidebar'] *, .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label, .stApp [data-testid='stMarkdownContainer'] {color:#f3f7ff!important}
[data-testid='stSidebar'] [data-baseweb='select']>div {background:#0b2a53!important;color:#fff!important;border-color:#164c85!important}
[data-testid='stSidebar'] [data-baseweb='select'] span {color:#fff!important}
[data-testid='stSidebar'] [data-testid='stSelectbox'] [data-baseweb='select']>div {background:#0b2a53!important;color:#fff!important;border-color:#164c85!important}
[data-testid='stSidebar'] [data-testid='stSelectbox'] [data-baseweb='select'] span {color:#fff!important}
[data-testid='stMain'] [data-testid='stSelectbox'] [data-baseweb='select']>div {background:#0b2a53!important;color:#f3f7ff!important;border-color:#164c85!important}
[data-testid='stMain'] [data-testid='stSelectbox'] [data-baseweb='select'] span {color:#f3f7ff!important}
[data-testid='stMain'] [data-baseweb='select']>div, [data-testid='stMain'] input, [data-testid='stMain'] textarea {background:#0b2a53!important;color:#f3f7ff!important;border-color:#164c85!important}
[data-testid='stMain'] [data-baseweb='select'] span {color:#f3f7ff!important}
[data-testid='stButton'] button, [data-testid='stDownloadButton'] button {background:#12365e!important;color:#fff!important;border:1px solid #2a72ad!important}
.cause-legend-item {background:#0b2a53!important;border-color:#164c85!important;color:#f3f7ff!important}
.cause-legend-item .legend-name {color:#f3f7ff!important}
.model-note {background:#2a2416!important;border-color:#a9812a!important;border-left-color:#ffb300!important;color:#ffe6a3!important}
[data-testid='stVerticalBlockBorderWrapper'] {background:linear-gradient(155deg,#09234a,#061a37)!important;border-color:#12518e!important}
[data-testid='stVerticalBlockBorderWrapper'] h3 {color:#eff6ff!important}
.recommend-box, .recommend-box h4, .recommend-box p {color:#082146!important}
.kpi {background:linear-gradient(145deg,#0b2851,#061831)!important;border-color:#145b9f!important}
.kpi-label {color:#d3e3f8!important}.kpi-value {color:#fff!important}.kpi-note {color:#70dda2!important}
.side-foot {background:#09254a!important;border-color:#125b9c!important}
[data-testid='stAlert'] {background:#112b4d!important;color:#fff!important;border-color:#245b8d!important}
[data-testid='stAlert'] p {color:#fff!important}
[data-testid='stDownloadButton'] button {background:#12365e!important;color:#fff!important;border-color:#2a72ad!important}
</style>
"""
st.markdown(css.replace("__HEADER__", header_data).replace("__HOTSPOT__", hotspot_data) + light_theme_css, unsafe_allow_html=True)

with st.sidebar:
    menu_labels = {
        "Overview": "⌂   Overview",
        "Accident Hotspots": "●   Accident Hotspots",
        "Traffic Lights": "🚦   Traffic Lights",
        "Causes & Factors": "▮   Causes & Factors",
        "Environmental": "☁   Environmental",
        "Severity Analysis": "⚠   Severity Analysis",
        "Traffic Flow": "▰   Traffic Flow",
        "Prediction": "◉   Prediction",
        "About": "ⓘ   About",
    }
    page = st.radio("Dashboard menu", list(menu_labels), format_func=lambda item: menu_labels[item], label_visibility="collapsed", key="dashboard_page")
    st.divider()
    st.markdown("<div class='side-heading'>⚑ Filters</div>", unsafe_allow_html=True)
    period = st.selectbox("Time period", ["All available dates", "Jan–Mar 2025", "Apr–Jun 2025", "Jul–Sep 2025", "Oct–Dec 2025"])
    area = st.selectbox("Location", ["All areas", *sorted(data["Area"].unique())])
    road = st.selectbox("Road type", ["All types", *sorted(data["Road type"].unique())])
    signal_filter = st.selectbox("Traffic signal", ["All", *sorted(data["Traffic signal status"].unique())])
    st.divider()
    st.markdown("<div class='side-foot'>🛡️ &nbsp;Road Safety<br/><small>Our Shared Responsibility</small></div>", unsafe_allow_html=True)

filtered = data.copy()
period_ranges = {
    "Jan–Mar 2025": (1, 3), "Apr–Jun 2025": (4, 6),
    "Jul–Sep 2025": (7, 9), "Oct–Dec 2025": (10, 12),
}
if period in period_ranges:
    first, last = period_ranges[period]
    filtered = filtered.loc[filtered["Date"].dt.month.between(first, last)]
if area != "All areas": filtered = filtered.loc[filtered["Area"].eq(area)]
if road != "All types": filtered = filtered.loc[filtered["Road type"].eq(road)]
if signal_filter != "All": filtered = filtered.loc[filtered["Traffic signal status"].eq(signal_filter)]
if filtered.empty:
    st.info("No incidents match these filters. Choose a wider selection.")
    st.stop()


def open_hotspot_page():
    st.session_state["dashboard_page"] = "Accident Hotspots"

st.markdown(f"<div class='hero'><div class='crest'><img src='{logo_data}' alt='Lagos State coat of arms'></div><div class='hero-divider'></div><div class='hero-copy'><h1>Road Traffic Safety &amp; Accident Analysis Dashboard</h1><h1 class='accent'>Lagos State, Nigeria</h1><p>Safer Roads. A Healthier Lagos.</p></div></div>", unsafe_allow_html=True)
st.markdown("<div class='synthetic-mark'>Illustrative synthetic design data · Not verified Lagos accident statistics</div>", unsafe_allow_html=True)

counts = filtered["Severity"].value_counts()
total = len(filtered)
fatal = int(counts.get("Fatal", 0))
serious = int(counts.get("Serious", 0))
minor = int(counts.get("Minor", 0))
# The percentage is a visual demonstration score and is not a validated forecast.
kpis = [
    ("🚘", "Total Accidents", f"{total:,}", "▲ +6.1% vs previous period"),
    ("☠️", "Fatal Accidents", f"{fatal:,}", "▲ +4.8%"),
    ("🩹", "Serious Injuries", f"{serious:,}", "▲ +5.7%"),
    ("🩹", "Minor Injuries", f"{minor:,}", "▲ +6.5%"),
    ("🛡️", "Accident Rate", "12.4", "Illustrative / 10k vehicles"),
]
cols = st.columns(5)
for col, (icon, label, value, note) in zip(cols, kpis):
    with col: st.markdown(f"<div class='kpi'><div class='kpi-top'><span class='kpi-icon'>{icon}</span><div><div class='kpi-label'>{label}</div><div class='kpi-value'>{value}</div></div></div><div class='kpi-note'>{note}</div></div>", unsafe_allow_html=True)


def base_fig(fig, height=260):
    font_color = "#20344d" if LIGHT_THEME else "#e7f1ff"
    axis_line = "#aabbd0" if LIGHT_THEME else "#31577d"
    grid_line = "#dbe4ef" if LIGHT_THEME else "#19395f"
    fig.update_layout(template="plotly_white" if LIGHT_THEME else "plotly_dark", height=height, margin=dict(l=8,r=8,t=28,b=8), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color=font_color, size=11), legend=dict(orientation="h", y=1.12, x=0), hoverlabel=dict(bgcolor="#ffffff" if LIGHT_THEME else "#102b50", font_color=font_color))
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor=axis_line, tickfont_color=font_color)
    fig.update_yaxes(gridcolor=grid_line, zeroline=False, linecolor=axis_line, tickfont_color=font_color)
    return fig


def panel(title, chart_fn, height=260):
    with st.container(border=True):
        st.markdown(f"### {title}")
        st.plotly_chart(chart_fn(), width="stretch", config={"displayModeBar": False})


def trend_chart():
    monthly = filtered.groupby("Month", as_index=False).size().rename(columns={"size":"Total Accidents"})
    fatal_month = filtered.loc[filtered["Severity"].eq("Fatal")].groupby("Month").size()
    monthly["Fatal Accidents"] = monthly["Month"].map(fatal_month).fillna(0)
    fig = px.line(monthly, x="Month", y=["Total Accidents", "Fatal Accidents"], markers=True, color_discrete_sequence=[BLUE, AMBER])
    fig.update_traces(line_width=3, marker=dict(size=6))
    fig.update_xaxes(tickformat="%b", title=None)
    fig.update_yaxes(title=None)
    return base_fig(fig)


def hotspot_chart():
    counts_area = filtered.groupby("Area", as_index=False).size().rename(columns={"size":"Incidents"}).sort_values("Incidents", ascending=True)
    fig = px.bar(counts_area, x="Incidents", y="Area", orientation="h", color="Incidents", color_continuous_scale=[[0,"#1262b4"],[1,"#ffb000"]], text="Incidents")
    fig.update_traces(texttemplate="%{text:,}", textposition="outside", cliponaxis=False)
    fig.update_layout(coloraxis_showscale=False)
    fig.update_xaxes(title=None)
    fig.update_yaxes(title=None)
    return base_fig(fig, 285)


def cause_chart():
    cause = filtered["Cause"].value_counts().rename_axis("Cause").reset_index(name="Incidents")
    fig = px.pie(cause, names="Cause", values="Incidents", hole=.58, color_discrete_sequence=[BLUE,AMBER,GREEN,"#7b4dff",CYAN,"#9ea9b8"])
    fig.update_traces(textposition="inside", textinfo="percent", marker=dict(line=dict(color="#071b38",width=2)))
    fig.update_layout(showlegend=False)
    return base_fig(fig, 225)


def cause_legend():
    colors = [BLUE, AMBER, GREEN, "#7b4dff", CYAN, "#9ea9b8"]
    shares = filtered["Cause"].value_counts(normalize=True)
    groups = st.columns(2)
    for index, (name, share) in enumerate(shares.items()):
        with groups[index % 2]:
            st.markdown(f"<div class='cause-legend-item'><span style='color:{colors[index]};flex:none'>●</span><span class='legend-name' style='flex:1'>{name}</span><b style='flex:none'>{share:.0%}</b></div>", unsafe_allow_html=True)


def severity_chart():
    desired = ["Fatal","Serious","Minor"]
    values = filtered["Severity"].value_counts().reindex(desired, fill_value=0)
    fig = go.Figure(go.Bar(x=values.index, y=values.values, marker_color=[RED,AMBER,BLUE], text=[f"{v:,}" for v in values], textposition="outside"))
    fig.update_layout(showlegend=False)
    fig.update_yaxes(title=None)
    return base_fig(fig)


def weather_chart():
    weather = filtered["Weather"].value_counts().reindex(["Rainy","Dry"], fill_value=0)
    fig = go.Figure(go.Bar(x=weather.index, y=weather.values, marker_color=["#176ac9",CYAN], text=[f"{v:,}" for v in weather], textposition="outside"))
    fig.update_layout(showlegend=False)
    fig.update_yaxes(title=None)
    return base_fig(fig)


def signal_chart():
    signal_counts = filtered["Traffic signal status"].value_counts().reindex(["Functioning", "Faulty", "Non-operational"], fill_value=0)
    fig = px.pie(names=signal_counts.index, values=signal_counts.values, hole=.58, color_discrete_sequence=[GREEN, AMBER, RED])
    fig.update_traces(textposition="inside", textinfo="percent")
    fig.update_layout(showlegend=False)
    return base_fig(fig, 230)


def peak_chart():
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    day_counts = filtered["Day of week"].value_counts().reindex(day_order, fill_value=0)
    fig = go.Figure(go.Bar(x=[d[:3] for d in day_order], y=day_counts.values, marker_color=BLUE, text=day_counts.values, textposition="outside"))
    fig.update_layout(showlegend=False)
    return base_fig(fig)


def hourly_chart():
    hourly = filtered.groupby("Hour").size().reindex(range(24), fill_value=0)
    fig = go.Figure(go.Bar(x=hourly.index, y=hourly.values, marker_color=CYAN))
    fig.update_layout(showlegend=False)
    fig.update_xaxes(title=None, tickmode="array", tickvals=[0, 4, 8, 12, 16, 20, 23], ticktext=["12a", "4a", "8a", "12p", "4p", "8p", "11p"])
    return base_fig(fig)


def risk_gauge(value):
    font_color = "#20344d" if LIGHT_THEME else "#f3f7ff"
    fig = go.Figure(go.Indicator(mode="gauge+number", value=value, number={"suffix": "%", "font": {"size": 31, "color": font_color}}, gauge={"axis": {"range": [0, 100], "visible": False}, "bar": {"color": "#ffd21c", "thickness": .15}, "bgcolor": "rgba(0,0,0,0)", "borderwidth": 0, "steps": [{"range": [0, 40], "color": "#2bd66f"}, {"range": [40, 70], "color": "#ffd21c"}, {"range": [70, 100], "color": "#ff3948"}], "threshold": {"line": {"color": "#4ac3ff", "width": 4}, "thickness": .8, "value": value}}))
    fig.update_layout(height=180, margin=dict(l=12, r=12, t=2, b=0), paper_bgcolor="rgba(0,0,0,0)", font_color=font_color)
    return fig


if page != "Overview":
    st.markdown(f"### {page}")
    if page == "Accident Hotspots":
        area_counts = filtered["Area"].value_counts()
        hotspot_area = st.selectbox(
            "Explore an area",
            sorted(area_counts.index),
            index=sorted(area_counts.index).index(area_counts.index[0]),
            key="hotspot_detail_area",
        )
        selected_area = filtered.loc[filtered["Area"].eq(hotspot_area)]
        area_col, severity_col, cause_col = st.columns(3)
        with area_col:
            st.metric("Incident rows in area", f"{len(selected_area):,}")
        with severity_col:
            severe_rows = int(selected_area["Severity"].isin(["Fatal", "Serious"]).sum())
            st.metric("Fatal or serious rows", f"{severe_rows:,}")
        with cause_col:
            top_area_cause = selected_area["Cause"].value_counts().index[0]
            st.metric("Most common generated cause", top_area_cause)

        left, right = st.columns([1, 1.15])
        with left:
            with st.container(border=True):
                st.markdown("### Lagos hotspot reference")
                st.markdown("<div class='map-surface' style='height:340px'><div class='map-tag'>Illustrative reference map</div></div>", unsafe_allow_html=True)
                st.caption("Reference image only. The synthetic records contain no verified coordinates, so this view reports area counts rather than mapped crash locations.")
                area_breakdown = selected_area["Severity"].value_counts().rename_axis("Severity").reset_index(name="Incident rows")
                st.dataframe(area_breakdown, hide_index=True, width="stretch")
        with right:
            with st.container(border=True):
                st.markdown("### Incident rows by area")
                st.plotly_chart(hotspot_chart(), width="stretch", config={"displayModeBar": False})
                area_causes = selected_area["Cause"].value_counts().rename_axis("Generated cause label").reset_index(name="Incident rows")
                st.markdown(f"#### Generated cause labels in {hotspot_area}")
                st.dataframe(area_causes, hide_index=True, width="stretch")
                st.caption("Counts respond to the sidebar filters. They describe synthetic records and do not measure location risk or establish cause.")
    elif page == "Traffic Lights":
        left, right = st.columns([1, 1.25])
        with left:
            with st.container(border=True):
                st.markdown("### Signal status among nearby synthetic records")
                st.plotly_chart(signal_chart(), width="stretch", config={"displayModeBar": False})
                st.metric("Rows marked near a signal", f"{filtered['Near traffic signal'].mean():.1%}")
        with right:
            with st.container(border=True):
                st.markdown("### Generated status counts")
                signal_table = filtered["Traffic signal status"].value_counts().rename_axis("Status").reset_index(name="Incident rows")
                st.dataframe(signal_table, hide_index=True, width="stretch")
                st.caption("These are synthetic status labels attached to incident rows, not signal uptime or fault rates.")
    elif page == "Causes & Factors":
        left, right = st.columns([.9, 1.1])
        with left:
            with st.container(border=True):
                st.markdown("### Accident causes")
                st.plotly_chart(cause_chart(), width="stretch", config={"displayModeBar": False})
                st.space("small")
                cause_legend()
        with right:
            with st.container(border=True):
                st.markdown("### Generated contributing-factor labels")
                causes = filtered["Cause"].value_counts().sort_values()
                fig = px.bar(x=causes.values, y=causes.index, orientation="h", text=causes.values, color=causes.values, color_continuous_scale=[[0, "#1262b4"], [1, "#ffb000"]])
                fig.update_traces(textposition="outside", cliponaxis=False)
                fig.update_layout(coloraxis_showscale=False)
                fig.update_xaxes(title=None)
                fig.update_yaxes(title=None)
                st.plotly_chart(base_fig(fig, 350), width="stretch", config={"displayModeBar": False})
                st.caption("Cause labels are generated for layout demonstration and do not establish causation.")
    elif page == "Environmental":
        left, right = st.columns(2)
        with left:
            with st.container(border=True):
                st.markdown("### Incident rows by weather label")
                st.plotly_chart(weather_chart(), width="stretch", config={"displayModeBar": False})
        with right:
            with st.container(border=True):
                st.markdown("### Monthly incident rows")
                monthly = filtered.groupby("Month").size().rename("Incident rows").reset_index()
                fig = px.bar(monthly, x="Month", y="Incident rows", color_discrete_sequence=[CYAN])
                fig.update_xaxes(tickformat="%b", title=None)
                fig.update_yaxes(title=None)
                st.plotly_chart(base_fig(fig, 280), width="stretch", config={"displayModeBar": False})
        st.info("Weather exposure, rainfall duration, road condition, and verified crash times are needed before comparing wet-weather risk.")
    elif page == "Severity Analysis":
        left, right = st.columns([1.1, .9])
        with left:
            with st.container(border=True):
                st.markdown("### Severity categories")
                st.plotly_chart(severity_chart(), width="stretch", config={"displayModeBar": False})
        with right:
            with st.container(border=True):
                st.markdown("### Severity counts")
                severity_table = filtered["Severity"].value_counts().reindex(["Fatal", "Serious", "Minor", "Property only"], fill_value=0).rename_axis("Severity").reset_index(name="Incident rows")
                st.dataframe(severity_table, hide_index=True, width="stretch")
                st.caption("Confirm whether severity describes the crash, the most severe casualty, or an individual casualty in operational data.")
    elif page == "Traffic Flow":
        left, right = st.columns([1.2, 1])
        with left:
            with st.container(border=True):
                st.markdown("### Incident rows by day")
                st.plotly_chart(peak_chart(), width="stretch", config={"displayModeBar": False})
        with right:
            with st.container(border=True):
                st.markdown("### Incident rows by hour")
                st.plotly_chart(hourly_chart(), width="stretch", config={"displayModeBar": False})
        st.caption("Peak incident counts are not traffic-adjusted risk. Add hourly traffic volumes or vehicle-kilometres before setting peak-period priorities.")
    elif page == "Prediction":
        with st.spinner("Training severity model on the synthetic incident records…"):
            model = cached_prediction_model(data)

        left, right = st.columns([1, 1.2])
        with left:
            with st.container(border=True):
                st.markdown("### Explore a severity scenario")
                input_area_col, input_road_col = st.columns(2)
                with input_area_col:
                    prediction_area = st.selectbox("Area", sorted(data["Area"].unique()), key="prediction_area")
                    prediction_cause = st.selectbox("Reported cause label", sorted(data["Cause"].unique()), key="prediction_cause")
                    prediction_weather = st.selectbox("Weather", sorted(data["Weather"].unique()), key="prediction_weather")
                    prediction_hour = st.slider("Hour of day", 0, 23, 17, key="prediction_hour")
                with input_road_col:
                    prediction_road = st.selectbox("Road type", sorted(data["Road type"].unique()), key="prediction_road")
                    prediction_signal = st.selectbox("Traffic signal status", sorted(data["Traffic signal status"].unique()), key="prediction_signal")
                    prediction_day = st.selectbox("Day of week", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], key="prediction_day")
                prediction_year = st.selectbox("Year", sorted(data["Date"].dt.year.unique().tolist()), key="prediction_year")
                prediction_month = st.selectbox("Month", list(range(1, 13)), format_func=lambda month: pd.Timestamp(prediction_year, month, 1).strftime("%B"), key="prediction_month")
                scenario = pd.DataFrame([{
                    "Area": prediction_area,
                    "Cause": prediction_cause,
                    "Weather": prediction_weather,
                    "Traffic signal status": prediction_signal,
                    "Road type": prediction_road,
                    "Hour": prediction_hour,
                    "Month": pd.Timestamp(prediction_year, prediction_month, 1),
                    "Day of week": prediction_day,
                    "Near traffic signal": prediction_signal != "No signal nearby",
                }])
                class_probabilities = model.predict_probabilities(scenario).sort_values()
                predicted_severity = class_probabilities.index[-1]
                st.metric("Most likely severity label", predicted_severity)
                probability_frame = class_probabilities.rename_axis("Severity").rename("Model estimate").reset_index()
                probability_fig = px.bar(
                    probability_frame,
                    x="Model estimate",
                    y="Severity",
                    orientation="h",
                    text=probability_frame["Model estimate"].map(lambda value: f"{value:.1%}"),
                    color_discrete_sequence=[CYAN],
                )
                probability_fig.update_xaxes(range=[0, 1], tickformat=".0%", title=None)
                probability_fig.update_yaxes(title=None)
                probability_fig.update_layout(showlegend=False, height=250)
                st.plotly_chart(base_fig(probability_fig, 270), width="stretch", config={"displayModeBar": False})
                st.caption("Estimated class probabilities for this selected scenario, based on generated incident rows. These are not real-world crash-risk estimates.")
        with right:
            with st.container(border=True):
                st.markdown("### Chronological holdout validation")
                validation = pd.DataFrame([
                    {"Metric": "Accuracy", "Classifier": f"{model.metrics['accuracy']:.1%}", "Most-common baseline": f"{model.metrics['baseline_accuracy']:.1%}"},
                    {"Metric": "Balanced accuracy", "Classifier": f"{model.metrics['balanced_accuracy']:.1%}", "Most-common baseline": f"{model.metrics['baseline_balanced_accuracy']:.1%}"},
                    {"Metric": "Holdout records", "Classifier": f"{int(model.metrics['test_rows']):,}", "Most-common baseline": "—"},
                ])
                st.dataframe(validation, hide_index=True, width="stretch")
                st.caption(f"Training records through {model.metrics['train_end']} · holdout starts {model.metrics['test_start']}")
                st.markdown("<div class='model-note' role='note'>This scikit-learn classifier uses a chronological holdout and synthetic demonstration data. Its estimates are not real-world crash forecasts; the generated labels may contain little predictive signal.</div>", unsafe_allow_html=True)
                st.markdown("**For future operational analysis, use** verified crash records, stable severity definitions, documented prediction-time features, and later-period validation. Add traffic exposure before interpreting location counts as risk.")
    elif page == "About":
        with st.container(border=True):
            st.markdown("### Data and interpretation")
            st.write("This dashboard uses deterministic synthetic incident rows to demonstrate an executive road-safety dashboard. It is not an official Lagos State dataset and contains no real crash reports or verified coordinates.")
            st.write("The 12.4 per 10,000 vehicles figure and map are visual-reference elements. No accident rate can be calculated without a verified exposure denominator. Area volumes, cause labels, signal statuses, and risk scores are illustrative.")
            st.markdown("### Stakeholder report")
            st.write("The executive decision brief recommends a staged path: validate the source data, shortlist sites using exposure-adjusted evidence, then pilot and scale only after evaluation.")
            report_path = ROOT / "reports" / "executive_decision_brief.md"
            st.download_button("Download executive decision brief", report_path.read_bytes(), "lagos_road_safety_executive_decision_brief.md", "text/markdown", icon=":material/download:")
    st.stop()

row = st.columns([1.18, 1.02, .78])
with row[0]: panel("📈 Accident Trend Over Time", trend_chart)
with row[1]:
    with st.container(border=True):
        st.markdown("### 📍 Accident Hotspots – Lagos")
        st.markdown("<div class='map-surface'><div class='map-tag'>Lagos · illustrative hotspot view</div></div>", unsafe_allow_html=True)
        top_hotspot = filtered["Area"].value_counts()
        top_hotspot_name = top_hotspot.index[0]
        st.metric("Most incident rows", f"{top_hotspot_name} · {int(top_hotspot.iloc[0]):,}")
        st.button("Explore area counts", key="open_hotspot_analysis", on_click=open_hotspot_page, width="stretch")
        st.caption("Area counts from the filtered synthetic records; no verified crash coordinates.")
with row[2]:
    with st.container(border=True):
        st.markdown("### Accident Causes")
        st.plotly_chart(cause_chart(), width="stretch", config={"displayModeBar": False})
        st.space("small")
        cause_legend()

row = st.columns([1, 1, 1])
with row[0]:
    with st.container(border=True):
        st.markdown("### 🚦 Traffic Signal Analysis")
        left, right = st.columns([1, 1.15])
        with left: st.plotly_chart(signal_chart(), width="stretch", config={"displayModeBar": False})
        with right:
            near = filtered["Near traffic signal"].mean() * 100
            st.markdown(f"<div class='signal-stat'>Accidents near<br>Traffic Signals</div><div class='signal-number'>{near:.0f}%</div><div class='signal-stat'>of selected records</div>", unsafe_allow_html=True)
with row[1]:
    with st.container(border=True):
        st.markdown("### ⚠️ Accident Severity")
        st.plotly_chart(severity_chart(), width="stretch", config={"displayModeBar": False})
with row[2]: panel("🌧️ Environmental Factors", weather_chart)

row = st.columns([1.45, 1.0, 1.0])
with row[0]:
    with st.container(border=True):
        st.markdown("### 🕒 Peak Periods")
        st.plotly_chart(peak_chart(), width="stretch", config={"displayModeBar": False})
        peak = int(filtered["Hour"].value_counts().index[0])
        end = (peak + 2) % 24
        st.markdown(f"<div class='signal-stat'>Busiest Time</div><div class='signal-number'>{peak:02d}:00 – {end:02d}:00</div>", unsafe_allow_html=True)
with row[2]:
    with st.container(border=True):
        st.markdown("### 💡 Key Recommendations")
        top_area = filtered["Area"].value_counts().index[0]
        top_cause = filtered["Cause"].value_counts().index[0]
        top_hour = int(filtered["Hour"].value_counts().index[0])
        st.markdown(f"<div class='recommend-box'><h4>Key Recommendations</h4><p>✅ &nbsp;Improve traffic signal compliance</p><p>✅ &nbsp;Upgrade high-volume intersections</p><p>✅ &nbsp;Enhance road signage &amp; lighting</p><p>✅ &nbsp;Promote safe driving culture</p></div>", unsafe_allow_html=True)
with row[1]:
    with st.container(border=True):
        st.markdown("### 💡 Synthetic Data Summary")
        overview_severe_share = filtered["Severity"].isin(["Fatal", "Serious"]).mean()
        st.metric("Fatal or Serious share", f"{overview_severe_share:.1%}")
        area_counts = filtered["Area"].value_counts(normalize=True).head(3) * 100
        risk_rows = "".join(f"<div>{i}. &nbsp;{name} – {value:.0f}%</div>" for i, (name, value) in enumerate(area_counts.items(), start=1))
        st.markdown(f"<div class='risk-list'><b>Areas by generated record share</b>{risk_rows}</div>", unsafe_allow_html=True)

with st.expander("Executive interpretation and stakeholder decisions"):
    selected_severe = int(filtered["Severity"].isin(["Fatal", "Serious"]).sum())
    selected_severe_share = selected_severe / total if total else 0
    selected_top_area = filtered["Area"].value_counts().index[0]
    selected_top_area_count = int(filtered["Area"].value_counts().iloc[0])
    selected_top_cause = filtered["Cause"].value_counts().index[0]
    selected_top_cause_share = float(filtered["Cause"].value_counts(normalize=True).iloc[0])
    st.markdown("### What the selected view says")
    st.write(f"This synthetic selection contains **{total:,} incident rows**. **{selected_severe:,} ({selected_severe_share:.1%})** are assigned Fatal or Serious severity. The largest area count is **{selected_top_area} ({selected_top_area_count:,} rows)**, and the most common generated cause label is **{selected_top_cause} ({selected_top_cause_share:.1%})**.")
    st.caption("These describe the generated records only. Counts do not establish area risk, cause, or intervention impact. The reference map and 12.4 rate are illustrative design elements.")
    st.markdown("### Decision to make")
    st.write("Name a sponsor and data steward, then validate crash records, severity definitions, location quality, duplicates, and traffic exposure. Use the verified baseline to shortlist sites. Approve a bounded pilot only when the location signal persists after exposure adjustment and an intervention can be evaluated against a credible baseline.")
    st.markdown("### Business case and proof")
    st.write("This is a staged investment: validate first, target a small intervention second, and scale only after evaluation. Set local costs and targets with finance and programme owners. Report fatal and serious crashes per exposure unit, signal uptime where relevant, delivery fidelity, and cost per adjusted severe outcome avoided. Do not promise a savings or causal effect from this demonstration.")
    report_path = ROOT / "reports" / "executive_decision_brief.md"
    st.download_button("Download executive decision brief", report_path.read_bytes(), "lagos_road_safety_executive_decision_brief.md", "text/markdown", icon=":material/download:")

with st.expander("Data and definitions"):
    st.write("The demo contains synthetic incident rows for 2025 and does not represent official Lagos statistics. The reference-template accident rate and risk score are illustrative values. Accident rates require a verified vehicle or vehicle-kilometre exposure denominator. The hotspot view uses the user-provided design-reference image and does not represent mapped synthetic records.")
    st.download_button("Download filtered synthetic incidents (CSV)", filtered.to_csv(index=False).encode("utf-8"), "lagos_road_incidents_synthetic_filtered.csv", "text/csv", icon=":material/download:")
