# Poll Results Visualizer

## Overview

This project analyzes poll/survey data and converts it into meaningful visual insights.

## Problem

Raw poll data is difficult to interpret and lacks clarity.

## Solution

This system processes poll responses and generates:

* vote distributions
* demographic insights
* region-wise comparisons
* visual charts

## Demo (Pipeline Visualization)

![Demo](images/animation.gif)

## Features

* Synthetic dataset generation
* Data cleaning pipeline
* Percentage-based analysis
* Region & age segmentation
* Animated visualization
* Optional Streamlit dashboard

## Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Streamlit

## Project Structure

* `src/` → core logic
* `data/` → dataset
* `outputs/` → generated charts
* `images/` → screenshots for README
* `dashboard.py` → interactive UI
* `main.py` → pipeline runner

## How to Run

```bash
python main.py
```

Optional dashboard:

```bash
streamlit run dashboard.py
```

## Results

### Vote Count

![Bar Chart](images/bar_chart.png)

### Vote Share

![Pie Chart](images/pie_chart.png)

### Region-wise Analysis

![Region Heatmap](images/region_heatmap.png)

### Age-wise Analysis

![Age Heatmap](images/age_heatmap.png)

## Folder Structure

```
Poll-Results-Visualizer/
│
├── data/
│   └── poll_data.csv
│
├── src/
│   ├── __init__.py
│   ├── data_generator.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   ├── visualization.py
│   └── insights.py
│
├── outputs/
│   └── (generated images)
│
├── images/
│   ├── bar_chart.png
│   ├── pie_chart.png
│   ├── region_heatmap.png
│   └── age_heatmap.png
│
├── dashboard.py
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── venv/ (ignored)
```
