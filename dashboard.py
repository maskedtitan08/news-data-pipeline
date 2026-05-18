import streamlit as st
import pandas as pd
import plotly.express as px
from loader import fetch_all

# Page config
st.set_page_config(
    page_title="News Pipeline Dashboard",
    page_icon="📰",
    layout="wide"
)

@st.cache_data
def load_data():
    df = fetch_all()
    df["published_date"] = pd.to_datetime(df["published_date"])
    return df

df = load_data()

# Header
st.title("📰 News Pipeline Dashboard")
st.markdown("Real-time news analytics across topics — powered by NewsAPI")
st.divider()

# Sidebar filters
st.sidebar.header("Filters")
topics = ["All"] + sorted(df["topic"].unique().tolist())
selected_topic = st.sidebar.selectbox("Select Topic", topics)
date_range = st.sidebar.date_input(
    "Date Range",
    value=[df["published_date"].min(), df["published_date"].max()]
)

# Apply filters
filtered_df = df.copy()
if selected_topic != "All":
    filtered_df = filtered_df[filtered_df["topic"] == selected_topic]
if len(date_range) == 2:
    filtered_df = filtered_df[
        (filtered_df["published_date"] >= pd.Timestamp(date_range[0])) &
        (filtered_df["published_date"] <= pd.Timestamp(date_range[1]))
    ]

# KPI cards
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Articles",    len(filtered_df))
col2.metric("Topics Covered",    filtered_df["topic"].nunique())
col3.metric("Unique Sources",    filtered_df["source"].nunique())
col4.metric("Date Range (days)", (filtered_df["published_date"].max() - filtered_df["published_date"].min()).days + 1)

st.divider()

# Row 1 - Articles by topic + Articles over time
col1, col2 = st.columns(2)

with col1:
    st.subheader("Articles by Topic")
    topic_counts = filtered_df["topic"].value_counts().reset_index()
    topic_counts.columns = ["topic", "count"]
    fig = px.bar(topic_counts, x="topic", y="count", color="topic")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Articles Over Time")
    time_counts = filtered_df.groupby("published_date").size().reset_index(name="count")
    fig = px.line(time_counts, x="published_date", y="count", markers=True)
    st.plotly_chart(fig, use_container_width=True)

# Row 2 - Top sources + Publishing hours
col1, col2 = st.columns(2)

with col1:
    st.subheader("Top 10 Sources")
    top_sources = filtered_df["source"].value_counts().head(10).reset_index()
    top_sources.columns = ["source", "count"]
    fig = px.bar(top_sources, x="count", y="source", orientation="h", color="source")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Publishing Activity by Hour")
    hour_counts = filtered_df["published_hour"].value_counts().sort_index().reset_index()
    hour_counts.columns = ["hour", "count"]
    fig = px.bar(hour_counts, x="hour", y="count", color="count")
    st.plotly_chart(fig, use_container_width=True)

# Row 3 - Recent articles table
st.subheader("Recent Articles")
st.dataframe(
    filtered_df[["topic", "title", "source", "published_date", "url"]]
    .sort_values("published_date", ascending=False)
    .head(50)
    .reset_index(drop=True),
    use_container_width=True
)