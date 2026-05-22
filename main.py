# ================================
# POLL RESULTS VISUALIZER PROJECT
# ================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Random seed
np.random.seed(42)

# Number of responses
num_responses = 1000

# Categories
regions = ['North', 'South', 'East', 'West']
age_groups = ['18-25', '26-35', '36-45', '46+']
genders = ['Male', 'Female']
products = ['Product A', 'Product B', 'Product C']

# Generate synthetic dataset
data = {
    'Respondent_ID': range(1, num_responses + 1),

    'Region': np.random.choice(regions, num_responses),

    'Age_Group': np.random.choice(age_groups, num_responses),

    'Gender': np.random.choice(genders, num_responses),

    'Selected_Product': np.random.choice(
        products,
        num_responses,
        p=[0.45, 0.35, 0.20]
    )
}

# Create DataFrame
df = pd.DataFrame(data)

# Save CSV
df.to_csv("poll_data.csv", index=False)

print("\nDATASET PREVIEW")
print(df.head())

# --------------------------
# DATA CLEANING
# --------------------------

df.drop_duplicates(inplace=True)

print("\nMISSING VALUES")
print(df.isnull().sum())

# --------------------------
# ANALYSIS
# --------------------------

vote_counts = df['Selected_Product'].value_counts()

vote_percentages = (
    df['Selected_Product']
    .value_counts(normalize=True) * 100
)

print("\nVOTE COUNTS")
print(vote_counts)

print("\nVOTE PERCENTAGES")
print(vote_percentages)

# Region-wise analysis
region_analysis = pd.crosstab(
    df['Region'],
    df['Selected_Product']
)

print("\nREGION ANALYSIS")
print(region_analysis)

# Age-wise analysis
age_analysis = pd.crosstab(
    df['Age_Group'],
    df['Selected_Product']
)

print("\nAGE GROUP ANALYSIS")
print(age_analysis)

# --------------------------
# VISUALIZATION
# --------------------------

sns.set(style="whitegrid")

# BAR CHART
plt.figure(figsize=(8,5))

sns.countplot(
    data=df,
    x='Selected_Product',
    palette='Set2'
)

plt.title("Product Preference Count")

plt.savefig("bar_chart.png")

plt.show()

# PIE CHART
plt.figure(figsize=(7,7))

vote_counts.plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title("Vote Share Percentage")

plt.ylabel('')

plt.savefig("pie_chart.png")

plt.show()

# REGION CHART
region_analysis.plot(
    kind='bar',
    stacked=True,
    figsize=(10,6)
)

plt.title("Region-wise Product Preference")

plt.savefig("region_chart.png")

plt.show()

# AGE GROUP CHART
age_analysis.plot(
    kind='bar',
    figsize=(10,6)
)

plt.title("Age Group Preference")

plt.savefig("age_chart.png")

plt.show()

# --------------------------
# INSIGHTS
# --------------------------

top_product = vote_counts.idxmax()

top_region = region_analysis.sum(axis=1).idxmax()

print("\nFINAL INSIGHTS")

print(f"Most Preferred Product: {top_product}")

print(f"Highest Participation Region: {top_region}")

# Save insights
with open("insights.txt", "w") as f:

    f.write(f"Top Product: {top_product}\n")

    f.write(f"Top Region: {top_region}\n")

print("\nPROJECT COMPLETED SUCCESSFULLY")