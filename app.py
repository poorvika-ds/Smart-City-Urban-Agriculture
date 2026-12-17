import streamlit as st
import pandas as pd

# PAGE SETTINGS
st.set_page_config(
    page_title="Smart Agriculture Dashboard",
    page_icon="🌱",
    layout="wide"
)

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #f0f7f0;
}
h1, h2, h3 {
    color: #205c38;
}
div[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #d5e8d5;
}
/* Fix dashboard background and text visibility */

[data-testid="stAppViewContainer"] {
    background-color: #0e1117 !important;
    color: white !important;
}

[data-testid="stHeader"] {
    background-color: transparent !important;
}

[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: white !important;
}
/* Fix white dashboard cards */

[data-testid="stMetric"] {
    background-color: #1e293b !important;
    padding: 20px !important;
    border-radius: 12px !important;
    border: 1px solid #475569 !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: #ffffff !important;
}

[data-testid="stMetricLabel"] p {
    color: #ffffff !important;
}

[data-testid="stMetricValue"] div {
    color: #ffffff !important;
}

</style>
""", unsafe_allow_html=True)

# TITLE
st.title("🌱 Smart City Urban Agriculture")
st.subheader("Smart Soil Analysis & Plant Recommendation System")

st.write(
    "A Python-based educational dashboard to understand "
    "soil conditions and support urban farming."
)

st.divider()

# SIDEBAR INPUTS
st.sidebar.header("🌿 Enter Soil Details")

soil = st.sidebar.selectbox(
    "Select Soil Type",
    ["Loamy Soil", "Sandy Soil", "Clay Soil", "Silty Soil"]
)

moisture = st.sidebar.slider(
    "Soil Moisture (%)", 0, 100, 40
)

nitrogen = st.sidebar.number_input(
    "Nitrogen (mg/kg)", 0, 200, 50
)

phosphorus = st.sidebar.number_input(
    "Phosphorus (mg/kg)", 0, 200, 40
)

potassium = st.sidebar.number_input(
    "Potassium (mg/kg)", 0, 200, 40
)

ph = st.sidebar.slider(
    "Soil pH", 0.0, 14.0, 6.5, 0.1
)

temperature = st.sidebar.number_input(
    "Temperature (°C)", 0.0, 60.0, 28.0
)

humidity = st.sidebar.slider(
    "Air Humidity (%)", 0, 100, 60
)

st.sidebar.info(
    "Enter sample values or values obtained from soil testing."
)

# DASHBOARD METRICS
st.header("📊 Soil Monitoring Dashboard")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Soil Moisture", f"{moisture}%")
c2.metric("Soil pH", f"{ph}")
c3.metric("Temperature", f"{temperature} °C")
c4.metric("Humidity", f"{humidity}%")

st.divider()

# NUTRIENT ANALYSIS
st.header("🧪 Soil Nutrient Analysis")

n1, n2, n3 = st.columns(3)

n1.metric("Nitrogen (N)", f"{nitrogen} mg/kg")
n2.metric("Phosphorus (P)", f"{phosphorus} mg/kg")
n3.metric("Potassium (K)", f"{potassium} mg/kg")

st.caption(
    "NPK values use illustrative educational thresholds. "
    "Actual nutrient interpretation depends on laboratory "
    "testing methods, units and local soil standards."
)

# NUTRIENT CHART
st.subheader("Nutrient Comparison")

chart_data = pd.DataFrame({
    "Nutrient": ["Nitrogen", "Phosphorus", "Potassium"],
    "Value": [nitrogen, phosphorus, potassium]
})

st.bar_chart(
    chart_data.set_index("Nutrient")
)

st.divider()

# SOIL CONDITION
st.header("🌍 Soil Condition Report")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Moisture Condition")

    if moisture < 30:
        st.warning("Soil is dry. Watering may be needed.")
    elif moisture <= 70:
        st.success("Moderate moisture level.")
    else:
        st.info("High moisture level. Avoid unnecessary watering.")

    st.subheader("pH Condition")

    if ph < 5.5:
        st.warning("Soil is acidic.")
    elif ph <= 7.5:
        st.success("Soil pH is in a generally suitable range.")
    else:
        st.warning("Soil is alkaline.")

with col2:
    st.subheader("Nutrient Condition")

    for name, value in [
        ("Nitrogen", nitrogen),
        ("Phosphorus", phosphorus),
        ("Potassium", potassium)
    ]:
        if value < 30:
            st.warning(f"{name}: Low sample reading")
        elif value < 60:
            st.info(f"{name}: Moderate sample reading")
        else:
            st.success(f"{name}: Higher sample reading")

st.divider()

# PLANT RECOMMENDATION
st.header("🌿 Suitable Plant Recommendations")

plants = {
    "Loamy Soil": [
        "Tomato", "Beans", "Potato", "Spinach"
    ],
    "Sandy Soil": [
        "Carrot", "Watermelon", "Groundnut"
    ],
    "Clay Soil": [
        "Rice", "Broccoli", "Cabbage"
    ],
    "Silty Soil": [
        "Cucumber", "Peas", "Cabbage"
    ]
}

st.write(f"Selected soil: **{soil}**")

st.success("Suggested plants based on the selected soil type:")

plant_cols = st.columns(4)

for i, plant in enumerate(plants[soil]):
    with plant_cols[i]:
        st.markdown(f"### 🌱 {plant}")

st.caption(
    "These are preliminary suggestions based on soil type, "
    "not scientifically validated crop predictions. "
    "Crop selection also depends on climate, season, "
    "nutrients, drainage and local growing conditions."
)

st.divider()

# FINAL SUMMARY
st.header("📋 Agriculture Recommendations")

recommendations = []

if moisture < 30:
    recommendations.append("Check soil moisture and consider watering.")
elif moisture > 70:
    recommendations.append("Check drainage and avoid excess watering.")
else:
    recommendations.append("Continue monitoring soil moisture.")

if ph < 5.5:
    recommendations.append("Consider soil testing for acidity management.")
elif ph > 7.5:
    recommendations.append("Consider soil testing for alkalinity management.")
else:
    recommendations.append("Soil pH is within the selected demonstration range.")

if nitrogen < 30:
    recommendations.append("Check nitrogen levels through a soil test.")

if phosphorus < 30:
    recommendations.append("Check phosphorus levels through a soil test.")

if potassium < 30:
    recommendations.append("Check potassium levels through a soil test.")

for item in recommendations:
    st.write("✅", item)

# DOWNLOAD REPORT
report = f"""
SMART CITY URBAN AGRICULTURE
SOIL ANALYSIS REPORT

Soil Type: {soil}
Soil Moisture: {moisture}%
Nitrogen: {nitrogen} mg/kg
Phosphorus: {phosphorus} mg/kg
Potassium: {potassium} mg/kg
Soil pH: {ph}
Temperature: {temperature} °C
Air Humidity: {humidity}%

Suggested Plants:
{', '.join(plants[soil])}

Recommendations:
{chr(10).join(recommendations)}

Note: Educational prototype using sample inputs.
Not a substitute for laboratory soil testing.
"""

st.download_button(
    label="📥 Download Soil Analysis Report",
    data=report,
    file_name="Soil_Analysis_Report.txt",
    mime="text/plain"
)

st.divider()

st.markdown(
    "<h3 style='text-align:center;color:#205c38;'>"
    "🌱 Smart Farming | Healthy Soil | Greener Cities"
    "</h3>",
    unsafe_allow_html=True
)

st.caption("Smart City Urban Agriculture – IDT Project")