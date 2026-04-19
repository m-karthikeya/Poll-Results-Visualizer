#main
import sys
import os

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.data_generator import generate_data
from src.data_cleaning import clean_data
from src.analysis import overall_analysis, region_analysis, age_analysis
from src.visualization import animate_visualization
from src.insights import generate_insights

# Ensure folders exist
os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# -----------------------------
# STEP 1: Generate Data
# -----------------------------
print("\n[Step 1] Generating Data...")
df = generate_data()
df.to_csv("data/poll_data.csv", index=False)

# -----------------------------
# STEP 2: Clean Data
# -----------------------------
print("[Step 2] Cleaning Data...")
df = clean_data(df)

# -----------------------------
# STEP 3: Analysis
# -----------------------------
print("[Step 3] Running Analysis...")

summary = overall_analysis(df)
region_df = region_analysis(df)
age_df = age_analysis(df)

print("\nOverall Summary:\n", summary)
print("\nRegion-wise %:\n", region_df)
print("\nAge-wise %:\n", age_df)

# -----------------------------
# STEP 4: ANIMATED VISUALIZATION
# -----------------------------
print("\n[Step 4] Visualizing (Animated)...")

animate_visualization(summary["Count"], region_df, age_df)

# -----------------------------
# STEP 5: Insights
# -----------------------------
print("\n[Step 5] Generating Insights...")

insights = generate_insights(summary, region_df, age_df)

for i in insights:
    print("-", i)