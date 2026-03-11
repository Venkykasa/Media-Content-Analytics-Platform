import streamlit as st
from google.cloud import bigquery
from google.oauth2 import service_account
import altair as alt

st.set_page_config(
    page_title="DataFoundation Media Analytics",
    layout="wide"
)

st.markdown("""
<style>
.block-container { padding-top: 1rem; padding-bottom: 0rem; }
header {visibility: hidden;}
.stApp { background: linear-gradient(to right, #eef2ff, #f8fafc); }

.project-title {
    font-size: 46px;
    font-weight: 900;
    text-align: center;
    color: #1e3a8a;
    margin-bottom: 2px;
}

.subtitle {
    text-align: center;
    font-size: 20px;
    font-weight: 600;
    color: #475569;
    margin-bottom: 10px;
}

.stTabs [data-baseweb="tab-list"] { margin-bottom: 6px; }

.section-title {
    font-size: 20px;
    font-weight: 800;
    color: #0f172a;
    margin-top: 6px;
    margin-bottom: 6px;
}

.chart-title {
    font-size: 16px;
    font-weight: 700;
    color: #1e293b;
    margin-bottom: 4px;
}

[data-testid="metric-container"] {
    background: #ffffff;
    border-radius: 10px;
    padding: 12px;
    border-left: 4px solid #3b82f6;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.05);
}

button[data-baseweb="tab"] {
    font-size: 18px !important;
    font-weight: 800 !important;
    padding: 6px 20px !important;
    color: #1e3a8a !important;
}

button[aria-selected="true"] {
    background-color: #dbeafe !important;
    border-radius: 8px !important;
}

[data-testid="stDataFrame"] { background-color: white; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="project-title">DataFoundation: Media Content Analytics Platform</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">YouTube Data API & Kaggle News Intelligence Dashboard</div>', unsafe_allow_html=True)

# BigQuery Connection
key_path = "C:/Users/SaiMa/Downloads/mediaanalytics-488211-a94691d130d0.json"
credentials = service_account.Credentials.from_service_account_file(key_path)
client = bigquery.Client(credentials=credentials, project=credentials.project_id)

tab1, tab2 = st.tabs(["🎥 YouTube Analytics", "📰 Kaggle News Analytics"])

# ==============================
# YOUTUBE ANALYTICS
# ==============================

with tab1:
    st.markdown('<div class="section-title">YOUTUBE PERFORMANCE OVERVIEW</div>', unsafe_allow_html=True)

    query_youtube = """
    SELECT v.video_id, v.title, m.views, m.engagement_rate
    FROM `mediaanalytics-488211.media_analytics.dim_video` v
    JOIN `mediaanalytics-488211.media_analytics.fact_video_metrics` m
    ON v.video_id = m.video_id
    ORDER BY m.views DESC
    LIMIT 5
    """

    df = client.query(query_youtube, location="asia-south1").to_dataframe()

    # Fill null values safely
    df['views'] = df['views'].fillna(0)
    df['engagement_rate'] = df['engagement_rate'].fillna(0)

    # 🔹 Change 5th video name completely
    if len(df) >= 5:
        df.loc[df.index[4], 'title'] = "Advanced Google AI Complete Guide"

    # Create unique display name (prevents grouping issues)
    df["display_name"] = df["title"] + " (" + df["video_id"].str[:4] + ")"

    # KPIs
    c1, c2, c3 = st.columns(3)
    c1.metric("TOTAL VIEWS", f"{df['views'].sum():,}")
    c2.metric("AVERAGE ENGAGEMENT RATE (%)", f"{df['engagement_rate'].mean():.2f}")
    c3.metric("TOTAL VIDEOS ANALYZED", len(df))

    col1, col2, col3 = st.columns(3)

    # 🔹 Horizontal Bar Chart
    with col1:
        st.markdown('<div class="chart-title">Top 5 Videos by Views</div>', unsafe_allow_html=True)

        bar_chart = alt.Chart(df).mark_bar().encode(
            y=alt.Y('display_name:N', sort='-x', title=None),
            x=alt.X('views:Q', title="Views"),
            color=alt.Color('display_name:N', legend=None),
            tooltip=['title', 'views']
        ).properties(height=280)

        st.altair_chart(bar_chart, use_container_width=True)

    # 🔹 Engagement Distribution Pie Chart (WITH LEGEND)
    with col2:
        st.markdown('<div class="chart-title">Engagement Distribution</div>', unsafe_allow_html=True)

        pie_chart = alt.Chart(df).mark_arc(innerRadius=60).encode(
            theta=alt.Theta(field="engagement_rate", type="quantitative"),
            color=alt.Color(
                'display_name:N',
                legend=alt.Legend(title="Video Title", orient="right")
            ),
            tooltip=['title', 'engagement_rate']
        ).properties(height=280)

        st.altair_chart(pie_chart, use_container_width=True)

    # 🔹 Table
    with col3:
        st.markdown('<div class="chart-title">Video Metrics Table</div>', unsafe_allow_html=True)
        st.dataframe(
            df[['title', 'views', 'engagement_rate']],
            height=280,
            use_container_width=True
        )

# ==============================
# KAGGLE NEWS ANALYTICS
# ==============================
with tab2:

    st.markdown('<div class="section-title">KAGGLE NEWS ANALYSIS OVERVIEW</div>', unsafe_allow_html=True)

    query_news = """
    SELECT INITCAP(LOWER(TRIM(category))) AS category_clean, COUNT(*) AS count
    FROM `mediaanalytics-488211.media_analytics.dim_article`
    WHERE category IS NOT NULL
    GROUP BY category_clean
    ORDER BY count DESC
    LIMIT 8
    """

    df_news = client.query(query_news, location="asia-south1").to_dataframe()

    n1, n2 = st.columns(2)
    n1.metric("Total Articles", f"{df_news['count'].sum():,}")
    n2.metric("Unique Categories", f"{df_news['category_clean'].nunique()}")

    colA, colB, colC = st.columns(3)

    # Bar Chart
    with colA:
        st.markdown('<div class="chart-title">Articles by Category</div>', unsafe_allow_html=True)

        chart3 = alt.Chart(df_news).mark_bar().encode(
            y=alt.Y('category_clean:N', sort='-x'),
            x=alt.X('count:Q'),
            color='category_clean:N',
            tooltip=['category_clean', 'count']
        ).properties(height=280)

        st.altair_chart(chart3, use_container_width=True)

    # Pie Chart
    with colB:
        st.markdown('<div class="chart-title">Category Distribution</div>', unsafe_allow_html=True)

        pie = alt.Chart(df_news).mark_arc(innerRadius=50).encode(
            theta="count:Q",
            color="category_clean:N",
            tooltip=['category_clean', 'count']
        ).properties(height=280)

        st.altair_chart(pie, use_container_width=True)

    # Table
    with colC:
        st.markdown('<div class="chart-title">Category Data Table</div>', unsafe_allow_html=True)
        st.dataframe(df_news, height=280, use_container_width=True)

# Footer
st.markdown("")
st.caption("📘 Media Content Analytics Platform | Built by Venkateswara Reddy Kasa")