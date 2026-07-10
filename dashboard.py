import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Digital Divide Dashboard", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("data/clean/digital_divide_clean.csv")

df = load_data()

st.title("🌐 The Global Digital Divide")
st.markdown("Internet access vs. GDP per capita, 2000–2023 · Source: World Bank Open Data")

# --- Sidebar filters ---
st.sidebar.header("Filters")
years = sorted(df["year"].unique())
selected_year = st.sidebar.slider("Year", min(years), max(years), max(years))

countries = sorted(df["country"].unique())
selected_countries = st.sidebar.multiselect(
    "Compare specific countries (optional)",
    countries,
    default=["India", "United States", "Nigeria", "Germany"]
)

year_df = df[df["year"] == selected_year]

# --- KPI row ---
col1, col2, col3 = st.columns(3)
col1.metric("Countries with data", year_df["country"].nunique())
col2.metric("Global avg internet access", f"{year_df['internet_pct'].mean():.1f}%")
col3.metric("Median GDP per capita", f"${year_df['gdp_per_capita'].median():,.0f}")

# --- Scatter: internet access vs GDP ---
st.subheader(f"Internet Access vs. GDP per Capita ({selected_year})")
fig1 = px.scatter(
    year_df, x="gdp_per_capita", y="internet_pct",
    hover_name="country", log_x=True,
    labels={"gdp_per_capita": "GDP per capita (USD, log scale)", "internet_pct": "Internet users (% of population)"},
    color="internet_pct", color_continuous_scale="Blues"
)
st.plotly_chart(fig1, use_container_width=True)

# --- Trend lines for selected countries ---
st.subheader("Internet Access Over Time")
if selected_countries:
    trend_df = df[df["country"].isin(selected_countries)]
    fig2 = px.line(
        trend_df, x="year", y="internet_pct", color="country",
        labels={"internet_pct": "Internet users (%)", "year": "Year"}
    )
    st.plotly_chart(fig2, use_container_width=True)
else:
    st.info("Select countries in the sidebar to compare trends.")

# --- World map ---
st.subheader(f"Internet Access by Country ({selected_year})")
fig3 = px.choropleth(
    year_df, locations="country_code", color="internet_pct",
    hover_name="country", color_continuous_scale="Blues",
    labels={"internet_pct": "Internet users (%)"}
)
st.plotly_chart(fig3, use_container_width=True)

# --- Raw data ---
with st.expander("View raw data"):
    st.dataframe(year_df.sort_values("internet_pct", ascending=False))