#visualization
import matplotlib.pyplot as plt
import seaborn as sns
import os
import time

os.makedirs("outputs", exist_ok=True)

def animate_visualization(summary_counts, region_df, age_df):
    plt.ion()  # interactive mode ON

    fig, ax = plt.subplots(figsize=(8, 5))

    # -----------------------------
    # 1. BAR CHART
    # -----------------------------
    ax.clear()
    sns.barplot(x=summary_counts.index, y=summary_counts.values, ax=ax)
    ax.set_title("Vote Count by Product")
    ax.set_xlabel("Product")
    ax.set_ylabel("Votes")

    plt.draw()
    plt.pause(2)

    fig.savefig("outputs/bar_chart.png")

    # -----------------------------
    # 2. PIE CHART
    # -----------------------------
    ax.clear()
    ax.pie(summary_counts.values, labels=summary_counts.index, autopct='%1.1f%%')
    ax.set_title("Vote Share Distribution")

    plt.draw()
    plt.pause(2)

    fig.savefig("outputs/pie_chart.png")

    # -----------------------------
    # 3. REGION HEATMAP
    # -----------------------------
    ax.clear()
    sns.heatmap(region_df, annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Region-wise Preferences")

    plt.draw()
    plt.pause(2)

    fig.savefig("outputs/region_heatmap.png")

    # -----------------------------
    # 4. AGE HEATMAP
    # -----------------------------
    ax.clear()
    sns.heatmap(age_df, annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Age-wise Preferences")

    plt.draw()
    plt.pause(2)

    fig.savefig("outputs/age_heatmap.png")

    # -----------------------------
    # KEEP FINAL FRAME
    # -----------------------------
    plt.ioff()
    plt.show()