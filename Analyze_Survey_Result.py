import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# ===============================
# 1. Generate Dataset
# ===============================
levels = [
    "Very Satisfied",
    "Satisfied",
    "Neutral",
    "Dissatisfied",
    "Very Dissatisfied"
]

np.random.seed(7)
survey = np.random.choice(levels, 100)

df = pd.DataFrame({
    "Satisfaction": survey
})

# ===============================
# 2. COUNT HOW MANY PEOPLE SELECTED EACH LEVEL (MAIN REQUIREMENT)
# ===============================
counts = df["Satisfaction"].value_counts()

print("\n===== SURVEY RESPONSE COUNTS =====")
print(counts)

# ===============================
# 3. Create Ordered Summary Table (Professional)
# ===============================
order = [
    "Very Dissatisfied",
    "Dissatisfied",
    "Neutral",
    "Satisfied",
    "Very Satisfied"
]

counts = counts.reindex(order)

survey_summary = pd.DataFrame({
    "Level": counts.index,
    "Responses": counts.values
})

survey_summary["Percentage"] = (survey_summary["Responses"] /
                                survey_summary["Responses"].sum()) * 100

print("\n===== SURVEY SUMMARY TABLE =====")
print(survey_summary)

# ===============================
# 4. NEXT LEVEL BAR CHART
# ===============================
plt.figure(figsize=(12,6))

ax = sns.barplot(
    data=survey_summary,
    x="Level",
    y="Responses",
    hue="Level",
    palette="viridis",
    legend=False
)

# Percentage Labels
for i, row in survey_summary.iterrows():
    ax.text(
        i,
        row["Responses"] + 1,
        f"{row['Percentage']:.1f}%",
        ha='center',
        fontsize=11
    )

plt.title("Customer Satisfaction Analysis", fontsize=16)
plt.xlabel("Satisfaction Level")
plt.ylabel("Number of Responses")

plt.grid(axis='y', linestyle="--", alpha=0.5)
plt.xticks(rotation=30)

plt.show()

# ===============================
# 5. Insight
# ===============================
best = survey_summary.loc[survey_summary["Responses"].idxmax()]
worst = survey_summary.loc[survey_summary["Responses"].idxmin()]

print("\n===== KEY INSIGHTS =====")
print("Highest Satisfaction Level:", best["Level"])
print("Lowest Satisfaction Level:", worst["Level"])