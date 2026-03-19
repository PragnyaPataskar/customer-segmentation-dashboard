import streamlit as st
import pandas as pd
import plotly.express as px

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.preprocessing import load_and_clean_data
from src.features import create_rfm
from src.segmentation import perform_clustering
from src.retention import cohort_analysis


st.set_page_config(page_title="Customer Segmentation Dashboard", layout="wide")

st.title("Customer Segmentation & Retention Dashboard")

# Load data
df = load_and_clean_data("data/OnlineRetail.csv")

# RFM
rfm = create_rfm(df)

# Clustering
n_clusters = st.sidebar.slider("Select number of clusters", 2, 8, 4)
rfm, model = perform_clustering(rfm, n_clusters)


# KPI Section
col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", rfm.shape[0])
col2.metric("Avg Monetary", f"{rfm['Monetary'].mean():.2f}")
col3.metric("Avg Frequency", f"{rfm['Frequency'].mean():.2f}")

# Cluster Visualization
st.subheader("Customer Segments")

fig = px.scatter(
    rfm,
    x="Recency",
    y="Monetary",
    color=rfm['Cluster'].astype(str),
    title="Customer Segmentation"
)

st.plotly_chart(fig, use_container_width=True)

# Cluster Summary
st.subheader("Cluster Summary")

cluster_summary = rfm.groupby('Cluster').mean().round(2)
st.dataframe(cluster_summary)

# Retention Analysis
st.subheader("Cohort Retention Analysis")

retention = cohort_analysis(df)

fig2 = px.imshow(
    retention,
    text_auto=True,
    aspect="auto",
    title="Retention Heatmap"
)

st.plotly_chart(fig2, use_container_width=True)

# At Risk Customers
st.subheader("At-Risk Customers")
threshold = st.slider("Recency Threshold", 30, 180, 90)
at_risk = rfm[rfm['Recency'] > threshold]
st.dataframe(at_risk.head(20))