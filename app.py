import json
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.path import Path as MatplotlibPath
from matplotlib.patches import PathPatch
import streamlit as st
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score


st.set_page_config(page_title="AgriAlert | Rwanda maize early warning", page_icon="🌱", layout="wide")

st.markdown("""
<style>
    .stApp { background: #f4f7f4; }
    [data-testid="stHeader"] { background: rgba(244,247,244,.92); }
    .block-container { max-width: 1320px; padding: 1.5rem 2rem 3rem; }
    h1, h2, h3 { color: #18372b; letter-spacing: -.025em; }
    h2 { margin-top: 1.35rem; }
    [data-testid="stMetric"] { background: #fff; border: 1px solid #dce6df; padding: 1.1rem 1.2rem; border-radius: 14px; box-shadow: 0 2px 8px rgba(24,55,43,.035); min-height: 112px; }
    [data-testid="stMetricLabel"] { color: #5d7167; font-size: .88rem; }
    [data-testid="stMetricValue"] { color: #18372b; font-weight: 650; }
    [data-testid="stSidebar"] { background: #eaf0eb; border-right: 1px solid #dce6df; }
    [data-testid="stSidebar"] h2 { font-size: 1.1rem; }
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] { color: #5d7167; }
    .stTabs [data-baseweb="tab-list"] { gap: .35rem; border-bottom: 1px solid #d8e1d7; }
    .stTabs [data-baseweb="tab"] { height: 3.15rem; padding: 0 1rem; }
    .agri-hero { display:flex; align-items:center; justify-content:space-between; gap:1.5rem; padding:1.65rem 2rem; margin:0 0 1.15rem; border-radius:20px; color:#fff; background:linear-gradient(115deg,#173c2d 0%,#286447 72%,#397755 100%); box-shadow:0 8px 24px rgba(23,60,45,.12); }
    .agri-eyebrow { color:#c8e0d0; font-size:.72rem; font-weight:700; letter-spacing:.14em; text-transform:uppercase; }
    .agri-title { margin:.25rem 0 .12rem; color:#fff; font-size:2.1rem; line-height:1.15; font-weight:750; letter-spacing:-.04em; }
    .agri-subtitle { color:#e2eee6; font-size:1rem; }
    .agri-pill { white-space:nowrap; border:1px solid rgba(255,255,255,.35); background:rgba(255,255,255,.1); border-radius:999px; padding:.55rem .85rem; color:#fff; font-size:.77rem; font-weight:650; letter-spacing:.03em; }
    @media (max-width:700px) { .agri-hero { align-items:flex-start; flex-direction:column; padding:1.3rem; } .agri-pill { white-space:normal; } .block-container { padding-left:1rem; padding-right:1rem; } }
</style>
""", unsafe_allow_html=True)

SEED = 2027
RWANDA_DISTRICTS = {
    "Kigali City": ["Gasabo", "Kicukiro", "Nyarugenge"],
    "Eastern Province": ["Bugesera", "Gatsibo", "Kayonza", "Kirehe", "Ngoma", "Nyagatare", "Rwamagana"],
    "Northern Province": ["Burera", "Gakenke", "Gicumbi", "Musanze", "Rulindo"],
    "Southern Province": ["Gisagara", "Huye", "Kamonyi", "Muhanga", "Nyamagabe", "Nyanza", "Nyaruguru", "Ruhango"],
    "Western Province": ["Karongi", "Ngororero", "Nyabihu", "Nyamasheke", "Rubavu", "Rutsiro", "Rusizi"],
}
RWANDA_DISTRICT_NAMES = [name for names in RWANDA_DISTRICTS.values() for name in names]


@st.cache_data
def make_data(farmers_per_district=300, seasons=8, seed=SEED):
    rng = np.random.default_rng(seed)
    rows = []
    languages = np.array(["English", "isiZulu", "Sesotho"])
    soil_types = np.array(["Sandy", "Loam", "Clay"])
    district_index = {name: index for index, name in enumerate(RWANDA_DISTRICT_NAMES)}
    for season in range(seasons):
        for district in RWANDA_DISTRICT_NAMES:
            # Fictional district climate and soil differences make the selected
            # district's summaries distinct while retaining a shared data schema.
            index = district_index[district]
            rain_offset = ((index * 17) % 81) - 40
            heat_offset = ((index * 7) % 17) / 10 - .8
            sandy_share = .25 + (index % 5) * .05
            seasonal_rain = rng.normal(520 + rain_offset, 95)
            seasonal_temp = rng.normal(25 + heat_offset, 1.8)
            for farmer in range(farmers_per_district):
                soil = rng.choice(soil_types, p=[sandy_share, .55 - sandy_share / 2, .45 - sandy_share / 2])
                planting_day = int(rng.integers(1, 45))
                flowering_rain = max(0, rng.normal(seasonal_rain * 0.24, 32))
                rain_total = max(100, rng.normal(seasonal_rain, 55))
                flowering_temp = rng.normal(seasonal_temp + 1.1, 1.8)
                forecast_rain = max(0, rain_total + rng.normal(0, 95))
                forecast_temp = flowering_temp + rng.normal(0, 2.0)
                soil_factor = {"Sandy": -0.9, "Loam": 0.9, "Clay": 0.1}[soil]
                drought = flowering_rain < 95 and rain_total < 390
                pest = rng.random() < (0.23 if flowering_temp > 27 else 0.11)
                severe = rng.random() < 0.035
                pest = pest or severe
                ndvi = np.clip(0.78 - max(0, 110 - flowering_rain) * 0.002 + rng.normal(0, .07), .15, .95)
                satellite_rain = max(0, rain_total + rng.normal(0, 65))
                drought_risk = drought or (flowering_rain < 115 and soil == "Sandy")
                yield_t_ha = 3.2 + soil_factor + min(flowering_rain, 180) * .004 - max(0, flowering_temp - 29) * .08
                yield_t_ha -= 1.05 if drought else 0
                yield_t_ha -= (1.65 if severe else 0.75 if pest else 0)
                yield_t_ha = max(.25, yield_t_ha + rng.normal(0, .48))
                rows.append({
                    "season": season + 1, "district": district,
                    "farmer_id": f"SYN-{index+1:02}-{season+1:02}-{farmer+1:04}",
                    "plot_x": float(rng.uniform(-1, 1)), "plot_y": float(rng.uniform(-1, 1)),
                    "crop": "Maize", "planting_day": planting_day,
                    "language": rng.choice(languages), "soil": soil,
                    "rainfall_mm": rain_total, "flowering_rain_mm": flowering_rain,
                    "temperature_c": flowering_temp, "forecast_rain_mm": forecast_rain,
                    "forecast_temp_c": forecast_temp, "satellite_rain_mm": satellite_rain,
                    "vegetation_index": ndvi, "drought_risk": int(drought_risk),
                    "pest_report": int(pest), "severe_outbreak": int(severe),
                    "yield_t_ha": yield_t_ha,
                })
    df = pd.DataFrame(rows)
    # Synthetic missingness in sensor-derived measures.
    for col in ["satellite_rain_mm", "vegetation_index", "forecast_rain_mm"]:
        mask = rng.random(len(df)) < .035
        df.loc[mask, col] = np.nan
    return df


@st.cache_data
def make_daily_weather(district, seasons=8, days=140, seed=SEED + 1):
    rng = np.random.default_rng(seed)
    records = []
    index = RWANDA_DISTRICT_NAMES.index(district)
    rain_offset = ((index * 17) % 81) - 40
    heat_offset = ((index * 7) % 17) / 10 - .8
    for season in range(1, seasons + 1):
        seasonal_rain = rng.normal(520 + rain_offset, 95)
        seasonal_temp = rng.normal(25 + heat_offset, 1.8)
        # A synthetic wet-season curve with day-to-day variability.
        for day in range(1, days + 1):
            wet_probability = .10 + .30 * np.exp(-((day - 68) / 37) ** 2)
            rainfall = rng.gamma(1.5, 5.5) if rng.random() < wet_probability else 0.0
            rainfall *= max(.45, seasonal_rain / 520)
            temperature = seasonal_temp + 3.0 * np.sin((day - 20) / days * 2 * np.pi) + rng.normal(0, 1.8)
            records.append({
                "season": season, "day": day,
                "rainfall_mm": rainfall, "temperature_c": temperature,
                "forecast_rain_mm": max(0, rainfall + rng.normal(0, 7.5)),
                "forecast_temp_c": temperature + rng.normal(0, 1.6),
            })
    return pd.DataFrame(records)


@st.cache_data
def load_rwanda_boundaries():
    boundary_path = Path(__file__).parent / "rwanda_districts.geojson"
    with boundary_path.open(encoding="utf-8") as boundary_file:
        boundaries = json.load(boundary_file)
    return boundaries


@st.cache_resource
def fit_model(data):
    train = data[data.season <= data.season.max() - 2].copy()
    test = data[data.season > data.season.max() - 2].copy()
    features = ["flowering_rain_mm", "forecast_rain_mm", "forecast_temp_c", "satellite_rain_mm", "vegetation_index", "planting_day", "soil"]
    categorical = ["soil"]
    x_train = pd.get_dummies(train[features], columns=categorical).fillna(train[features].median(numeric_only=True).to_dict())
    x_test = pd.get_dummies(test[features], columns=categorical).reindex(columns=x_train.columns, fill_value=0)
    model = RandomForestClassifier(n_estimators=160, min_samples_leaf=8, class_weight="balanced", random_state=SEED)
    model.fit(x_train, train["drought_risk"])
    test["risk_score"] = model.predict_proba(x_test)[:, 1]
    test["model_alert"] = (test.risk_score >= .58).astype(int)
    return model, test, features


data = make_data()
model, scored, features = fit_model(data)

st.markdown("""
<section class="agri-hero">
  <div>
    <div class="agri-eyebrow">Rwanda | Maize | Climate risk monitoring</div>
    <div class="agri-title">AgriAlert</div>
    <div class="agri-subtitle">District-level early warning and advisory workflow</div>
  </div>
  <div class="agri-pill">Prototype demonstration</div>
</section>
""", unsafe_allow_html=True)
with st.sidebar:
    st.header("Pilot settings")
    province = st.selectbox("Province or city", list(RWANDA_DISTRICTS), index=1)
    district = st.selectbox("District", RWANDA_DISTRICTS[province], index=RWANDA_DISTRICTS[province].index("Nyagatare") if province == "Eastern Province" else 0)
    st.caption("District boundaries follow Rwanda's real administrative areas. Records are generated for demonstration.")
    st.divider()
    st.markdown("**Crop**  \nMaize")
    st.markdown("**Risks**  \nFlowering-stage drought and pest reports")
    st.markdown("**Scenario scale**  \n300 plots per district, per season")
    st.markdown("**Evaluation**  \nTwo latest seasons held out")
    st.divider()
    st.caption("Alert delivery is not connected. No messages are sent.")

daily = make_daily_weather(district)
latest = int(scored.season.max())
district_history = data[data.district == district].copy()
district_scored = scored[scored.district == district].copy()
current = district_scored[district_scored.season == latest].copy()
high = current[current.risk_score >= .58].copy()

tab1, tab2, tab3, tab4 = st.tabs(["District overview", "Alert review", "Model evaluation", "Data notes"])
with tab1:
    st.subheader("Rwanda district map")
    st.caption(f"Selected district: {district}, {province}. District boundaries are real; generated farm records are not mapped as real locations.")
    rwanda_boundaries = load_rwanda_boundaries()
    selected_feature = next(
        feature for feature in rwanda_boundaries["features"]
        if feature["properties"].get("district") == district
    )
    selected_geojson = {"type": "FeatureCollection", "features": [selected_feature]}

    def district_map(features, selected_name, country_view=False):
        """Draw the provided NISR GeoJSON polygons directly for a dependable static map."""
        fig, ax = plt.subplots(figsize=(6.8 if country_view else 4.8, 5.6), dpi=130)
        ax.set_facecolor("#f5f7f2")
        all_x, all_y = [], []
        for feature in features:
            geometry = feature["geometry"]
            polygons = geometry["coordinates"] if geometry["type"] == "MultiPolygon" else [geometry["coordinates"]]
            is_selected = feature["properties"].get("district") == selected_name
            color = "#e46b35" if is_selected else "#cddbcf"
            edge = "#193b2b" if is_selected else "#718477"
            for polygon in polygons:
                ring = polygon[0]
                vertices = [(point[0], point[1]) for point in ring]
                all_x.extend(x for x, _ in vertices)
                all_y.extend(y for _, y in vertices)
                codes = [MatplotlibPath.MOVETO] + [MatplotlibPath.LINETO] * (len(vertices) - 2) + [MatplotlibPath.CLOSEPOLY]
                ax.add_patch(PathPatch(
                    MatplotlibPath(vertices, codes), facecolor=color, edgecolor=edge,
                    linewidth=1.8 if is_selected else .8, zorder=2 if is_selected else 1,
                    joinstyle="round",
                ))
        if all_x and all_y:
            pad_x = (max(all_x) - min(all_x)) * (.055 if country_view else .16)
            pad_y = (max(all_y) - min(all_y)) * (.055 if country_view else .16)
            ax.set_xlim(min(all_x) - pad_x, max(all_x) + pad_x)
            ax.set_ylim(min(all_y) - pad_y, max(all_y) + pad_y)
        ax.set_aspect("equal", adjustable="box")
        ax.axis("off")
        fig.patch.set_facecolor("#f5f7f2")
        fig.tight_layout(pad=0.1)
        return fig

    country_view, district_view = st.columns([1.2, 1])
    with country_view:
        st.markdown("**Rwanda**")
        country_map = district_map(rwanda_boundaries["features"], district, country_view=True)
        st.pyplot(country_map, width="stretch")
        plt.close(country_map)
    with district_view:
        st.markdown(f"**{district} District**")
        focused_map = district_map([selected_feature], district)
        st.pyplot(focused_map, width="stretch")
        plt.close(focused_map)
    st.caption("District boundaries: National Institute of Statistics of Rwanda (NISR), District Boundary 2022. Demonstration records are not spatially located.")
    col1, col2, col3 = st.columns(3)
    col1.metric("Held-out season", f"{latest}")
    col2.metric("District plots", f"{len(current):,}")
    col3.metric("High-risk alerts", f"{len(high):,}")
    col4, col5, col6 = st.columns(3)
    col4.metric("Pest reports", f"{current.pest_report.sum():,}")
    col5.metric("Drought rate", f"{current.drought_risk.mean():.1%}")
    col6.metric("Rainfall (mm)", f"{current.flowering_rain_mm.mean():.0f}")
    st.caption(f"{district} demonstration results | {len(district_history):,} plots across 8 seasons | headline counts show held-out season {latest}.")
    a, b = st.columns(2)
    with a:
        st.subheader("Risk levels")
        risk_bins = pd.cut(
            current["risk_score"],
            bins=[0, .2, .4, .58, .8, 1.000001],
            labels=["Very low", "Low", "Watch", "High", "Very high"],
            include_lowest=True,
        )
        risk_counts = risk_bins.value_counts(sort=False).rename_axis("Risk band").to_frame("Plots")
        fig, ax = plt.subplots(figsize=(7, 4.1), dpi=130)
        bars = ax.barh(risk_counts.index.astype(str), risk_counts["Plots"], color="#397755", height=.58)
        ax.set_xlabel("Plots", color="#5d7167")
        ax.set_xlim(0, max(1, int(risk_counts["Plots"].max() * 1.18)))
        ax.xaxis.grid(True, color="#e6ece7", linewidth=.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#dce6df")
        ax.tick_params(axis="y", length=0, colors="#40564a")
        ax.tick_params(axis="x", colors="#607168")
        ax.set_facecolor("#ffffff")
        fig.patch.set_facecolor("#ffffff")
        for bar in bars:
            ax.text(bar.get_width() + max(1, ax.get_xlim()[1] * .015), bar.get_y() + bar.get_height() / 2, f"{int(bar.get_width())}", va="center", color="#40564a", fontsize=9)
        fig.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)
    with b:
        st.subheader("Yield by season")
        st.line_chart(district_history.groupby("season").yield_t_ha.mean())

with tab2:
    st.subheader("Officer approval queue (simulated)")
    st.write("High-risk records are held for an extension officer review before a hypothetical advisory would be sent.")
    queue = high[["farmer_id", "language", "soil", "risk_score", "flowering_rain_mm", "forecast_rain_mm", "pest_report"]].sort_values("risk_score", ascending=False).copy()
    queue["draft_advisory"] = queue.apply(lambda r: "Check crop moisture; contact extension officer" if r.language == "English" else ("Hlola umswakama wesilimo; xhumana nesikhulu sezolimo" if r.language == "isiZulu" else "Lekola mongobo wa lijalo; ikopanye le ofisiri ya temo"), axis=1)
    queue["status"] = "Pending review"
    st.dataframe(queue.head(100), width="stretch", hide_index=True)
    st.info("Language strings are illustrative drafts and require translation and agronomist review. Offline field reporting and delivery gateways are represented as future integration points.")

with tab3:
    st.subheader("Held-out season results")
    y = district_scored.drought_risk
    p = district_scored.model_alert
    cc = confusion_matrix(y, p, labels=[0,1])
    report = classification_report(y, p, output_dict=True, zero_division=0)
    a, b, c = st.columns(3)
    a.metric("Recall", f"{report['1']['recall']:.1%}")
    b.metric("Precision", f"{report['1']['precision']:.1%}")
    c.metric("F1", f"{report['1']['f1-score']:.1%}")
    st.write("Confusion matrix (actual rows by predicted columns; 0 = no drought, 1 = drought)")
    st.dataframe(pd.DataFrame(cc, index=["Actual no drought", "Actual drought"], columns=["Predicted no drought", "Predicted drought"]), width="stretch")
    try:
        st.metric("ROC AUC", f"{roc_auc_score(y, scored.risk_score):.3f}")
    except ValueError:
        st.caption("ROC AUC unavailable because the held-out split has one class.")
    st.caption(f"{district}: metrics use two held-out generated seasons ({len(district_scored):,} plots). They do not establish real-world predictive accuracy.")

with tab4:
    st.subheader("Demonstration data design")
    st.info("All farmer and environmental records are scenario-generated for software testing. They are not field observations and do not establish forecast accuracy or farmer benefit.")
    st.write(f"Daily scenario weather and noisy forecasts for {district}, latest generated season")
    daily_latest = daily[daily.season == daily.season.max()].set_index("day")
    st.line_chart(daily_latest[["rainfall_mm", "forecast_rain_mm", "temperature_c", "forecast_temp_c"]])
    st.markdown("""
- Eight generated seasons, 300 fictional farmer plots per district per season, and two latest seasons held out.
- Daily-weather concepts are summarized into season and flowering-stage values for this compact demo; forecasts and satellite estimates contain noise and missing values.
- Yield rules encode lower yield under low flowering rainfall, heat stress, sandy soil, and pest outbreaks. Rare severe pest scenarios are included.
- Farmer profiles use dummy IDs, arbitrary coordinates, and example languages. There are no real phone numbers or personal records.
- Risk labels are generated by scenario rules. An agronomist should review those rules and patterns before any pilot design is treated as credible.

**Not demonstrated:** real forecast ingestion, geospatial satellite/soil services, accurate risk prediction, farmer benefit, production security, national privacy compliance, ethical approval, or actual SMS/voice delivery.
""")
    st.download_button("Download demonstration plot records (CSV)", data.to_csv(index=False).encode("utf-8"), file_name="agrialert_demo_plot_records.csv", mime="text/csv")
    st.download_button("Download demonstration weather (CSV)", daily.to_csv(index=False).encode("utf-8"), file_name="agrialert_demo_daily_weather.csv", mime="text/csv")
