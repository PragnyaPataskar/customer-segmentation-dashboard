# Customer Segmentation & Retention Dashboard

## Overview
This project performs customer segmentation and retention analysis using transactional retail data.

Dataset used: Kaggle Online Retail Dataset

## Objectives
- Segment customers using RFM analysis + KMeans
- Analyze customer retention using cohort analysis
- Identify high-value and at-risk customers
- Build an interactive Streamlit dashboard

## Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- Plotly
- Streamlit

## Features
- Dynamic clustering (user-controlled)
- Customer segmentation visualization
- Cohort retention heatmap
- At-risk customer identification

## Run Locally

```bash
git clone https://github.com/yourusername/customer-segmentation-dashboard.git
cd customer-segmentation-dashboard

pip install -r requirements.txt

streamlit run app/streamlit_app.py