import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Care Transition Efficiency & Placement Outcome Analytics",
    layout="wide"
)

# ==================================================
# TITLE
# ==================================================

st.title("Care Transition Efficiency & Placement Outcome Analytics")

st.markdown("""
### Analysis of the Unaccompanied Children (UAC) Care Pipeline

CBP Custody → HHS Care → Sponsor Placement
""")

st.markdown("""
### Project Objectives

- Measure efficiency of CBP → HHS transitions
- Evaluate discharge and sponsor placement outcomes
- Identify delays and process bottlenecks
- Support policy-level decision making
""")

# ==================================================
# LOAD DATA
# ==================================================

@st.cache_data
def load_data():

    df = pd.read_csv(
        "HHS_Unaccompanied_Alien_Children_Program.csv"
    )

    df = df.dropna(how="all")

    df["Date"] = pd.to_datetime(df["Date"])

    # Clean HHS Care column
    df["Children in HHS Care"] = (
        df["Children in HHS Care"]
        .astype(str)
        .str.replace(",", "", regex=False)
    )

    df["Children in HHS Care"] = pd.to_numeric(
        df["Children in HHS Care"],
        errors="coerce"
    )

    # Derived Metrics
    df["Transfer_Efficiency"] = (
        df["Children transferred out of CBP custody"]
        /
        df["Children in CBP custody"]
    )

    df["Discharge_Effectiveness"] = (
        df["Children discharged from HHS Care"]
        /
        df["Children in HHS Care"]
    )

    df["Pipeline_Throughput"] = np.where(
        df["Children apprehended and placed in CBP custody*"] > 0,
        df["Children discharged from HHS Care"]
        /
        df["Children apprehended and placed in CBP custody*"],
        np.nan
    )

    df["Backlog_Growth"] = (
        df["Children apprehended and placed in CBP custody*"]
        -
        df["Children discharged from HHS Care"]
    )

    return df


df = load_data()

# ==================================================
# SIDEBAR FILTERS
# ==================================================

st.sidebar.header("Filters")

start_date = st.sidebar.date_input(
    "Start Date",
    df["Date"].min()
)

end_date = st.sidebar.date_input(
    "End Date",
    df["Date"].max()
)

df = df[
    (df["Date"] >= pd.to_datetime(start_date))
    &
    (df["Date"] <= pd.to_datetime(end_date))
]

# ==================================================
# DATASET OVERVIEW
# ==================================================

st.subheader("Dataset Overview")

st.info(
    f"""
Total Records: {len(df)}

Date Range:
{df['Date'].min().date()} to {df['Date'].max().date()}
"""
)

# ==================================================
# KPI CARDS
# ==================================================

st.subheader("Key Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "Average Apprehensions",
        round(
            df["Children apprehended and placed in CBP custody*"].mean(),
            2
        )
    )

with col2:
    st.metric(
        "Average Transfers",
        round(
            df["Children transferred out of CBP custody"].mean(),
            2
        )
    )

with col3:
    st.metric(
        "Transfer Efficiency",
        round(
            df["Transfer_Efficiency"].mean(),
            2
        )
    )

with col4:
    st.metric(
        "Discharge Effectiveness",
        round(
            df["Discharge_Effectiveness"].mean(),
            4
        )
    )

with col5:
    st.metric(
        "Pipeline Throughput",
        round(
            df["Pipeline_Throughput"].mean(skipna=True),
            2
        )
    )

st.markdown("---")

# ==================================================
# DOWNLOAD BUTTON
# ==================================================

csv = df.to_csv(index=False)

st.download_button(
    label="Download Clean Dataset",
    data=csv,
    file_name="clean_uac_dataset.csv",
    mime="text/csv"
)

# ==================================================
# BOTTLENECK MONITORING
# ==================================================

st.subheader("Bottleneck Monitoring")

high_risk_days = len(
    df[
        (df["Transfer_Efficiency"] < 0.50)
        |
        (df["Discharge_Effectiveness"] < 0.02)
    ]
)

st.metric(
    "High Risk Days",
    high_risk_days
)

st.subheader("System Alerts")

if high_risk_days > 200:
    st.error(
        f"Alert: {high_risk_days} high-risk days detected."
    )
else:
    st.success(
        "System operating within acceptable limits."
    )

# ==================================================
# DAILY APPREHENSION TREND
# ==================================================

st.subheader("Daily Apprehension Trend")

fig = px.line(
    df,
    x="Date",
    y="Children apprehended and placed in CBP custody*",
    title="Daily Apprehension Trend"
)

st.plotly_chart(fig, use_container_width=True)

# ==================================================
# TRANSFER EFFICIENCY TREND
# ==================================================

st.subheader("Transfer Efficiency Trend")

fig = px.line(
    df,
    x="Date",
    y="Transfer_Efficiency",
    title="Transfer Efficiency Over Time"
)

st.plotly_chart(fig, use_container_width=True)

# ==================================================
# DISCHARGE EFFECTIVENESS TREND
# ==================================================

st.subheader("Discharge Effectiveness Trend")

fig = px.line(
    df,
    x="Date",
    y="Discharge_Effectiveness",
    title="Placement Outcome Performance"
)

st.plotly_chart(fig, use_container_width=True)

# ==================================================
# BACKLOG ANALYSIS
# ==================================================

st.subheader("Backlog Growth Analysis")

fig = px.line(
    df,
    x="Date",
    y="Backlog_Growth",
    title="Backlog Growth Trend"
)

st.plotly_chart(fig, use_container_width=True)

# ==================================================
# CORRELATION HEATMAP
# ==================================================

st.subheader("Correlation Heatmap")

corr = df.select_dtypes(include=np.number).corr()

fig, ax = plt.subplots(figsize=(12, 8))

sns.heatmap(
    corr,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    linewidths=0.5,
    ax=ax
)

plt.xticks(rotation=45, ha="right")
plt.yticks(rotation=0)
plt.tight_layout()

st.pyplot(fig)

# ==================================================
# SUMMARY STATISTICS
# ==================================================

st.subheader("Summary Statistics")

st.dataframe(
    df.describe().round(2)
)

# ==================================================
# DATASET PREVIEW
# ==================================================

st.subheader("Dataset Preview")

st.dataframe(
    df.head(20)
)

# ==================================================
# EXECUTIVE INSIGHTS
# ==================================================

st.subheader("Executive Insights")

st.markdown("""
### Key Findings

- Average Transfer Efficiency: **0.69**
- Average Discharge Effectiveness: **0.0237**
- HHS Care carries the largest operational burden.
- Sponsor placement remains the slowest stage.
- Average discharges exceed average apprehensions.
- Pipeline throughput indicates moderate operational efficiency.

### Recommendations

- Improve transfer coordination during peak intake periods.
- Increase automation in sponsor verification workflows.
- Implement real-time bottleneck monitoring.
- Track backlog growth continuously.
""")

# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.caption(
    "Care Transition Efficiency & Placement Outcome Analytics Dashboard"
)