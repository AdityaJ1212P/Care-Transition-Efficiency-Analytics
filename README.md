# Care Transition Efficiency & Placement Outcome Analytics

## Project Overview

This project analyzes the Unaccompanied Children (UAC) care pipeline and evaluates how efficiently children move through the system from apprehension to sponsor placement.

The analysis focuses on operational efficiency, placement outcomes, bottleneck detection, and backlog monitoring. The project transforms raw operational data into actionable insights that can support case management improvements and policy-level decision-making.



## Problem Statement

The UAC Program functions as a multi-stage care and reunification pipeline:

CBP Custody → HHS Care → Sponsor Placement

While aggregate counts are monitored, process efficiency metrics are often overlooked. Without structured transition analytics, bottlenecks and delays remain difficult to identify.

Key questions addressed:

* How efficiently are children transferred from CBP to HHS?
* Are discharges keeping pace with inflows?
* Where do care backlogs accumulate?
* Are placement outcomes improving over time?


## Project Objectives

### Primary Objectives

* Measure CBP → HHS transition efficiency
* Evaluate discharge and sponsor placement outcomes
* Identify delays and process bottlenecks

### Secondary Objectives

* Support faster reunification
* Improve case management workflows
* Inform policy-level reforms


## Dataset Features

| Column                                         | Description             |
| ---------------------------------------------- | ----------------------- |
| Date                                           | Reporting date          |
| Children apprehended and placed in CBP custody | Daily intake volume     |
| Children in CBP custody                        | Active CBP load         |
| Children transferred out of CBP custody        | Transfers into HHS care |
| Children in HHS Care                           | Active HHS care load    |
| Children discharged from HHS Care              | Sponsor placements      |



## Key Performance Indicators (KPIs)

### Transfer Efficiency Ratio

Measures the efficiency of CBP → HHS transitions.

Transfer Efficiency = Transfers ÷ CBP Custody

### Discharge Effectiveness

Measures successful sponsor placements.

Discharge Effectiveness = Discharges ÷ HHS Care

### Pipeline Throughput

Measures overall system movement.

Pipeline Throughput = Total Exits ÷ Total Entries

### Backlog Growth

Measures accumulation of unresolved cases.

Backlog Growth = Apprehensions − Discharges


## Technology Stack

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Plotly
* Streamlit



## Dashboard Features

* Interactive KPI Cards
* Date Range Filtering
* Transfer Efficiency Analysis
* Discharge Effectiveness Monitoring
* Backlog Growth Tracking
* Bottleneck Detection
* Correlation Analysis
* Dataset Download Capability
* Executive Insights Panel



## Key Findings

* Average Apprehensions: 93.52
* Average Transfers: 128.67
* Average HHS Care Population: 6061.28
* Average Discharges: 173.41
* Average Transfer Efficiency: 0.69
* Average Discharge Effectiveness: 0.0237

### Insights

* HHS Care carries the largest operational burden.
* Sponsor placement remains the slowest stage of the care pipeline.
* Transfer operations demonstrate moderate efficiency.
* Average discharges exceed average apprehensions, indicating positive throughput.
* Bottleneck periods can be identified through efficiency monitoring.



## Recommendations

* Improve transfer coordination during intake surges.
* Automate sponsor verification workflows.
* Implement real-time bottleneck monitoring systems.
* Track throughput and backlog growth continuously.
* Establish operational performance benchmarks.



## Project Structure

Care_Transition_Efficiency_Project/

├── dashboard.py

├── care_transition_analysis.py

├── requirements.txt

├── README.md

└── HHS_Unaccompanied_Alien_Children_Program.csv


## Installation

Install required libraries:

pip install -r requirements.txt


## Run the Dashboard

streamlit run dashboard.py


## Expected Outcomes

* Improved visibility into care transition efficiency
* Faster identification of operational bottlenecks
* Better support for sponsor placement decisions
* Data-driven policy recommendations

## Deployed Project Link: https://care-transition-efficiency-analytics.streamlit.app/

## Reasearch Paper Link: https://docs.google.com/document/d/1kRpF129CvafDi5RRhXQDe5Eyubj4nPMtUSZwghiZRkE/edit?usp=sharing

## Author

Aditya Jariwala
