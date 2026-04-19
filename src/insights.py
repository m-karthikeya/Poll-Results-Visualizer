#insights
def generate_insights(summary, region_df, age_df):
    insights = []

    top_option = summary["Count"].idxmax()
    insights.append(f"{top_option} is the overall top choice.")

    for region in region_df.index:
        top = region_df.loc[region].idxmax()
        insights.append(f"In {region}, {top} is most preferred.")

    for age in age_df.index:
        top = age_df.loc[age].idxmax()
        insights.append(f"In age group {age}, {top} dominates.")

    return insights