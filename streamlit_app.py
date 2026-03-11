import streamlit as st
import pandas as pd
import requests

st.set_page_config(layout="wide")

response = requests.get("http://127.0.0.1:5000/data")
data = response.json()
df = pd.DataFrame(data)


st.markdown("""
<style>
/* Sidebar background */
section[data-testid="stSidebar"] {
    background-color: #e0f2fe; /* light sky blue */
    border-right: 2px solid #0284c7; /* accent blue border */
    padding: 15px;
}

/* Main content background */
div[data-testid="stAppViewContainer"] {
    background-color: #ffffff; /* clean white */
    padding: 20px;
}

/* Title styling */
.main-title {
    text-align: center;
    font-size: 32px;
    font-weight: 700;
    color: #ffffff;
    background: linear-gradient(90deg, #0284c7, #06b6d4); /* blue-teal gradient */
    padding: 12px;
    border-radius: 8px;
    margin-bottom: 20px;
}

/* KPI boxes */
.kpi-box {
    padding: 18px;
    border-radius: 10px;
    text-align: center;
    font-size: 20px;
    font-weight: 600;
    color: #111827;
    margin-bottom: 10px;
}

/* Bright KPI accents */
.views-box {
    background-color: #fef3c7; /* soft yellow */
    border: 2px solid #f59e0b; /* amber border */
    color: #b45309;
}

.engagement-box {
    background-color: #ede9fe; /* soft violet */
    border: 2px solid #7c3aed; /* purple border */
    color: #4c1d95;
}
</style>
""", unsafe_allow_html=True)


st.sidebar.markdown("## 📅 Select Year")
selected_year = st.sidebar.selectbox("", df["year"].unique())

filtered_df = df[df["year"] == selected_year]

total_views = int(filtered_df["total_views"].values[0])
avg_engagement = float(filtered_df["avg_engagement_rate"].values[0])

st.markdown('<div class="main-title">📊 MEDIA CONTENT ANALYTICS PLATFORM</div>', unsafe_allow_html=True)


col1, col2 = st.columns(2)

with col1:
    st.markdown(
        f'<div class="kpi-box views-box">Total Views<br>{total_views:,}</div>',
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f'<div class="kpi-box engagement-box">Average Engagement Rate<br>{avg_engagement:.2f}%</div>',
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)


col1, col2, col3 = st.columns([1,1,1])

with col1:
    st.markdown("### Views")
    st.bar_chart(filtered_df.set_index("year")["total_views"], height=250)

with col2:
    st.markdown("### Engagement Rate")
    st.bar_chart(filtered_df.set_index("year")["avg_engagement_rate"], height=250)

with col3:
    st.markdown("### Data Summary")
    st.dataframe(filtered_df, height=250, use_container_width=True)
