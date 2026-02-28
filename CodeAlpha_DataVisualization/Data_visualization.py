# -------------------------------------------------------------
#               COVID-19 Data Visualization Project
# -------------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -------------------------------------------------------------
# 1. Create Folder for Saving Graphs
# -------------------------------------------------------------
os.makedirs("graphs", exist_ok=True)

# -------------------------------------------------------------
# 2. Load Real Global COVID-19 Data
# -------------------------------------------------------------
cases_url = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/jhu/new_cases.csv"
deaths_url = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/jhu/new_deaths.csv"

cases_df = pd.read_csv(cases_url)
deaths_df = pd.read_csv(deaths_url)

# -------------------------------------------------------------
# 3. India-Specific Cleaning
# -------------------------------------------------------------
cases_india = cases_df[["date", "India"]].rename(columns={"India": "cases"})
deaths_india = deaths_df[["date", "India"]].rename(columns={"India": "deaths"})

df = cases_india.merge(deaths_india, on="date")

# Convert date column to datetime format
df["date"] = pd.to_datetime(df["date"])

# -------------------------------------------------------------
# 4. Monthly Aggregation (no errors now)
# -------------------------------------------------------------
df = df.set_index("date").resample("ME").sum().reset_index()

# Preview data
print("\nCleaned Monthly Data:\n")
print(df.head())

# -------------------------------------------------------------
# Global Chart Style
# -------------------------------------------------------------
sns.set(style="whitegrid", font_scale=1.2)

def save_graph(name):
    plt.savefig(f"graphs/{name}.png", dpi=300, bbox_inches="tight")
    plt.close()


# -------------------------------------------------------------
# 5. VISUALIZATIONS
# -------------------------------------------------------------

# 1️⃣ Monthly Cases Trend
plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x="date", y="cases", marker="o", linewidth=2)
plt.title("COVID-19 Monthly Cases Trend (India)")
plt.xlabel("Month")
plt.ylabel("Cases")
save_graph("monthly_cases")


# 2️⃣ Monthly Deaths Trend
plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x="date", y="deaths", color="red", marker="o", linewidth=2)
plt.title("COVID-19 Monthly Deaths Trend (India)")
plt.xlabel("Month")
plt.ylabel("Deaths")
save_graph("monthly_deaths")


# 3️⃣ Comparison: Cases vs Deaths
plt.figure(figsize=(12, 6))
plt.plot(df["date"], df["cases"], label="Cases", marker="o")
plt.plot(df["date"], df["deaths"], label="Deaths", marker="o")
plt.legend()
plt.title("COVID-19 Cases vs Deaths (India)")
save_graph("cases_vs_deaths")


# 4️⃣ Bar Chart – Total Cases & Deaths
plt.figure(figsize=(8, 6))
total_data = df[["cases", "deaths"]].sum()
total_data.plot(kind="bar")
plt.title("Total COVID-19 Cases vs Deaths (India)")
save_graph("bar_total")


# 5️⃣ Scatter Plot (Cases vs Deaths)
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="cases", y="deaths", s=120)
plt.title("Cases vs Deaths (Correlation)")
save_graph("scatter_cases_deaths")


# 6️⃣ Heatmap – Correlation
plt.figure(figsize=(6, 5))
sns.heatmap(df[["cases", "deaths"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
save_graph("heatmap_correlation")


# -------------------------------------------------------------
# 6. Completion Message
# -------------------------------------------------------------
print("\n complete")